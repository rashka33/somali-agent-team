#!/usr/bin/env python3
"""Bilingual parity check — Somali Agent Team.

Every user-facing English document must have a Somali twin (X.so.md)
with the same section structure: the same sequence of header levels.
Headers are translated, so we compare the *shape* (levels in order),
not the words.

Scope (the repo's bilingual document set):
  - README.md at the root
  - agents/, providers/, docs/, community-mode/, missions/  (all .md)
  - platforms/*/SETUP-*.md

Exempt: reports (BUILD-REPORT.md, REBUILD-REPORT.md), LICENSE,
memory/ and learning/ working files, skills (method files are
English-first with Somali where noted), generated team folders.

    python3 scripts/check_parity.py

Exit 0 = parity holds. Exit 1 = gaps listed.
Standard library only.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXEMPT_NAMES = {"BUILD-REPORT.md", "REBUILD-REPORT.md"}


def header_shape(path):
    shape = []
    in_fence = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            if line[level:level + 1] == " ":
                shape.append(level)
    return shape


def collect():
    files = []
    if (ROOT / "README.md").exists():
        files.append(ROOT / "README.md")
    if (ROOT / "CONTRIBUTING.md").exists():
        files.append(ROOT / "CONTRIBUTING.md")
    for d in ["agents", "providers", "docs", "community-mode", "missions"]:
        files += sorted((ROOT / d).glob("*.md"))
    files += sorted(ROOT.glob("platforms/*/SETUP-*.md"))
    out = []
    for f in files:
        if f.name.endswith(".so.md") or f.name in EXEMPT_NAMES:
            continue
        out.append(f)
    return out


def main():
    problems = []
    checked = 0
    for en in collect():
        so = en.with_name(en.name.replace(".md", ".so.md"))
        checked += 1
        if not so.exists():
            problems.append(f"MISSING TWIN: {en.relative_to(ROOT)} -> {so.name} not found")
            continue
        a, b = header_shape(en), header_shape(so)
        if a != b:
            problems.append(
                f"STRUCTURE DIFFERS: {en.relative_to(ROOT)} headers {a} "
                f"vs {so.relative_to(ROOT)} headers {b}")
    print(f"Checked {checked} English documents for Somali twins.")
    if problems:
        print(f"PARITY: FAIL — {len(problems)} problem(s):")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("PARITY: PASS — every document has a Somali twin with matching section structure.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
