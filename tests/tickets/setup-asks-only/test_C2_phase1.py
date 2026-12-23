"""C2: in Phase 1, the closing recap is the one confirmation.

Reads skills/ci-system-setup/SKILL.md of <repo_root>.
- From "### Step 1.5" to "### Phase 1 output", outside step 4 of Step 1.7
  (the closing recap, from the line starting "**4." to the line starting
  "**5."), no option is a confirmation: no option label starts with "Yes",
  "Confirm", "Looks right", "Looks good" or "That's right" (written
  "A. Yes, ...", "**A.** Confirm ..." and the like).
- The same text holds no "to confirm or change" (the topics are no longer
  confirmed in their own message).
- Step 4, the closing recap, still offers a "Confirm" option.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

CONFIRM_OPTION = re.compile(r"\b[A-H]\.(?:\*\*)?\s*(Yes\b|Confirm\w*|Looks (?:right|good)|That'?s right)", re.I)


def test(root):
    errors = []
    skill = c.read(root, c.SETUP)
    p1 = c.need_section(skill, r"^### Step 1\.5", r"^### Phase 1 output", "Step 1.5 to Phase 1 output")
    recap = c.section(p1, r"^\*\*4\.", r"^\*\*5\.")
    if recap is None:
        raise c.Fail(f"{c.SETUP}: cannot find step 4 of Step 1.7 (a line starting '**4.')")
    rest = p1.replace(recap, "\n")
    for line in rest.splitlines():
        for m in CONFIRM_OPTION.finditer(line):
            errors.append(f"an option outside the closing recap asks to confirm ({m.group(0)!r}): {line.strip()[:120]!r}")
    if "to confirm or change" in c.flat(rest).lower():
        errors.append("a message outside the closing recap is still shown 'to confirm or change'")
    if not re.search(r"\b[A-H]\.(?:\*\*)?\s*Confirm\b", recap):
        errors.append("the closing recap (step 4) no longer offers a Confirm option")
    return errors


if __name__ == "__main__":
    c.main(test)
