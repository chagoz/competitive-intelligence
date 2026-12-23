"""C2: the write pass saves any unsaved plan line before the result message,
and the improvements message never offers to finish this run's updates.

Reads <pr_root>/skills/weekly-digest/SKILL.md:
- Phase 2 (from "## Phase 2" to "## Phase 3") names `digest_check.py record`,
  and has a sentence, read with the one after it, that names a plan line
  ("plan line" or "write plan") left without a result ("without a result",
  "no result" or "has no result") and "before the result";
- Phase 3 (from "## Phase 3" to the next "## " heading) has none of
  (case-insensitive) "record updates", "finish this run",
  "write them now", "plan line", "deferred", "unsaved", "unwritten";
- no sentence in SKILL.md allows deferring the write plan to the write pass:
  every sentence that has "defer" and "write pass" also has a negation
  ("never", "not", "no ").
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

PHASE3_BANNED = ["record updates", "finish this run",
                 "write them now", "plan line", "deferred", "unsaved", "unwritten"]


def sentences(s):
    return re.split(r"(?<=[.!?])\s+", " ".join(s.split()))


def main():
    if len(sys.argv) != 2:
        print("usage: test_C2_skill.py <pr_root>")
        return 1
    path = os.path.join(sys.argv[1], "skills", "weekly-digest", "SKILL.md")
    try:
        skill = open(path, encoding="utf-8").read()
    except OSError as e:
        print(f"FAIL: cannot read {path}: {e}")
        return 1
    errors = []
    m2 = re.search(r"(?ms)^## Phase 2\b.*?(?=^## Phase 3)", skill)
    if not m2:
        errors.append("SKILL.md has no Phase 2 section")
    else:
        p2 = m2.group(0)
        if "digest_check.py record" not in p2:
            errors.append("Phase 2 does not run 'digest_check.py record' before the result message")
        ss = sentences(p2)
        hit = False
        for i in range(len(ss)):
            w = " ".join(ss[i:i + 2]).lower().replace("’", "'")
            if (("plan line" in w or "write plan" in w)
                    and re.search(r"without a result|no result|has no result", w)
                    and "before the result" in w):
                hit = True
                break
        if not hit:
            errors.append("Phase 2 does not say the run writes any plan line left without a result before the result message")
    m3 = re.search(r"(?ms)^## Phase 3\b.*?(?=^## (?!Phase 3))", skill)
    if not m3:
        errors.append("SKILL.md has no Phase 3 section")
    else:
        p3 = m3.group(0).lower().replace("’", "'")
        for b in PHASE3_BANNED:
            if b in p3:
                errors.append(f"Phase 3 offers to finish this run's updates: '{b}'")
    for s in sentences(skill):
        low = s.lower()
        if "defer" in low and "write pass" in low and not re.search(r"\bnever\b|\bnot\b|\bno ", low):
            errors.append(f"SKILL.md allows deferring the write plan to the write pass: {s[:160]}")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
