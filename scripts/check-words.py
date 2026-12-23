#!/usr/bin/env python3
"""Fail when a method file breaks a word rule that a search can check.

The rules live in rules/language-guidelines.md; this script only finds the
lines that break them, so a change is checked the same way every time:

- "move", "moved" or "moves" for what a competitor does (Words to avoid).
  Moving data, items, stories or regulations is fine; the patterns below name
  a competitor-side subject. A sentence naming the company itself ("Groundline
  moved") or the noun ("a move on pricing") is not caught: review still reads for it.
- Threat before Talk or Implement in reader text (Meta order). Tables keep
  their own column order, so table rows are skipped.

Files read: templates/, rules/, skills/ and docs/, except docs/history.md
(past wording, kept as it was) and docs/examples/.

Usage: python3 scripts/check-words.py [repo_root]   exits 1 on any finding
"""
import pathlib
import re
import sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")

MOVE = re.compile(
    r"\b(?:they|their|competitor|competitors|company|companies|descriptor|boilerplate|"
    r"headline|market|rival|rivals|vendor|vendors|they're|they’re)\s+(?:(?:is|are|has|have|had|was|were)\s+)?(?:moved|moves|moving)\b"
    r"|\bwhat\s+moved\b|\b(?:their|its)\s+moves\b|\bmoved\s+in\s+the\s+category\b",
    re.I,
)
# A watch topic's labels name how a topic changes, not a competitor.
MOVE_OK = re.compile(r"where it moves|how often it moves", re.I)
THREAT_FIRST = re.compile(
    r"\bthreat\s*(?:,|then|and|·)\s*(?:then\s+)?Talk(?:/Implement| or Implement)\b"
    r"|threat \d\s*·\s*(?:🗣️\s*|🔧\s*)?(?:Talk|Implement)\b",
    re.I,
)
AVOID_ROW = re.compile(r"^\|\s*Move, for what the system finds")

files = []
for folder in ("templates", "rules", "skills", "docs"):
    for path in sorted((root / folder).rglob("*.md")):
        rel = path.relative_to(root).as_posix()
        if rel == "docs/history.md" or rel.startswith("docs/examples/"):
            continue
        files.append((rel, path))

found = []
for rel, path in files:
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if AVOID_ROW.match(line):
            continue
        for m in MOVE.finditer(line):
            if not MOVE_OK.search(line[max(0, m.start() - 12):m.end() + 20]):
                found.append(f"{rel}:{n}: 'move' for what a competitor does: \"{m.group(0)}\". Write 'change' or say what they did.")
        if not line.lstrip().startswith("|") and THREAT_FIRST.search(line):
            found.append(f"{rel}:{n}: threat before Talk or Implement. In text, Talk or Implement comes first, then the threat, then the story.")

for f in found:
    print(f"FAIL {f}")
print(f"{len(files)} files checked, {len(found)} finding(s)")
sys.exit(1 if found else 0)
