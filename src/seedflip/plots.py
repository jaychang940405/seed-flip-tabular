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


def _label_overlaps(ax, t: pd.DataFrame, tol: float = 0.08) -> None:
    """Name points that would otherwise sit on top of each other (same flip rate, |d| within tol)."""
    t = t.sort_values("abs_d")
    done = set()
    for i, r in t.iterrows():
        if i in done:
            continue
        grp = t[(t["flip_rate"] == r["flip_rate"]) & ((t["abs_d"] - r["abs_d"]).abs() <= tol)]
        if len(grp) > 1:
            done.update(grp.index)
            ax.annotate(" & ".join(grp["name"]), (grp["abs_d"].mean(), r["flip_rate"]),
                        xytext=(-6, 16), textcoords="offset points", ha="right", va="bottom",
                        fontsize=7, color=TEXT2,
                        arrowprops={"arrowstyle": "-", "color": TEXT2, "linewidth": 0.6,
                                    "shrinkA": 0, "shrinkB": 4})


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
    _label_overlaps(ax, table1)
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
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2, frameon=False, fontsize=7)
    fig.savefig(path)
    plt.close(fig)


def fig_normal_approx(t5: pd.DataFrame, path) -> None:
    """E1 (exploratory): predicted vs observed single-run flip rate.
    Colour = predictor (p_hat_30 vs p_hat_5 median with 10-90% bars); marker = distinguishable."""
    fig, ax = plt.subplots(figsize=(4.2, 3.6))
    lim = max(t5[["flip_adj", "p_hat_30", "p_hat5_q90"]].max().max(), 0.05) * 1.08
    ax.plot([0, lim], [0, lim], color=TEXT2, linestyle="--", linewidth=1.0, zorder=1)
    ax.text(lim * 0.97, lim * 0.97, "$y = x$", ha="right", va="top", color=TEXT2, fontsize=8)
    for dist, marker in ((True, "o"), (False, "^")):
        t = t5[t5["distinguishable"] == dist]
        if not len(t):
            continue
        ax.errorbar(t["p_hat5_median"], t["flip_adj"],
                    xerr=[t["p_hat5_median"] - t["p_hat5_q10"], t["p_hat5_q90"] - t["p_hat5_median"]],
                    fmt="none", ecolor=ORANGE, elinewidth=0.8, alpha=0.6, zorder=2)
        ax.scatter(t["p_hat5_median"], t["flip_adj"], s=30, c=ORANGE, marker=marker,
                   edgecolors="white", linewidths=1.0, zorder=3)
        ax.scatter(t["p_hat_30"], t["flip_adj"], s=30, c=BLUE, marker=marker,
                   edgecolors="white", linewidths=1.0, zorder=4)
    from matplotlib.lines import Line2D
    handles = [
        Line2D([], [], color=BLUE, marker="o", linestyle="none", label=r"$\Phi(-|d|)$, 30 runs"),
        Line2D([], [], color=ORANGE, marker="o", linestyle="none",
               label=r"$\Phi(-|\hat d_5|)$, 5 runs (median, 10-90%)"),
        Line2D([], [], color=TEXT2, marker="o", linestyle="none", label="Distinguishable"),
        Line2D([], [], color=TEXT2, marker="^", linestyle="none", label="Indistinguishable"),
    ]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=2,
              frameon=False, fontsize=7)
    pad = lim * 0.02
    ax.set_xlim(-pad, lim)
    ax.set_ylim(-pad, lim)
    ax.set_xlabel("Predicted flip rate")
    ax.set_ylabel("Observed flip rate (ties count 1/2)")
    fig.savefig(path)
    plt.close(fig)
