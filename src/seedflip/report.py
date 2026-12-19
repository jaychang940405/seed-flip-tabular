"""Compute RQ1-RQ5 tables from raw runs and write them to a folder.

Shared by scripts/analyze.py (accuracy, main results) and scripts/robustness.py
(balanced accuracy, plan v1.4 section 14), so both use exactly the same code path.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from .analysis import (agreement_curves, flip_table, min_k_table, paired_differences,
                       protocol_summary, protocol_table, spearman_with_ci, variance_summary,
                       variance_table)


def clean(o):
    """JSON-safe: numpy scalars -> python, NaN -> None."""
    if isinstance(o, dict):
        return {k: clean(v) for k, v in o.items()}
    if isinstance(o, list):
        return [clean(v) for v in o]
    if isinstance(o, (np.floating, float)):
        return None if not np.isfinite(o) else float(o)
    if isinstance(o, np.integer):
        return int(o)
    return o


def write_json(obj: dict, path: Path) -> None:
    path.write_text(json.dumps(clean(obj), indent=2), encoding="utf-8")


def write_tables(raw: pd.DataFrame, meta: pd.DataFrame, acfg: dict, out: Path,
                 metric: str = "accuracy") -> dict:
    """Write tables 1-4 (and their appendix versions) to `out`; return frames and summary."""
    D = paired_differences(raw, metric)

    # RQ1 / RQ2
    t1 = flip_table(D, meta, acfg)
    dist = t1[t1["distinguishable"]]

    def sp(t):
        return spearman_with_ci(t["abs_d"].to_numpy(), t["flip_rate"].to_numpy(),
                                acfg["n_bootstrap"], acfg["ci_level"], acfg["rng_seed"])
    rho_dist, rho_all = sp(dist), sp(t1)

    # RQ3
    curves = agreement_curves(D, t1, acfg)
    t2_all = min_k_table(curves, t1, acfg["agreement_threshold"])
    t2 = t2_all[t2_all["distinguishable"]]

    # RQ4
    t3 = variance_table(D, t1)
    t3s = variance_summary(t3)

    # RQ5
    t4d = protocol_table(D, t1, acfg)
    t4 = protocol_summary(t4d)

    files = {"table1_flip": t1, "agreement_curves": curves, "table2_min_k_all": t2_all,
             "table2_min_k": t2, "table3_variance": t3, "table3_variance_summary": t3s,
             "table4_protocols_by_dataset": t4d, "table4_protocols": t4}
    if metric != "accuracy":  # same file names, but do not label another metric as accuracy
        rename = {"mean_acc_xgb": f"mean_{metric}_xgb", "mean_acc_mlp": f"mean_{metric}_mlp"}
        for name, df in files.items():
            df = df.rename(columns=rename)
            if "quantity" in df:
                df = df.assign(quantity=df["quantity"].replace({"acc_mlp": f"{metric}_mlp"}))
            files[name] = df
    for name, df in files.items():
        df.to_csv(out / f"{name}.csv", index=False)

    mlp = raw[raw["model"] == "mlp"]
    small_d = t2[t2["abs_d"] < 1]
    p = t4[t4["subset"] == "distinguishable"].set_index("protocol")["mean_wrong_rate"]
    summary = {
        "n_datasets": len(t1), "n_distinguishable": int(t1["distinguishable"].sum()),
        "mlp_not_converged": f"{int((~mlp['converged']).sum())}/{len(mlp)}",
        "main_distinguishable": {
            "mean_flip_rate": dist["flip_rate"].mean() if len(dist) else None,
            "mean_tie_rate": dist["tie_rate"].mean() if len(dist) else None,
            "spearman_absd_flip": rho_dist,
            "min_k": t2[["name", "abs_d", "min_k"]].to_dict(orient="records"),
            "n_min_k_ge5_among_absd_lt1": f"{int((small_d['min_k'].fillna(np.inf) >= 5).sum())}"
                                          f"/{len(small_d)}",
            "protocol_wrong_rate": p.to_dict(),
            "P1_minus_P3_wrong_rate": (p.get("P1") - p.get("P3")) if len(p) else None,
        },
        "appendix_all": {
            "mean_flip_rate": t1["flip_rate"].mean(),
            "spearman_absd_flip": rho_all,
        },
    }
    return {"D": D, "t1": t1, "curves": curves, "t2_all": t2_all, "t3s": t3s, "t4": t4,
            "rho_dist": rho_dist, "summary": summary}
