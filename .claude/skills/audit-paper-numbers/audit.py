"""Check that numbers quoted in paper/main.tex match the files in results/.

Each claim in claims.json names a value in results/ (a JSON path or a CSV cell),
how the paper formats it, and optionally an anchor: a phrase that must appear on the
same line of main.tex. Also flags leftover placeholders ([MOCK], \\mock{, TODO, ??, [待查證]).

Usage (from the repo root):
    python .claude/skills/audit-paper-numbers/audit.py
Exit code 0 = every claim found, no placeholders; 1 = something to fix.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def fmt(value, kind: str) -> str:
    if kind == "pct1":
        return f"{float(value) * 100:.1f}\\%"
    if kind.startswith("dec"):
        return f"{float(value):.{int(kind[3:])}f}"
    if kind == "frac_slash":          # "6/6" style, from two numbers
        return f"{int(value[0])}/{int(value[1])}"
    if kind == "frac_of":             # "28/450" -> "28 of 450"
        a, b = str(value).split("/")
        return f"{a} of {b}"
    if kind == "raw":
        return str(value)
    raise ValueError(f"unknown format {kind}")


def lookup(claim: dict):
    src = ROOT / claim["file"]
    if src.suffix == ".json":
        node = json.loads(src.read_text(encoding="utf-8"))
        for key in claim["path"].split("."):
            node = node[int(key)] if isinstance(node, list) else node[key]
        return node
    with src.open(encoding="utf-8", newline="") as f:
        rows = [r for r in csv.DictReader(f)
                if all(r[k] == v for k, v in claim.get("where", {}).items())]
    if len(rows) != 1:
        raise LookupError(f"{claim['file']} where={claim.get('where')}: {len(rows)} rows")
    cols = claim["column"]
    return [rows[0][c] for c in cols] if isinstance(cols, list) else rows[0][cols]


def main() -> int:
    tex = (ROOT / "paper" / "main.tex").read_text(encoding="utf-8")
    lines = [l for l in tex.splitlines() if not l.lstrip().startswith("%")]
    claims = json.loads((HERE / "claims.json").read_text(encoding="utf-8"))
    bad = 0
    for c in claims:
        try:
            expected = fmt(lookup(c), c["format"])
        except Exception as e:  # noqa: BLE001
            print(f"ERROR {c['id']}: cannot read source ({e})")
            bad += 1
            continue
        anchor = c.get("anchor")
        hit = any(expected in l and (anchor is None or anchor in l) for l in lines)
        print(f"{'OK  ' if hit else 'MISS'} {c['id']:<28} expect {expected!r}"
              + (f" near {anchor!r}" if anchor else ""))
        bad += not hit
    body = "\n".join(lines)
    body = re.sub(r"^\s*\\(re)?newcommand.*$", "", body, flags=re.M)  # macro definitions
    for pat in [r"\[MOCK\]", r"\\mock\{", r"\\todo\{", r"\bTODO\b", r"\?\?", r"\[待查證\]"]:
        for m in re.finditer(pat, body):
            print(f"PLACEHOLDER {pat!r}: ...{body[max(0, m.start()-40):m.end()+40]!r}...")
            bad += 1
    print(f"\n{len(claims)} claims checked, {bad} problem(s).")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
