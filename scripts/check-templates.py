#!/usr/bin/env python3
"""Fail when the same content block exists in two templates.

Each template exists once; surface differences live in read-layer adapters
(docs/data-contract.md, Read layers). A block is a paragraph separated by blank
lines, compared after collapsing whitespace. Blocks shorter than 60 characters,
headings, dividers and version-note lines are ignored, since short labels
legitimately repeat.

Usage: python3 scripts/check-templates.py [repo_root]   exits 1 on any duplicate
"""
import re, sys, pathlib

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
seen = {}
dupes = []
for path in sorted((root / "templates").glob("*.md")):
    for block in re.split(r"\n\s*\n", path.read_text()):
        text = " ".join(block.split())
        if len(text) < 60 or text.startswith("#") or text == "---":
            continue
        if text.startswith("*v") and "changes" in text:
            continue
        other = seen.get(text)
        if other and other != path.name:
            dupes.append((other, path.name, text[:80]))
        seen.setdefault(text, path.name)
for a, b, t in dupes:
    print(f"DUPLICATE block in {a} and {b}: {t}...")
print("PASS" if not dupes else f"FAIL: {len(dupes)} duplicate block(s)")
sys.exit(1 if dupes else 0)
