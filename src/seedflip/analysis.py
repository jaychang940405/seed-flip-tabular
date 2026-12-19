"""Analyses for RQ1-RQ5 (experiment-plan.md v1.2, section 6). Reads raw_runs only; never retrains.

RNG convention: every resampling routine creates a fresh
numpy.random.default_rng(rng_seed) per dataset (rng_seed = 12345), so the result
for one dataset does not depend on which other datasets are in the run.

v1.2 scope rules: cross-dataset averages, RQ3, and the main H2 correlation use only
distinguishable datasets; all-dataset versions are kept for the appendix.
"""
from __future__ import annotations

import warnings

import numpy as np
import pandas as pd
from scipy.stats import spearmanr, ttest_1samp

SIGN = {"XGB": 1, "MLP": -1, "tie": 0}


def paired_differences(raw: pd.DataFrame, metric: str = "accuracy") -> pd.DataFrame:
    """D = metric_XGB - metric_MLP for every (task, split seed, model seed)."""
    keys = ["task_id", "split_seed", "model_seed"]
    acc = raw.pivot_table(index=keys, columns="model", values=metric).reset_index()
    acc["D"] = acc["xgboost"] - acc["mlp"]
    return acc.sort_values(keys).reset_index(drop=True)


def bootstrap_mean_ci(x: np.ndarray, n_boot: int, level: float, seed: int) -> tuple[float, float]:
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(x), size=(n_boot, len(x)))
    means = x[idx].mean(axis=1)
    a = (1 - level) / 2
    return float(np.quantile(means, a)), float(np.quantile(means, 1 - a))


def _sign(m: np.ndarray, acfg: dict) -> np.ndarray:
    """Sign of a mean difference; |m| <= tie_tol counts as a tie (0). The tolerance only absorbs
    floating-point rounding: a mean that is zero in exact arithmetic often comes out as ~1e-18."""
    return np.where(np.abs(m) <= acfg.get("tie_tol", 1e-9), 0, np.sign(m))


def _draw_subsets(rng: np.random.Generator, n_draws: int, n: int, k: int) -> np.ndarray:
    """n_draws subsets of k distinct indices out of n (argsort of uniforms = random permutation)."""
    return np.argsort(rng.random((n_draws, n)), axis=1)[:, :k]


# ---------------------------------------------------------------- RQ1 / RQ2
def flip_table(D: pd.DataFrame, meta: pd.DataFrame, acfg: dict) -> pd.DataFrame:
    """Table 1: per-dataset mean D, sd D, d, CI, distinguishable, flip and tie rates."""
    out = []
    for tid, g in D.groupby("task_id", sort=True):
        x = g["D"].to_numpy()
        mean, sd = x.mean(), x.std(ddof=1)
        lo, hi = bootstrap_mean_ci(x, acfg["n_bootstrap"], acfg["ci_level"], acfg["rng_seed"])
        ref = int(np.sign(mean))
        out.append({
            "task_id": tid, "n_runs": len(x),
            "mean_acc_xgb": g["xgboost"].mean(), "mean_acc_mlp": g["mlp"].mean(),
            "mean_D": mean, "sd_D": sd,
            "d": mean / sd if sd > 0 else np.nan,
            "ci_low": lo, "ci_high": hi,
            "distinguishable": bool(lo > 0 or hi < 0),
            "reference": {1: "XGB", -1: "MLP", 0: "tie"}[ref],
            "flip_rate": float(np.mean(np.sign(x) == -ref)) if ref != 0 else np.nan,
            "tie_rate": float(np.mean(x == 0)),
        })
    t = pd.DataFrame(out)
    t["abs_d"] = t["d"].abs()
    cols = ["task_id", "dataset_id", "name", "n_samples", "n_features", "n_classes"]
    return meta[cols].merge(t, on="task_id", how="right")


def spearman_with_ci(a: np.ndarray, b: np.ndarray, n_boot: int, level: float, seed: int) -> dict:
    """Spearman rho across datasets with a percentile bootstrap CI (resampling datasets)."""
    n = len(a)
    if n < 3:
        return {"n": n, "rho": None, "ci_low": None, "ci_high": None}
    rho = spearmanr(a, b).statistic
    rng = np.random.default_rng(seed)
    boots = []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")  # constant resamples give nan; they are dropped
        for _ in range(n_boot):
            i = rng.integers(0, n, n)
            r = spearmanr(a[i], b[i]).statistic
            if np.isfinite(r):
                boots.append(r)
    q = (1 - level) / 2
    return {"n": n, "rho": float(rho), "ci_low": float(np.quantile(boots, q)),
            "ci_high": float(np.quantile(boots, 1 - q)), "n_boot_valid": len(boots)}


