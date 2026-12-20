"""Regenerate every table, figure and summary from results/raw_runs.csv in a scratch
folder and compare them with the committed files in results/. Never writes to results/
or paper/figures/.

Usage (from the repo root, with the project's venv):
    python .claude/skills/reproduce-results/verify_reproduction.py [--keep]

Exit code 0 = every regenerated file matches; 1 = a difference or a missing file.
Retraining (scripts/run_experiments.py, ~4 min) is NOT done here; see SKILL.md.
"""
from __future__ import annotations

import argparse
import json
import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
RES = ROOT / "results"
RTOL, ATOL = 1e-9, 1e-12


def same_json(a, b, path="") -> list[str]:
    if isinstance(a, dict) and isinstance(b, dict):
        out = [f"{path}.{k}: only in one file" for k in set(a) ^ set(b)]
        for k in set(a) & set(b):
            out += same_json(a[k], b[k], f"{path}.{k}")
        return out
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return [f"{path}: length {len(a)} vs {len(b)}"]
        return [m for i, (x, y) in enumerate(zip(a, b)) for m in same_json(x, y, f"{path}[{i}]")]
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        if (isinstance(a, float) and math.isnan(a)) and (isinstance(b, float) and math.isnan(b)):
            return []
        return [] if math.isclose(a, b, rel_tol=RTOL, abs_tol=ATOL) else [f"{path}: {a} vs {b}"]
    return [] if a == b else [f"{path}: {a!r} vs {b!r}"]


def same_csv(new: Path, old: Path) -> list[str]:
    a, b = pd.read_csv(new), pd.read_csv(old)
    if list(a.columns) != list(b.columns) or a.shape != b.shape:
        return [f"shape/columns differ: {a.shape} vs {b.shape}"]
    out = []
    for c in a.columns:
        if pd.api.types.is_numeric_dtype(a[c]) and pd.api.types.is_numeric_dtype(b[c]):
            x, y = a[c].to_numpy(float), b[c].to_numpy(float)
            bad = ~((abs(x - y) <= ATOL + RTOL * abs(y)) | (pd.isna(x) & pd.isna(y)))
            if bad.any():
                i = int(bad.argmax())
                out.append(f"column {c}: row {i} {x[i]} vs {y[i]} ({int(bad.sum())} cells)")
        elif not a[c].astype(str).equals(b[c].astype(str)):
            out.append(f"column {c}: text differs")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--keep", action="store_true", help="keep the scratch folder")
    args = ap.parse_args()
    tmp = Path(tempfile.mkdtemp(prefix="repro_"))
    for f in ("raw_runs.csv", "datasets.csv"):
        shutil.copy2(RES / f, tmp / f)
    for cmd in (["scripts/analyze.py", "--results", str(tmp), "--figures", str(tmp / "figures")],
                ["scripts/robustness.py", "--results", str(tmp)]):
        r = subprocess.run([sys.executable, *cmd], cwd=ROOT, capture_output=True, text=True)
        if r.returncode:
            print(f"FAILED: {' '.join(cmd)}\n{r.stderr[-2000:]}")
            return 1

    problems = 0
    produced = sorted(p for p in tmp.rglob("*") if p.suffix in (".csv", ".json")
                      and p.name not in ("raw_runs.csv", "datasets.csv"))
    for new in produced:
        rel = new.relative_to(tmp)
        old = RES / rel
        if not old.exists():
            print(f"MISSING in results/: {rel}")
            problems += 1
            continue
        diffs = (same_json(json.loads(new.read_text(encoding="utf-8")),
                           json.loads(old.read_text(encoding="utf-8")))
                 if new.suffix == ".json" else same_csv(new, old))
        print(f"{'OK  ' if not diffs else 'DIFF'} {rel}")
        for d in diffs[:5]:
            print(f"      {d}")
        problems += bool(diffs)
    figs = sorted((tmp / "figures").glob("*.pdf"))
    for f in figs:
        exists = (ROOT / "paper" / "figures" / f.name).exists()
        print(f"{'OK  ' if exists else 'MISSING'} figure {f.name} regenerated"
              f"{'' if exists else ' but not in paper/figures/'}")
        problems += not exists
    print(f"\n{len(produced)} data files and {len(figs)} figures regenerated in {tmp}; "
          f"{problems} problem(s).")
    print("Figures are compared by name only (PDF bytes embed timestamps); "
          "open them to compare visually.")
    if not args.keep:
        shutil.rmtree(tmp, ignore_errors=True)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
