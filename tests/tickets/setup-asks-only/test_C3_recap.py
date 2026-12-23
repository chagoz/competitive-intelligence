"""C3: the closing recap shows no table of grades and no gap list mixed with
the confirm.

Reads skills/ci-system-setup/SKILL.md of <repo_root>, step 4 of Step 1.7
(from the line starting "**4." to the line starting "**5."):
- it holds none of the grade markers 🟢 🟡 ⭕, no table row (a line starting
  "|"), and none of "legend", "columns", "What's still needed", "Fill the
  gaps first";
- every clause holding "table" or "gap" is negated, or names the file or
  step 5 / the first digest (where gaps go): no grade table and no gap list
  in the recap;
- it still offers a Confirm option (the one confirmation).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402


def test(root):
    errors = []
    step = c.snapshot_step(root, 4)
    for mark in ("\U0001f7e2", "\U0001f7e1", "\u2b55"):
        if mark in step:
            errors.append(f"the closing recap still shows the grade marker {mark}")
    if any(l.lstrip().startswith("|") for l in step.splitlines()):
        errors.append("the closing recap still holds a table")
    low = c.flat(step).lower().replace("\u2019", "'")
    for phrase in ("legend", "columns", "what's still needed", "fill the gaps first"):
        if phrase in low:
            errors.append(f"the closing recap still holds {phrase!r}")
    for s in c.sentences(step):
        for k in c.clauses(s):
            kl = k.lower()
            if re.search(r"\btables?\b|\bgaps?\b", kl) and not c.negated(k) \
                    and not re.search(r"\bfile|step 5|first digest|offer", kl):
                errors.append(f"the closing recap still shows a table or a gap list: {s[:140]!r}")
                break
    if not re.search(r"\b[A-H]\.(?:\*\*)?\s*Confirm\b", step):
        errors.append("the closing recap no longer offers a Confirm option")
    return errors


if __name__ == "__main__":
    c.main(test)
