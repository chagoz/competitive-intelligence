"""C3: the grey line under the lead heading still says why (confirmed at the
editorial gate, with its date), at every count.

Reads Section 2 of <pr_root>/templates/monthly-review-template.md (from
"## Section 2" to the next "## ", marks and case ignored):
- it names the three headings, One thing to remember, Two things to
  remember and 🎯 The three things (the emoji is required, so the Section 2
  title "the three things" alone does not count);
- one paragraph names the grey line ("grey" or "subtitle"), says what it
  states ("confirmed", "gate" and "date"), and says it stands under the
  heading at every count: "every count", "any count", "whatever the count",
  "each count", "one, two or three" (or "and"), "whichever", "every
  heading", "each heading", "all three", "however many", "always" or "at
  every".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

EVERY = re.compile(r"every count|any count|whatever the count|each count|one,? two,? (or|and) three"
                   r"|whichever|every heading|each heading|all three|however many|\balways\b|\bat every\b")


def run(root):
    errors = []
    raw = h.section_2(root)
    s2 = h.norm(raw)
    for head, pat in [("One thing to remember", r"one thing to remember"),
                      ("Two things to remember", r"two things to remember"),
                      ("🎯 The three things", r"🎯 the three things")]:
        if not re.search(pat, s2):
            errors.append(f"{h.TEMPLATE}: Section 2 does not name the heading '{head}'")
    grey = [p for p in h.paragraphs(raw)
            if re.search(r"\bgrey\b|\bsubtitle\b", p) and "confirmed" in p and "gate" in p and "date" in p]
    if not grey:
        errors.append(f"{h.TEMPLATE}: Section 2 no longer has the grey line saying the set was confirmed at the gate and on what date")
    elif not any(EVERY.search(p) for p in grey):
        errors.append(f"{h.TEMPLATE}: Section 2 does not say the grey confirmed-at-the-gate line stands under the heading at every count (one, two or three)")
    return errors


if __name__ == "__main__":
    h.main(run)
