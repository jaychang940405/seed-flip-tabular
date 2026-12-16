"""Produce all tables and figures from raw_runs.csv (no retraining). Plan v1.2, section 7.

Usage:
    python scripts/analyze.py                                        # results/ + paper/figures/
    python scripts/analyze.py --results results/pilot --figures results/pilot/figures

Outputs (in --results):
    table1_flip.csv                 Table 1 (RQ1), all datasets with a `distinguishable` flag
    table2_min_k.csv                Table 2 (RQ3), distinguishable datasets only
    table2_min_k_all.csv            appendix: Table 2 for all datasets
    agreement_curves.csv            RQ3 agreement and tie rate per dataset and k
    table3_variance.csv             Table 3 (RQ4), per dataset; table3_variance_summary.csv
    table4_protocols.csv            Table 4 (RQ5), averaged; table4_protocols_by_dataset.csv
    table5_normal_approx.csv        E1 (exploratory, v1.3): Phi(-|d|) vs observed flip rate
    summary.json                    headline numbers (main = distinguishable; `all` = appendix)
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import yaml  # noqa: E402

from seedflip.analysis import (agreement_curves, flip_table, min_k_table,  # noqa: E402
                               normal_approx_summary, normal_approx_table, paired_differences, protocol_summary, protocol_table,
                               spearman_with_ci, variance_summary, variance_table)
from seedflip.plots import (fig_agreement_vs_k, fig_flip_vs_effect,  # noqa: E402
                           fig_normal_approx)


def _clean(o):
    """JSON-safe: numpy scalars -> python, NaN -> None."""
    if isinstance(o, dict):
        return {k: _clean(v) for k, v in o.items()}
    if isinstance(o, list):
        return [_clean(v) for v in o]
    if isinstance(o, (np.floating, float)):
        return None if not np.isfinite(o) else float(o)
    if isinstance(o, np.integer):
        return int(o)
    return o


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=str(ROOT / "configs" / "experiment.yaml"))
    ap.add_argument("--results", default=str(ROOT / "results"))
    ap.add_argument("--figures", default=str(ROOT / "paper" / "figures"))
    args = ap.parse_args()

    acfg = yaml.safe_load(Path(args.config).read_text(encoding="utf-8"))["analysis"]
    res, figs = Path(args.results), Path(args.figures)
    figs.mkdir(parents=True, exist_ok=True)
    raw = pd.read_csv(res / "raw_runs.csv")
    meta = pd.read_csv(res / "datasets.csv")
    D = paired_differences(raw)

    # RQ1 / RQ2
    t1 = flip_table(D, meta, acfg)
    t1.to_csv(res / "table1_flip.csv", index=False)
    dist = t1[t1["distinguishable"]]
    sp = lambda t: spearman_with_ci(t["abs_d"].to_numpy(), t["flip_rate"].to_numpy(),  # noqa: E731
                                    acfg["n_bootstrap"], acfg["ci_level"], acfg["rng_seed"])
    rho_dist, rho_all = sp(dist), sp(t1)

    # RQ3
    curves = agreement_curves(D, t1, acfg)
    curves.to_csv(res / "agreement_curves.csv", index=False)
    t2_all = min_k_table(curves, t1, acfg["agreement_threshold"])
    t2_all.to_csv(res / "table2_min_k_all.csv", index=False)
    t2 = t2_all[t2_all["distinguishable"]]
    t2.to_csv(res / "table2_min_k.csv", index=False)

    # RQ4
    t3 = variance_table(D, t1)
    t3.to_csv(res / "table3_variance.csv", index=False)
    t3s = variance_summary(t3)
    t3s.to_csv(res / "table3_variance_summary.csv", index=False)

    # RQ5
    t4d = protocol_table(D, t1, acfg)
    t4d.to_csv(res / "table4_protocols_by_dataset.csv", index=False)
    t4 = protocol_summary(t4d)
    t4.to_csv(res / "table4_protocols.csv", index=False)

    # E1 (exploratory, plan v1.3 section 13)
    t5 = normal_approx_table(D, t1, acfg)
    t5.to_csv(res / "table5_normal_approx.csv", index=False)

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
        "exploratory_E1": normal_approx_summary(t5),
    }
    (res / "summary.json").write_text(json.dumps(_clean(summary), indent=2), encoding="utf-8")

    fig_flip_vs_effect(t1, rho_dist, figs / "fig1_flip_vs_effect.pdf")
    fig_agreement_vs_k(curves, acfg["agreement_threshold"], figs / "fig2_agreement_vs_k.pdf")
    fig_normal_approx(t5, figs / "fig3_normal_approx.pdf")

    with pd.option_context("display.width", 250, "display.max_columns", 40):
        print(t1.drop(columns=["dataset_id"]).round(4).to_string(index=False), "\n")
        print(t2_all.round(3).to_string(index=False), "\n")
        print(t3s.round(3).to_string(index=False), "\n")
        print(t4.round(4).to_string(index=False), "\n")
        print(t5.round(4).to_string(index=False), "\n")
    print(json.dumps(_clean(summary), indent=2))


if __name__ == "__main__":
    main()
