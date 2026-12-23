"""C1: the method says the sheet check runs on this run's record before the
pick list, and the run record's Log has the write plan format.

Reads <pr_root>/skills/weekly-digest/SKILL.md and <pr_root>/docs/data-contract.md:
- the text of Step 9 and Step 10 (from "### Step 9" to "## Phase 2") names
  `--record`, and has a sentence, read with the one after it, that says a
  FAIL (the word "fail") means the run writes the lines first ("write") and
  shows no pick list ("pick list");
- the line starting "Command, sheet:" mentions `--record`, and a line
  starting "Command, record:" runs `digest_check.py record`;
- docs/data-contract.md's Run memory names the Log bullets
  "Write plan line:", "Result: written", "Result: failed" and
  "Write plan ran:".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys


def flat(s):
    return " ".join(s.split())


def sentences(s):
    return re.split(r"(?<=[.!?])\s+", flat(s))


def main():
    if len(sys.argv) != 2:
        print("usage: test_C1_skill.py <pr_root>")
        return 1
    root = sys.argv[1]
    try:
        skill = open(os.path.join(root, "skills", "weekly-digest", "SKILL.md"), encoding="utf-8").read()
        contract = open(os.path.join(root, "docs", "data-contract.md"), encoding="utf-8").read()
    except OSError as e:
        print(f"FAIL: cannot read: {e}")
        return 1
    errors = []
    m = re.search(r"(?ms)^### Step 9\b.*?(?=^## Phase 2)", skill)
    if not m:
        errors.append("SKILL.md has no Step 9 to Phase 2 text")
    else:
        gate = m.group(0)
        if "--record" not in gate:
            errors.append("Step 9 or Step 10 does not say the sheet check runs with --record on this run's record")
        ss = sentences(gate)
        hit = False
        for i in range(len(ss)):
            w = " ".join(ss[i:i + 2]).lower()
            if re.search(r"\bfail", w) and "pick list" in w and "write" in w and ("record" in w or "plan" in w):
                hit = True
                break
        if not hit:
            errors.append("Step 9 or Step 10 does not say a FAIL means the run writes the missing plan lines first and shows no pick list until the check passes")
    cmd_sheet = [l for l in skill.splitlines() if l.startswith("Command, sheet:")]
    if not cmd_sheet or not any("--record" in l for l in cmd_sheet):
        errors.append("the 'Command, sheet:' line does not mention --record")
    cmd_record = [l for l in skill.splitlines() if l.startswith("Command, record:")]
    if not cmd_record or not any("digest_check.py record" in l for l in cmd_record):
        errors.append("no 'Command, record:' line running 'digest_check.py record'")
    rm = re.search(r"(?ms)^## Run memory\b.*?(?=^## )", contract)
    if not rm:
        errors.append("docs/data-contract.md has no Run memory section")
    else:
        for k in ["Write plan line:", "Result: written", "Result: failed", "Write plan ran:"]:
            if k not in rm.group(0):
                errors.append(f"docs/data-contract.md Run memory does not name the Log form '{k}'")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