# ---------------------------------------------------------------- RQ3
def agreement_curves(D: pd.DataFrame, table1: pd.DataFrame, acfg: dict) -> pd.DataFrame:
    """P(sign of mean of k sampled runs == reference). A zero mean counts as disagreement.

    Computed for every dataset (indistinguishable ones are kept for the appendix and for
    the grey lines in Figure 2), with a `distinguishable` flag.
    """
    t1 = table1.set_index("task_id")
    out = []
    for tid, g in D.groupby("task_id", sort=True):
        x = g["D"].to_numpy()
        ref = SIGN[t1.loc[tid, "reference"]]
        rng = np.random.default_rng(acfg["rng_seed"])
        for k in acfg["ks"]:
            s = _sign(x[_draw_subsets(rng, acfg["n_resample"], len(x), k)].mean(axis=1), acfg)
            out.append({"task_id": tid, "distinguishable": bool(t1.loc[tid, "distinguishable"]),
                        "k": k,
                        "agreement": float(np.mean(s == ref)) if ref != 0 else np.nan,
                        "tie_rate": float(np.mean(s == 0))})
    return pd.DataFrame(out)


def min_k_table(curves: pd.DataFrame, table1: pd.DataFrame, threshold: float) -> pd.DataFrame:
    """Table 2: smallest k with agreement >= threshold (NaN if none of the tested ks reach it)."""
    rows = []
    for tid, g in curves.groupby("task_id", sort=True):
        ok = g.loc[g["agreement"] >= threshold, "k"]
        rows.append({"task_id": tid, "min_k": int(ok.min()) if len(ok) else np.nan,
                     "reached": bool(len(ok))})
    cols = ["task_id", "name", "abs_d", "distinguishable", "reference"]
    return table1[cols].merge(pd.DataFrame(rows), on="task_id")


# ---------------------------------------------------------------- RQ4
def two_way_eta2(M: np.ndarray) -> dict:
    """Sum-of-squares shares for a rows x cols table without replication (rows = split seeds)."""
    g = M.mean()
    ss_tot = float(((M - g) ** 2).sum())
    ss_row = float(M.shape[1] * ((M.mean(axis=1) - g) ** 2).sum())
    ss_col = float(M.shape[0] * ((M.mean(axis=0) - g) ** 2).sum())
    ss_res = ss_tot - ss_row - ss_col
    if ss_tot == 0:
        return {"ss_total": 0.0, "eta2_split": np.nan, "eta2_model": np.nan, "eta2_resid": np.nan}
    return {"ss_total": ss_tot, "eta2_split": ss_row / ss_tot, "eta2_model": ss_col / ss_tot,
            "eta2_resid": ss_res / ss_tot}


def variance_table(D: pd.DataFrame, table1: pd.DataFrame) -> pd.DataFrame:
    """Table 3: eta^2 of split seed, model seed and residual for D and for MLP accuracy."""
    t1 = table1.set_index("task_id")
    rows = []
    for tid, g in D.groupby("task_id", sort=True):
        for quantity, col in (("D", "D"), ("acc_mlp", "mlp")):
            M = g.pivot(index="split_seed", columns="model_seed", values=col).to_numpy()
            rows.append({"task_id": tid, "name": t1.loc[tid, "name"],
                         "distinguishable": bool(t1.loc[tid, "distinguishable"]),
                         "quantity": quantity, **two_way_eta2(M)})
    return pd.DataFrame(rows)


def variance_summary(t3: pd.DataFrame) -> pd.DataFrame:
    out = []
    for subset, df in (("distinguishable", t3[t3["distinguishable"]]), ("all", t3)):
        for quantity, g in df.groupby("quantity"):
            row = {"subset": subset, "quantity": quantity, "n_datasets": int(len(g))}
            for c in ("eta2_split", "eta2_model", "eta2_resid"):
                row[f"mean_{c}"] = g[c].mean()
                row[f"median_{c}"] = g[c].median()
            row["n_split_gt_model"] = int((g["eta2_split"] > g["eta2_model"]).sum())
            out.append(row)
    return pd.DataFrame(out)


