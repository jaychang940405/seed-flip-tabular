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

import pandas as pd  # noqa: E402
import yaml  # noqa: E402

from seedflip.analysis import normal_approx_summary, normal_approx_table  # noqa: E402
from seedflip.plots import (fig_agreement_vs_k, fig_flip_vs_effect,  # noqa: E402
                            fig_normal_approx)
from seedflip.report import clean, write_json, write_tables  # noqa: E402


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
    r = write_tables(raw, meta, acfg, res)
    t1, curves, t2_all, t3s, t4 = (r[k] for k in ("t1", "curves", "t2_all", "t3s", "t4"))

    # E1 (exploratory, plan v1.3 section 13)
    t5 = normal_approx_table(r["D"], t1, acfg)
    t5.to_csv(res / "table5_normal_approx.csv", index=False)
    summary = {**r["summary"], "exploratory_E1": normal_approx_summary(t5)}
    write_json(summary, res / "summary.json")

    fig_flip_vs_effect(t1, r["rho_dist"], figs / "fig1_flip_vs_effect.pdf")
    fig_agreement_vs_k(curves, acfg["agreement_threshold"], figs / "fig2_agreement_vs_k.pdf")
    fig_normal_approx(t5, figs / "fig3_normal_approx.pdf")

    with pd.option_context("display.width", 250, "display.max_columns", 40):
        print(t1.drop(columns=["dataset_id"]).round(4).to_string(index=False), "\n")
        print(t2_all.round(3).to_string(index=False), "\n")
        print(t3s.round(3).to_string(index=False), "\n")
        print(t4.round(4).to_string(index=False), "\n")
        print(t5.round(4).to_string(index=False), "\n")
    print(json.dumps(clean(summary), indent=2))


if __name__ == "__main__":
    main()
