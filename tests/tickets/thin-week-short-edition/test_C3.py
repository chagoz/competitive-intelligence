"""C3: a short edition holds exactly the kept items under a section titled
by their count, and the gate closes on that set.

- <pr_root>/templates/digest-template-structure.md holds the headings
  "## 🎯 Two things to remember" and "## 🎯 One thing to remember" and
  keeps "## 🎯 Three things to remember"; it no longer says "Not two" or
  that Section 2 "is exactly three items and is called" Three things.
- In Step 10 of <pr_root>/skills/weekly-digest/SKILL.md, a prose paragraph
  that says the gate closes also names the thin-week sheet ("thin") and its
  set ("[n]", "answer A" or "short edition").
- <pr_root>/skills/weekly-digest/digest_check.py payload passes the weekly
  example as is (three items), and planted copies in a temp folder whose
  lead section is "## 🎯 Two things to remember" with its first two items
  and "## 🎯 One thing to remember" with its first item.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def test(root):
    errors = []
    tpl = h.read(root, h.STRUCTURE)
    heads = [l.strip() for l in tpl.splitlines()]
    for need in ["## 🎯 Two things to remember", "## 🎯 One thing to remember", "## 🎯 Three things to remember"]:
        if not any(need in l for l in heads):
            errors.append(f"{h.STRUCTURE} does not show the heading '{need}'")
    flat = h.norm(tpl)
    if "Not two" in flat:
        errors.append(f"{h.STRUCTURE} still says the section is 'Not two'")
    if re.search(r"is exactly three items and is called", flat):
        errors.append(f"{h.STRUCTURE} still says Section 2 is exactly three items")
    step10 = h.between(h.read(root, h.SKILL), r"^### Step 10\b", [r"^#{1,3} "])
    if not step10:
        errors.append(f"{h.SKILL}: no '### Step 10' section")
    else:
        _, prose = h.blocks(step10)
        gate = [p for p in prose if "gate closes" in p.lower()]
        if not gate:
            errors.append("Step 10 has no paragraph saying when the gate closes")
        elif not any(re.search(r"thin", p, re.I) and re.search(r"\[n\]|answer A|short edition", p) for p in gate):
            errors.append("Step 10's gate rule does not close on the thin-week set (the [n] shown, answer A)")
    with h.tempdir() as tmp:
        plants = [("three.md", h.read(root, h.WEEKLY_MD)),
                  ("two.md", h.digest_with(root, "Two", 2)),
                  ("one.md", h.digest_with(root, "One", 1))]
        for name, text in plants:
            code, out = h.run_check(root, "payload", name, text, tmp)
            if code != 0:
                errors.append(f"payload check should pass {name} (title word matches its items), got exit {code}:\n{out}")
    return errors


if __name__ == "__main__":
    h.main(test)
