---
name: audit-paper-numbers
description: Check that every number quoted in paper/main.tex matches results/ and that no placeholder ([MOCK], TODO, ??, [待查證]) is left. Use before compiling or submitting the paper, and after any change to results/ or main.tex.
---

# Audit paper numbers against results/

Project rule: every number in the paper must come from `results/`. This skill checks it.

## Run

From the repo root (any Python 3.9+, no extra packages):

```bash
python .claude/skills/audit-paper-numbers/audit.py
```

Each line is `OK` or `MISS` for one claim, then `PLACEHOLDER` lines for leftovers.
Exit code 0 means all claims were found and nothing is left over.

## How it works

`claims.json` lists 40 headline numbers (flip rate, Spearman rho and CI, Table 2 protocol
rates, RQ4 variance shares, E1, R1 robustness, Appendix A). Each claim names:

- `file` and either `path` (dotted path into a JSON file) or `where` + `column` (one CSV row)
- `format`: `pct1` (0.1175 -> `11.8\%`), `dec2` / `dec3`, `frac_of` (`28/450` -> `28 of 450`), `frac_slash`
- `anchor` (optional): a phrase that must be on the same line of `main.tex`, so a number
  that happens to appear elsewhere does not count

## When a claim fails

1. `MISS`: the formatted value is not on the anchored line. Decide which side is wrong:
   if `results/` changed (rerun), update the paper; if the paper was edited by hand, fix the
   paper. Never edit `results/` to match the paper.
2. `ERROR ... cannot read source`: a results file or key was renamed; update `claims.json`.
3. `PLACEHOLDER`: remove it before submission.

## Adding a claim

When the paper quotes a new number, add an entry to `claims.json` with an anchor phrase
from the same sentence or table row, then rerun.

This only checks the numbers listed in `claims.json`; it does not prove the prose is right.
Report what you checked and any number in the paper that has no claim yet.
