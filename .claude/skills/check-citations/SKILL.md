---
name: check-citations
description: Cross-check \cite keys in paper/main.tex against paper/references.bib and verify each reference online (DOI is registered, arXiv title matches). Use after adding or editing references and before submission.
---

# Check citations

Project rule: never invent references; anything unverified is marked [待查證].

## Run

From the repo root (standard library only):

```bash
python .claude/skills/check-citations/check_citations.py            # offline checks
python .claude/skills/check-citations/check_citations.py --online   # also query doi.org and arxiv.org
```

Offline it reports: cited keys missing from the `.bib`, entries never cited, duplicate keys,
entries without a DOI, arXiv eprint or URL, and leftover `[待查證]` / `[MOCK]` markers.
`--online` also checks that every DOI is registered (doi.org handle API, `responseCode` 1; it
never contacts publisher sites) and that every arXiv abstract page carries the same title as
the `.bib` entry. The DOI check does not compare titles.

## When something fails

- Missing key: fix the typo in `main.tex` or add the entry. Take BibTeX only from an
  official source (`https://arxiv.org/bibtex/<id>`, Crossref, or the publisher), never
  from memory.
- Never cited: remove the entry or cite it where it is actually used.
- Title differs on arXiv: open the page; the paper may have been retitled in a later version.
  Fix the `.bib`, not the source.
- `cannot reach doi.org`: a network problem, not a citation error; rerun when online.

The script checks that a reference exists, not that the paper says what we claim. When a
sentence attributes a finding to a source, read that source's abstract and mark the claim
[待查證] if it cannot be confirmed.