# ---------------------------------------------------------------- RQ5
def _ttest_verdicts(samples: np.ndarray, alpha: float) -> np.ndarray:
    """Per row: +1 / -1 if the one-sample t-test of D against 0 (= paired t-test of the two
    accuracies) has p < alpha, else 0 (no conclusion). Rows with zero variance give p = nan
    in scipy and are therefore counted as no conclusion."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        p = ttest_1samp(samples, 0.0, axis=1).pvalue
    sig = np.nan_to_num(p, nan=1.0) < alpha
    return np.where(sig, np.sign(samples.mean(axis=1)), 0)


def protocol_table(D: pd.DataFrame, table1: pd.DataFrame, acfg: dict) -> pd.DataFrame:
    """Per dataset and protocol: wrong-verdict rate (claimed winner opposite to the reference)
    and no-winner rate (tie for P1-P3, non-significant for P4)."""
    t1 = table1.set_index("task_id")
    rows = []
    for tid, g in D.groupby("task_id", sort=True):
        x = g["D"].to_numpy()
        ref = SIGN[t1.loc[tid, "reference"]]
        for proto, k in acfg["protocols"].items():
            rng = np.random.default_rng(acfg["rng_seed"])
            samples = x[_draw_subsets(rng, acfg["n_resample"], len(x), k)]
            verdict = (_ttest_verdicts(samples, acfg["ttest_alpha"]) if proto == "P4"
                       else _sign(samples.mean(axis=1), acfg))
            rows.append({"task_id": tid, "name": t1.loc[tid, "name"],
                         "distinguishable": bool(t1.loc[tid, "distinguishable"]),
                         "protocol": proto, "k": k,
                         "wrong_rate": float(np.mean(verdict == -ref)) if ref != 0 else np.nan,
                         "correct_rate": float(np.mean(verdict == ref)) if ref != 0 else np.nan,
                         "no_winner_rate": float(np.mean(verdict == 0))})
    return pd.DataFrame(rows)


def protocol_summary(t4: pd.DataFrame) -> pd.DataFrame:
    out = []
    for subset, df in (("distinguishable", t4[t4["distinguishable"]]), ("all", t4)):
        for proto, g in df.groupby("protocol", sort=True):
            out.append({"subset": subset, "protocol": proto, "k": int(g["k"].iloc[0]),
                        "n_datasets": int(len(g)),
                        "mean_wrong_rate": g["wrong_rate"].mean(),
                        "mean_correct_rate": g["correct_rate"].mean(),
                        "mean_no_winner_rate": g["no_winner_rate"].mean()})
    return pd.DataFrame(out)


# ---------------------------------------------------------------- E1 (exploratory, plan v1.3 s.13)
def normal_approx_table(D: pd.DataFrame, table1: pd.DataFrame, acfg: dict, k: int = 5) -> pd.DataFrame:
    """E1: predict the single-run flip rate by Phi(-|d|).

    E1a: d from all 30 runs. E1b: d estimated from k runs drawn without replacement
    (B = n_resample draws, fresh default_rng(rng_seed) per dataset); sd = 0 gives p_hat = 0.
    Observed value: flip_adj = flip_rate + tie_rate / 2 (the normal model has no ties).
    """
    from scipy.stats import norm

    t1 = table1.set_index("task_id")
    rows = []
    for tid, g in D.groupby("task_id", sort=True):
        x = g["D"].to_numpy()
        rng = np.random.default_rng(acfg["rng_seed"])
        s = x[_draw_subsets(rng, acfg["n_resample"], len(x), k)]
        mean, sd = s.mean(axis=1), s.std(axis=1, ddof=1)
        with np.errstate(divide="ignore", invalid="ignore"):
            p5 = np.where(sd > 0, norm.cdf(-np.abs(mean / sd)), 0.0)
        r = t1.loc[tid]
        rows.append({
            "task_id": tid, "name": r["name"], "distinguishable": bool(r["distinguishable"]),
            "abs_d": r["abs_d"], "flip_rate": r["flip_rate"], "tie_rate": r["tie_rate"],
            "flip_adj": r["flip_rate"] + r["tie_rate"] / 2,
            "p_hat_30": float(norm.cdf(-r["abs_d"])),
            "p_hat5_median": float(np.median(p5)),
            "p_hat5_q10": float(np.quantile(p5, 0.10)),
            "p_hat5_q90": float(np.quantile(p5, 0.90)),
        })
    return pd.DataFrame(rows)


def normal_approx_summary(t5: pd.DataFrame) -> dict:
    from scipy.stats import pearsonr

    out = {}
    for subset, df in (("main_distinguishable", t5[t5["distinguishable"]]), ("appendix_all", t5)):
        e = {"n": int(len(df))}
        for label, col in (("E1a_p_hat_30", "p_hat_30"), ("E1b_p_hat5_median", "p_hat5_median")):
            err = (df[col] - df["flip_adj"]).abs()
            e[label] = {"mae": float(err.mean()), "max_abs_err": float(err.max()),
                        "pearson_r": float(pearsonr(df[col], df["flip_adj"]).statistic)
                        if len(df) >= 3 else None}
        e["E1b_p_hat5_q10_range"] = [float(df["p_hat5_q10"].min()), float(df["p_hat5_q10"].max())]
        e["E1b_p_hat5_q90_range"] = [float(df["p_hat5_q90"].min()), float(df["p_hat5_q90"].max())]
        e["E1b_mean_q90_minus_q10"] = float((df["p_hat5_q90"] - df["p_hat5_q10"]).mean())
        out[subset] = e
    out["note"] = "Exploratory, not pre-registered (experiment-plan v1.3 section 13)."
    return out
