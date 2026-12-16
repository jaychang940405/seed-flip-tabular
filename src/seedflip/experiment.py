"""Training runs: one task x all (split seed, model seed) x {XGBoost, MLP}.

Implements experiment-plan.md sections 3-5. Preprocessing is fit on the training
split only and its output is shared by both models, so they get identical inputs.
"""
from __future__ import annotations

import hashlib
import time
import warnings

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.exceptions import ConvergenceWarning
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, balanced_accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from xgboost import XGBClassifier

from .data import load_task, setup_openml_cache

RAW_COLUMNS = ["task_id", "dataset_id", "dataset_name", "n_samples", "n_features", "n_classes",
               "split_seed", "model_seed", "model", "accuracy", "balanced_accuracy",
               "fit_time_sec", "converged"]


def make_preprocessor(cat_cols, num_cols) -> ColumnTransformer:
    num = Pipeline([("impute", SimpleImputer(strategy="median")), ("scale", StandardScaler())])
    cat = Pipeline([("impute", SimpleImputer(strategy="most_frequent")),
                    ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False))])
    transformers = []
    if num_cols:
        transformers.append(("num", num, num_cols))
    if cat_cols:
        transformers.append(("cat", cat, cat_cols))
    return ColumnTransformer(transformers, remainder="drop", sparse_threshold=0.0)


def make_model(name: str, seed: int, cfg: dict):
    if name == "xgboost":
        return XGBClassifier(random_state=seed, n_jobs=cfg["models"]["xgboost"].get("n_jobs", 1))
    if name == "mlp":
        return MLPClassifier(random_state=seed, **cfg["models"].get("mlp", {}))
    raise ValueError(name)


def _hash(a: np.ndarray) -> str:
    return hashlib.md5(np.ascontiguousarray(a, dtype=np.float64).tobytes()).hexdigest()


def run_task(meta: dict, cfg: dict, split_seed: int) -> tuple[list[dict], list[dict]]:
    """All model seeds and both models for one (task, split seed).

    Returns (raw rows, determinism rows). Determinism rows store a hash of the
    XGBoost predicted probabilities per model seed, for the determinism check.
    """
    setup_openml_cache()
    X, y, cat_cols, num_cols = load_task(int(meta["task_id"]))
    X_tr, X_te, y_tr, y_te = train_test_split(
        X, y, test_size=cfg["split"]["test_size"], random_state=split_seed,
        stratify=y if cfg["split"]["stratify"] else None)
    pre = make_preprocessor(cat_cols, num_cols)
    Z_tr = pre.fit_transform(X_tr)
    Z_te = pre.transform(X_te)

    rows, det = [], []
    for m in cfg["models"]["model_seeds"]:
        for name in ("xgboost", "mlp"):
            model = make_model(name, m, cfg)
            with warnings.catch_warnings(record=True) as w:
                warnings.simplefilter("always", ConvergenceWarning)
                t0 = time.perf_counter()
                model.fit(Z_tr, y_tr)
                fit_time = time.perf_counter() - t0
            converged = not any(issubclass(x.category, ConvergenceWarning) for x in w)
            pred = model.predict(Z_te)
            rows.append({
                "task_id": int(meta["task_id"]), "dataset_id": int(meta["dataset_id"]),
                "dataset_name": meta["name"], "n_samples": int(meta["n_samples"]),
                "n_features": int(meta["n_features"]), "n_classes": int(meta["n_classes"]),
                "split_seed": split_seed, "model_seed": m, "model": name,
                "accuracy": accuracy_score(y_te, pred),
                "balanced_accuracy": balanced_accuracy_score(y_te, pred),
                "fit_time_sec": round(fit_time, 4), "converged": converged,
            })
            if name == "xgboost":
                det.append({"task_id": int(meta["task_id"]), "split_seed": split_seed,
                            "model_seed": m, "proba_md5": _hash(model.predict_proba(Z_te))})
    # sanity: the loaded data must match the selection metadata
    assert X.shape[0] == int(meta["n_samples"]), (X.shape, meta)
    assert len(np.unique(y)) == int(meta["n_classes"]), meta
    if X.shape[1] != int(meta["n_features"]):
        print(f"[warn] task {meta['task_id']}: loaded {X.shape[1]} features, "
              f"metadata says {meta['n_features']}", flush=True)
    return rows, det
