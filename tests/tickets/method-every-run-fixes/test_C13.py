"""C13 (S16): SKILL.md Step 4 says groups 2 to 4 are scanned every run and
reported only when they clear the eventfulness bar; no "only on a change"
scanning condition.

Reads <pr_root>/skills/weekly-digest/SKILL.md, section "### Step 4" (up to
the next "### " heading):
- no sentence holds "scan" and "only on a change" (case-insensitive), and
  none holds "only on a change" before any word on reporting;
- a sentence names groups 2 to 4 with "every run", "each run", "every
  week", "each week" or "always";
- a sentence ties reporting to the bar: "eventfulness bar" with "report",
  "reach", "enter", "show", "appear" or "output".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

EVERY = ["every run", "each run", "every week", "each week", "always", "every digest"]
REPORT = ["report", "reach", "enter", "show", "appear", "output"]


def main():
    if len(sys.argv) != 2:
        print("usage: test_C13.py <pr_root>")
        return 1
    path = os.path.join(sys.argv[1], "skills", "weekly-digest", "SKILL.md")
    try:
        text = open(path, encoding="utf-8").read()
    except OSError as e:
        print(f"FAIL: cannot read {path}: {e}")
        return 1
    m = re.search(r"(?ms)^### Step 4\b[^\n]*\n(.*?)(?=^### )", text)
    if not m:
        print("FAIL\n- SKILL.md has no '### Step 4' section")
        return 1
    errors = []
    sents = [s.lower() for s in re.split(r"(?<=[.!?])\s+", " ".join(m.group(1).split()))]
    for s in sents:
        if "only on a change" in s and ("scan" in s or not any(w in s for w in REPORT)):
            errors.append(f"Step 4 still scans groups 2 to 4 only on a change: '{s[:140]}'")
    if not any(re.search(r"groups? 2 to 4", s) and any(w in s for w in EVERY) for s in sents):
        errors.append("Step 4 does not say groups 2 to 4 are scanned every run")
    if not any("eventfulness bar" in s and any(w in s for w in REPORT) for s in sents):
        errors.append("Step 4 does not say groups 2 to 4 are reported only when they clear the eventfulness bar")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
