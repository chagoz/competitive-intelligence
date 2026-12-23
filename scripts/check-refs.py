#!/usr/bin/env python3
"""Resolve every section reference in the repo against the two rulebooks.

Section numbers are unique across rules/analysis-rules.md (method) and
rules/operating-rules.md (operations). A reference passes when the section
exists, and, if it names a rules file, exists in that file. Version-note
lines and the CHANGELOG are history and are skipped, and so are the
check samples under tests/checks/, which break rules on purpose.

It also fails on the retired wording "the run's record", which named no home:
what a run keeps goes in the run record, the Evidence Registry or settings
(docs/data-contract.md, Run memory).

Usage: python3 scripts/check-refs.py [repo_root]   exits 1 on any failure
"""
import re, sys, pathlib

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
RULES = {"analysis-rules.md": root / "rules/analysis-rules.md",
         "operating-rules.md": root / "rules/operating-rules.md"}
HISTORY = {"CHANGELOG.md"}
head = re.compile(r"^#{2,4} (\d+(?:\.\d+)*)[. ]")
owner = {}
for name, path in RULES.items():
    for line in path.read_text().splitlines():
        m = head.match(line)
        if m:
            if m.group(1) in owner and owner[m.group(1)] != name:
                print(f"DUPLICATE section {m.group(1)} in both rulebooks"); sys.exit(1)
            owner[m.group(1)] = name

ref = re.compile(r"(?:`?(analysis-rules|operating-rules)(?:\.md)?`?,? )?(?:§ ?|\b[Ss]ections? )(\d+(?:\.\d+)*)")
def is_history(line):
    s = line.lstrip()
    return s.startswith("*v") and "changes" in s

RETIRED = re.compile(r"\bruns?['\u2019]s? records?\b", re.I)
fails, count = [], 0
for f in sorted(root.rglob("*")):
    rel = f.relative_to(root).as_posix()
    if f.suffix not in {".md", ".py", ".sh"} or rel.startswith(".git/") or rel in HISTORY or rel == "scripts/check-refs.py" or rel.startswith("tests/checks/"):
        continue
    for n, line in enumerate(f.read_text().splitlines(), 1):
        if is_history(line):
            continue
        if f.suffix == ".md" and RETIRED.search(line) and "retired wording" not in line:
            fails.append(f"{rel}:{n}: retired wording \"{RETIRED.search(line).group(0)}\": name the run record's part, the Evidence Registry or settings")
        for m in ref.finditer(line):
            named, sec = m.group(1), m.group(2)
            count += 1
            if sec not in owner:
                fails.append(f"{rel}:{n}: §{sec} does not exist")
            elif named and owner[sec] != named + ".md":
                fails.append(f"{rel}:{n}: §{sec} is in {owner[sec]}, not {named}.md")

print(f"{count} references checked, {len(fails)} failures")
for x in fails:
    print("  " + x)
sys.exit(1 if fails else 0)
