"""Figures 1-2 (experiment-plan.md section 7). Static PDFs for a single-column paper."""
from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

BLUE, ORANGE = "#257de0", "#f47230"     # categorical slots 1-2 (validated default palette)
TEXT, TEXT2, GRID = "#191919", "#666666", "#e5e5e5"

plt.rcParams.update({
    "font.size": 9, "axes.labelsize": 9, "legend.fontsize": 8,
    "xtick.labelsize": 8, "ytick.labelsize": 8,
    "axes.edgecolor": TEXT2, "axes.labelcolor": TEXT, "xtick.color": TEXT2, "ytick.color": TEXT2,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
    "pdf.fonttype": 42, "savefig.bbox": "tight",
})


def fig_flip_vs_effect(table1: pd.DataFrame, rho: dict, path) -> None:
    fig, ax = plt.subplots(figsize=(4.2, 3.0))
    for dist, color, marker, label in [(True, BLUE, "o", "Distinguishable"),
                                       (False, ORANGE, "^", "Indistinguishable")]:
        t = table1[table1["distinguishable"] == dist]
        if len(t):
            ax.scatter(t["abs_d"], t["flip_rate"], s=36, c=color, marker=marker,
                       edgecolors="white", linewidths=1.0, label=f"{label} (n={len(t)})", zorder=3)
    ax.set_xlabel(r"Standardized gap $|d|$")
    ax.set_ylabel("Flip rate (single-seed runs)")
    ax.set_xlim(left=0)
    # rho is computed on distinguishable datasets only (plan v1.2)
    txt = (r"Spearman $\rho$ = " + f"{rho['rho']:.2f} "
           f"[{rho['ci_low']:.2f}, {rho['ci_high']:.2f}]\n(distinguishable datasets)"
           if rho["rho"] is not None and np.isfinite(rho["rho"])
           else r"Spearman $\rho$: n/a (n < 3)")
    # labels sit mid-right, where large |d| datasets have near-zero flip rates
    ax.text(0.98, 0.66, txt, transform=ax.transAxes, ha="right", va="top", color=TEXT, fontsize=8)
    ax.legend(loc="upper right", bbox_to_anchor=(1.0, 0.50), frameon=False)
    ax.set_ylim(top=max(0.05, table1["flip_rate"].max()) * 1.08)
    fig.savefig(path)
    plt.close(fig)


def fig_agreement_vs_k(curves: pd.DataFrame, threshold: float, path) -> None:
    """Distinguishable datasets: light blue lines + median (thick). Indistinguishable: thin grey
    dashed lines, excluded from the median (plan v1.2)."""
    fig, ax = plt.subplots(figsize=(4.2, 3.0))
    c = curves.dropna(subset=["agreement"])
    dist, indist = c[c["distinguishable"]], c[~c["distinguishable"]]
    for _, g in indist.groupby("task_id"):
        ax.plot(g["k"], g["agreement"], color="#b8b8b8", linewidth=0.8, linestyle=(0, (3, 2)),
                zorder=2)
    for _, g in dist.groupby("task_id"):
        ax.plot(g["k"], g["agreement"], color="#a9cbf2", linewidth=1.0, zorder=3)
    ax.axhline(threshold, color=TEXT2, linestyle="--", linewidth=1.0, zorder=1)
    ax.text(1.01, threshold, f"{threshold:.0%}", ha="left", va="center", color=TEXT2,
            fontsize=8, transform=ax.get_yaxis_transform())  # just outside the right edge
    if len(dist):
        med = dist.groupby("k")["agreement"].median()
        ax.plot(med.index, med.values, color=BLUE, linewidth=2.0, marker="o", markersize=4,
                label=f"Median, distinguishable (n={dist['task_id'].nunique()})", zorder=4)
        ax.plot([], [], color="#a9cbf2", linewidth=1.0, label="Distinguishable dataset")
    if len(indist):
        ax.plot([], [], color="#b8b8b8", linewidth=0.8, linestyle=(0, (3, 2)),
                label=f"Indistinguishable (n={indist['task_id'].nunique()})")
    ax.set_xticks(sorted(curves["k"].unique()))
    ax.set_xlabel("Number of runs averaged, $k$")
    ax.set_ylabel("Agreement with reference")
    ax.set_ylim(top=1.01)
    ax.legend(loc="lower right", frameon=False)
    fig.savefig(path)
    plt.close(fig)
