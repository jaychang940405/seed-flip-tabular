---
name: reproduce-results
description: Regenerate all tables, summaries and figures from results/raw_runs.csv in a scratch folder and confirm they match the committed results/. Use to verify reproducibility, after changing analysis code, or before a release.
---

# Reproduce and verify results

## Quick check (about 10 seconds, no retraining)

From the repo root, with the project venv (`requirements.txt`):

```bash
.venv/Scripts/python .claude/skills/reproduce-results/verify_reproduction.py   # Windows
.venv/bin/python .claude/skills/reproduce-results/verify_reproduction.py       # Linux/macOS
```

It copies `results/raw_runs.csv` and `results/datasets.csv` to a temporary folder, runs
`scripts/analyze.py` and `scripts/robustness.py` there, and compares every regenerated
CSV and JSON with `results/` (relative tolerance 1e-9). It never writes to `results/`
or `paper/figures/`. Add `--keep` to keep the scratch folder and open the figures.

Expected: 22 data files `OK`, 3 figures regenerated, `0 problem(s)`.
Figures are matched by name only, because PDF files embed timestamps; compare them by eye.

## Full rerun (about 4 minutes, retrains all 900 fits)

Only when the training code or config changed, or to show end-to-end reproduction:

```bash
python scripts/run_experiments.py   # -> results/raw_runs.csv (overwrites)
python scripts/analyze.py
python scripts/robustness.py
git diff --stat results/            # should be empty apart from env.txt
```

Seeds are fixed in `configs/experiment.yaml`; each fit uses one thread, so results do not
depend on the number of workers.

## If something differs

- Report the file and the first differing cell; do not overwrite `results/` to make it pass.
- A difference after editing `src/seedflip/` means the edit changed a result: run the
  `audit-paper-numbers` skill to see which numbers in the paper are affected.
