"""C2: with one learning, the finding is shown once, in full, inside the One
thing to remember section, and no key learning section repeats it.

Runs <pr_root>/skills/monthly-reality-check/monthly_check.py <page> (no
flags) on fixture pages copied to a temp folder:
- one-clean.md: One thing to remember holds the grey gate line, then the
  learning in full (bold thesis, marks, prose, source block, What's for us),
  then the market lens; no key learning section: passes;
- one-repeated.md: the same page with the learning repeated, word for word,
  in its own key learning section (## [emoji] [the finding]) before the
  market lens: fails;
- one-summary-then-section.md: One thing to remember holds a one-line
  numbered summary, and the full learning sits in its own key learning
  section (the three-learning shape applied to one): fails;
- one-summary-only.md: One thing to remember holds only a one-line numbered
  summary ("1. **...**"), with no full learning and no key learning section:
  fails, the learning is not shown in full;
- one-summary-then-full-in-lead.md: One thing to remember holds the
  one-line numbered summary and then the full learning, in the same
  section: fails, the learning is shown twice;
- three-clean.md (three numbered items, three key learning sections): still
  passes, so the rule only applies to one learning.
Reads <pr_root>/templates/monthly-review-template.md: one paragraph (marks
and case ignored) states the rule: it names the one-learning case ("one
learning", "a single learning", "only one", "with one" or "one thing to
remember"), says the learning is shown in full ("full" or "whole") and says
it is not repeated ("once", "not repeated", "never repeated", "no key
learning", "no separate", "does not repeat", "without a ... section").
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

ONE = re.compile(r"\bone learning\b|\ba single learning\b|\bonly one\b|\bwith one\b|\bone thing to remember\b")
FULL = re.compile(r"\bfull\b|\bwhole\b")
ONCE = re.compile(r"\bonce\b|\bnot repeated\b|\bnever repeated\b|\bno key learnings?\b|\bno separate\b|\bdoes not repeat|\bnever repeats|\bwithout a\b.{0,40}\bsection\b")


def run(root):
    errors = []
    errors += h.expect(root, "one-clean.md", True, "one learning shown once, in full, in One thing to remember")
    errors += h.expect(root, "one-repeated.md", False, "the one learning repeated in a key learning section")
    errors += h.expect(root, "one-summary-then-section.md", False, "a summary in One thing to remember and the learning again in its own section")
    errors += h.expect(root, "one-summary-only.md", False, "only a one-line summary in One thing to remember, the learning never shown in full")
    errors += h.expect(root, "one-summary-then-full-in-lead.md", False, "a one-line summary and then the full learning, both in One thing to remember")
    errors += h.expect(root, "three-clean.md", True, "three learnings, as today")

    tpl = h.read(root, h.TEMPLATE)
    if not any(ONE.search(p) and FULL.search(p) and ONCE.search(p) for p in h.paragraphs(tpl)):
        errors.append(f"{h.TEMPLATE}: no paragraph says that with one learning it is shown once, in full, in One thing to remember, with no key learning section repeating it")
    return errors


if __name__ == "__main__":
    h.main(run)
