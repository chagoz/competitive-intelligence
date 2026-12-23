"""C1 (S01): Phase 1 may read language-guidelines.md Part 4 and
templates/operator-message-blocks.md, which govern Phase 1 messages (the pick
sheet and the stop message); the Phase 1 reading ban no longer covers them.

Reads <pr_root>/skills/weekly-digest/SKILL.md, the Phase 1 reading section:
from "## Phase 1" to the first "### Step" heading.
- the section names `operator-message-blocks` and language-guidelines
  "Part 4" (case-insensitive);
- a sentence in the section that bans reading the writing files in this
  phase ("do not read", "never read" or "don't read", with "writing") must
  carry its exemption in that sentence or the next one: "except", "apart
  from", "other than", "exempt", "but", "besides", "Part 4" or
  "operator-message-blocks".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

EXEMPT = ["except", "apart from", "other than", "exempt", " but ", "besides",
          "part 4", "operator-message-blocks"]


def main():
    if len(sys.argv) != 2:
        print("usage: test_C1.py <pr_root>")
        return 1
    path = os.path.join(sys.argv[1], "skills", "weekly-digest", "SKILL.md")
    try:
        text = open(path, encoding="utf-8").read()
    except OSError as e:
        print(f"FAIL: cannot read {path}: {e}")
        return 1
    errors = []
    m = re.search(r"(?ms)^## Phase 1\b.*?(?=^### Step)", text)
    if not m:
        print("FAIL\n- no Phase 1 reading section ('## Phase 1' up to the first '### Step')")
        return 1
    sec = " ".join(m.group(0).split())
    low = sec.lower()
    if "operator-message-blocks" not in low:
        errors.append("Phase 1 reading section does not name templates/operator-message-blocks.md")
    if not re.search(r"language-guidelines(\.md)?[^.]{0,80}?part 4|part 4[^.]{0,80}?language-guidelines", low):
        errors.append("Phase 1 reading section does not name language-guidelines.md Part 4")
    sents = re.split(r"(?<=[.!?])\s+", low)
    for i, s in enumerate(sents):
        if re.search(r"\b(do not|never|don't) read\b", s) and "writing" in s:
            window = s + " " + (sents[i + 1] if i + 1 < len(sents) else "")
            if not any(w in " " + window + " " for w in EXEMPT):
                errors.append(f"Phase 1 still bans the writing files with no exemption for Part 4 and the message blocks: '{s[:120]}'")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
