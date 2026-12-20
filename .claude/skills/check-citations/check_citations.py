"""Cross-check paper/main.tex citations against paper/references.bib.

Offline checks (always): cited keys missing from the .bib, .bib entries never cited,
duplicate keys, entries with no DOI / arXiv eprint / URL to verify them by, and leftover
[待查證] or [MOCK] markers in either file.
Online check (--online): each DOI must be registered (doi.org handle API, so publisher sites
that block scripts do not matter) and each arXiv eprint must have an abstract page whose
title matches the .bib title.

Usage (from the repo root):
    python .claude/skills/check-citations/check_citations.py [--online]
Exit code 0 = no problems.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TEX, BIB = ROOT / "paper" / "main.tex", ROOT / "paper" / "references.bib"


def parse_bib(text: str) -> list[dict]:
    entries = []
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", text):
        depth, i = 1, m.end()
        while depth and i < len(text):
            depth += {"{": 1, "}": -1}.get(text[i], 0)
            i += 1
        body = text[m.end():i - 1]
        fields = {k.lower(): v.strip() for k, v in
                  re.findall(r"(\w+)\s*=\s*\{((?:[^{}]|\{[^{}]*\})*)\}", body)}
        entries.append({"type": m.group(1).lower(), "key": m.group(2), **fields})
    return entries


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", re.sub(r"\\[a-z]+|[{}]", "", s.lower()))


def fetch(url: str) -> tuple[int, str]:
    req = urllib.request.Request(url, headers={"User-Agent": "citation-check/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.read(200_000).decode("utf-8", "replace")
    except Exception as e:  # noqa: BLE001
        return getattr(e, "code", 0) or 0, str(e)


def doi_registered(doi: str) -> tuple[bool, str]:
    """Ask the DOI registry itself; responseCode 1 means the DOI exists."""
    code, body = fetch(f"https://doi.org/api/handles/{doi}")
    try:
        rc = json.loads(body).get("responseCode")
    except (ValueError, AttributeError):
        return False, f"HTTP {code}"
    return rc == 1, f"responseCode {rc}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--online", action="store_true")
    args = ap.parse_args()
    tex = "\n".join(l for l in TEX.read_text(encoding="utf-8").splitlines()
                    if not l.lstrip().startswith("%"))
    bib_text = BIB.read_text(encoding="utf-8")
    entries = parse_bib(bib_text)
    keys = [e["key"] for e in entries]
    cited = {k.strip() for g in re.findall(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}", tex)
             for k in g.split(",")}
    problems = []
    problems += [f"cited but not in .bib: {k}" for k in sorted(cited - set(keys))]
    problems += [f"in .bib but never cited: {k}" for k in sorted(set(keys) - cited)]
    problems += [f"duplicate .bib key: {k}" for k in sorted({k for k in keys if keys.count(k) > 1})]
    for e in entries:
        if not any(f in e for f in ("doi", "eprint", "url")):
            problems.append(f"{e['key']}: no doi/eprint/url to verify it")
    for name, text in (("main.tex", tex), ("references.bib", bib_text)):
        for marker in ("[待查證]", "[MOCK]"):
            if marker in text:
                problems.append(f"{name} still contains {marker}")

    print(f"{len(entries)} .bib entries, {len(cited)} cited keys.")
    if args.online and fetch("https://doi.org/")[0] == 0:
        problems.append("--online: cannot reach doi.org (no network?); online checks skipped")
        args.online = False
    if args.online:
        for e in entries:
            if "doi" in e:
                ok, info = doi_registered(e["doi"])
                print(f"{'OK  ' if ok else 'FAIL'} {e['key']}: doi {e['doi']} -> {info}")
                if not ok:
                    problems.append(f"{e['key']}: DOI not confirmed by doi.org ({info})")
            if "eprint" in e:
                code, html = fetch(f"https://arxiv.org/abs/{e['eprint']}")
                m = re.search(r'<meta name="citation_title" content="([^"]+)"', html)
                ok = code == 200 and m and norm(m.group(1)) == norm(e.get("title", ""))
                print(f"{'OK  ' if ok else 'FAIL'} {e['key']}: arXiv {e['eprint']} -> {code}"
                      + ("" if ok else f" (page title: {m.group(1) if m else 'not found'})"))
                if not ok:
                    problems.append(f"{e['key']}: arXiv page missing or title differs")
    for p in problems:
        print("PROBLEM", p)
    print(f"{len(problems)} problem(s).")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
