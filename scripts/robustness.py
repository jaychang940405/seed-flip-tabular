"""Robustness check R1 (plan v1.4 section 14, not pre-registered): balanced accuracy.

Repeats the RQ1-RQ5 analyses with balanced accuracy instead of accuracy. Reads the existing
raw_runs.csv (no retraining) and the main tables written by scripts/analyze.py (run that first);
never writes to a main-result file.

Usage:
    python scripts/robustness.py

Outputs (in --results):
    table6_robustness.csv                       accuracy vs balanced accuracy, distinguishable sets
    robustness_balacc/table1..4*.csv, summary.json   same names as the main results
    robustness_balacc/table6_robustness_all.csv      appendix: Table 6 on all datasets
    robustness_balacc/verdict_comparison.csv         per dataset: did the winner / label change?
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

from seedflip.report import clean, write_json, write_tables  # noqa: E402


def quantities(folder: Path, subset: str) -> dict:
    """Headline quantities for H1-H5, read back from the written tables."""
    t1 = pd.read_csv(folder / "table1_flip.csv")
    t2 = pd.read_csv(folder / "table2_min_k_all.csv")
    n_dist = int(t1["distinguishable"].sum())
    s = json.loads((folder / "summary.json").read_text(encoding="utf-8"))
    if subset == "distinguishable":
        t1, t2 = t1[t1["distinguishable"]], t2[t2["distinguishable"]]
        rho = s["main_distinguishable"]["spearman_absd_flip"]
    else:
        rho = s["appendix_all"]["spearman_absd_flip"]
    t3 = pd.read_csv(folder / "table3_variance_summary.csv")
    t3 = t3[(t3["subset"] == subset) & (t3["quantity"] == "D")].iloc[0]
    t4 = pd.read_csv(folder / "table4_protocols.csv")
    t4 = t4[t4["subset"] == subset].set_index("protocol")
    small = t2[t2["abs_d"] < 1]
    n_ge5 = int((small["min_k"].fillna(np.inf) >= 5).sum())
    wrong = t4["mean_wrong_rate"]
    return {
        "n_datasets_used": len(t1), "n_distinguishable": n_dist,
        "H1_mean_flip_rate": t1["flip_rate"].mean(), "mean_tie_rate": t1["tie_rate"].mean(),
        "H2_spearman_rho": rho["rho"], "H2_ci_low": rho["ci_low"], "H2_ci_high": rho["ci_high"],
        "H3_n_absd_lt1": len(small), "H3_n_min_k_ge5": n_ge5,
        "H3_share_min_k_ge5": n_ge5 / len(small) if len(small) else np.nan,
        "H4_eta2_split": t3["mean_eta2_split"], "H4_eta2_model": t3["mean_eta2_model"],
        "H4_eta2_resid": t3["mean_eta2_resid"], "H4_n_split_gt_model": t3["n_split_gt_model"],
        **{f"H5_wrong_rate_{p}": wrong[p] for p in wrong.index},
        "H5_P1_minus_P3": wrong["P1"] - wrong["P3"],
        "P4_no_conclusion_rate": t4.loc["P4", "mean_no_winner_rate"],
    }


def comparison(main: Path, rob: Path, subset: str) -> pd.DataFrame:
    a, b = quantities(main, subset), quantities(rob, subset)
    return pd.DataFrame({"quantity": list(a), "accuracy": list(a.values()),
                         "balanced_accuracy": [b[k] for k in a]}, dtype=object)


def verdicts(main: Path, rob: Path) -> pd.DataFrame:
    cols = ["task_id", "name", "reference", "distinguishable", "d", "ci_low", "ci_high"]
    m = pd.read_csv(main / "table1_flip.csv")[cols].merge(
        pd.read_csv(rob / "table1_flip.csv")[cols].drop(columns="name"),
        on="task_id", suffixes=("_acc", "_balacc"))
    m["winner_changed"] = m["reference_acc"] != m["reference_balacc"]
    m["distinguishable_changed"] = m["distinguishable_acc"] != m["distinguishable_balacc"]
    return m


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=str(ROOT / "configs" / "experiment.yaml"))
    ap.add_argument("--results", default=str(ROOT / "results"))
    args = ap.parse_args()
    acfg = yaml.safe_load(Path(args.config).read_text(encoding="utf-8"))["analysis"]
    res = Path(args.results)
    rob = res / "robustness_balacc"
    rob.mkdir(parents=True, exist_ok=True)

    r = write_tables(pd.read_csv(res / "raw_runs.csv"), pd.read_csv(res / "datasets.csv"),
                     acfg, rob, metric="balanced_accuracy")
    v = verdicts(res, rob)
    v.to_csv(rob / "verdict_comparison.csv", index=False)
    summary = {
        "note": "Robustness check R1, not pre-registered (experiment-plan v1.4 section 14).",
        "metric": "balanced_accuracy", **r["summary"],
        "vs_accuracy": {
            "n_same_winner": int((~v["winner_changed"]).sum()),
            "winner_changed": v.loc[v["winner_changed"], "name"].tolist(),
            "n_same_distinguishable": int((~v["distinguishable_changed"]).sum()),
            "distinguishable_changed": v.loc[v["distinguishable_changed"], "name"].tolist(),
        },
    }
    write_json(summary, rob / "summary.json")

    t6 = comparison(res, rob, "distinguishable")
    t6.to_csv(res / "table6_robustness.csv", index=False)
    t6a = comparison(res, rob, "all")
    t6a.to_csv(rob / "table6_robustness_all.csv", index=False)

    with pd.option_context("display.width", 220, "display.max_columns", 40):
        print(t6.to_string(index=False), "\n\nALL DATASETS\n", t6a.to_string(index=False), "\n")
        print(v.round(4).to_string(index=False), "\n")
        print(r["t2_all"].round(3).to_string(index=False))
    print(json.dumps(clean(summary["vs_accuracy"]), indent=2))


if __name__ == "__main__":
    main()
