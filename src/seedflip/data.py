"""Dataset selection from OpenML-CC18 and loading (experiment-plan.md section 3)."""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import openml

REPO_ROOT = Path(__file__).resolve().parents[2]
OPENML_CACHE = REPO_ROOT / "data" / "openml_cache"


def setup_openml_cache(cache_dir: Path = OPENML_CACHE) -> None:
    cache_dir.mkdir(parents=True, exist_ok=True)
    if hasattr(openml.config, "set_root_cache_directory"):
        openml.config.set_root_cache_directory(str(cache_dir))
    else:  # older openml versions
        openml.config.cache_directory = str(cache_dir)


def select_datasets(suite_id: int, min_samples: int, max_samples: int,
                    max_features: int, n_datasets: int) -> tuple[pd.DataFrame, str]:
    """Apply the fixed selection rule to the suite. Returns (selection, suite_name).

    n_features counts predictor columns only: OpenML's NumberOfFeatures quality
    includes the target column, so we subtract 1.
    """
    suite = openml.study.get_suite(suite_id)
    tasks = openml.tasks.list_tasks(task_id=list(suite.tasks), output_format="dataframe")
    tasks = tasks.rename(columns={"tid": "task_id", "did": "dataset_id"})
    df = pd.DataFrame({
        "task_id": tasks["task_id"].astype(int),
        "dataset_id": tasks["dataset_id"].astype(int),
        "name": tasks["name"].astype(str),
        "n_samples": tasks["NumberOfInstances"].astype(int),
        "n_features": tasks["NumberOfFeatures"].astype(int) - 1,
        "n_classes": tasks["NumberOfClasses"].astype(int),
    })
    df = df.sort_values("task_id").reset_index(drop=True)
    keep = (df["n_samples"] >= min_samples) & (df["n_samples"] <= max_samples) \
        & (df["n_features"] <= max_features)
    return df[keep].head(n_datasets).reset_index(drop=True), suite.name


def load_task(task_id: int):
    """Return X (DataFrame), y (int array), categorical column names, numeric column names."""
    from sklearn.preprocessing import LabelEncoder

    task = openml.tasks.get_task(task_id, download_splits=False)
    dataset = task.get_dataset()
    X, y, cat_ind, names = dataset.get_data(target=task.target_name, dataset_format="dataframe")
    cat_cols = [n for n, c in zip(names, cat_ind) if c]
    num_cols = [n for n, c in zip(names, cat_ind) if not c]
    X = X.copy()
    for c in cat_cols:  # object dtype so SimpleImputer/OneHotEncoder treat NaN uniformly
        X[c] = X[c].astype(object).where(X[c].notna(), np.nan)
    for c in num_cols:
        X[c] = X[c].astype(float)
    y = LabelEncoder().fit_transform(np.asarray(y).astype(str))
    return X, y, cat_cols, num_cols
