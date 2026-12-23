"""C5: the rule book, the message check and the message blocks template say
the same: no option carries a suggested mark.

Reads, in <repo_root>:
- rules/language-guidelines.md, rule M10 (from the line starting "**M10."
  to the line starting "**M11.") and rule M13 (from "**M13." to "**M14."):
  every clause (a sentence split at , ; : and brackets) holding "suggest"
  is negated (no, not, never, none, without...); M10 says no option is
  marked: a sentence, read with the next, holding "option", "mark" and a
  negation;
- templates/operator-message-blocks.md: no line holds a mark such as
  "(suggested)" or "(recommended)"; every clause holding "suggest" is
  negated; one clause holds "option" and a negated mark, as above;
- scripts/check-messages.py: no line holds "suggested" together with
  "at most" or "One option is marked" (the old M10 count and checklist
  line);
- docs/checks.md, the rows naming check-messages: every clause holding
  "suggest" is negated.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402


# "no option is marked", "options are never marked", "options carry no mark",
# "never marks an option", "without a mark".
NO_MARK = re.compile(r"\bno options?\b[^,;.]*\bmark|\boptions?\b[^,;.]*\b(never|not)\s+(\w+\s+)?mark"
                     r"|\bno marks?\b|\bnever marks?\b|\bwithout (a |any )?marks?\b", re.I)


def loose(text):
    out = []
    for s in c.sentences(text):
        for k in c.clauses(s):
            if re.search(r"suggest", k, re.I) and not c.negated(k):
                out.append(s)
                break
    return out


def says_no_mark(text):
    return any(re.search(r"\boptions?\b", k, re.I) and NO_MARK.search(k)
               for s in c.sentences(text) for k in c.clauses(s))


def test(root):
    errors = []
    guide = c.read(root, c.GUIDE)
    m10 = c.section(guide, r"^\*\*M10\.", r"^\*\*M11\.")
    m13 = c.section(guide, r"^\*\*M13\.", r"^\*\*M14\.")
    if m10 is None or m13 is None:
        raise c.Fail(f"{c.GUIDE}: cannot find rule M10 or M13 (lines starting '**M10.' and '**M13.')")
    for name, text in (("M10", m10), ("M13", m13)):
        for s in loose(text):
            errors.append(f"{c.GUIDE} {name} still asks for a suggested option: {s[:140]!r}")
    if not says_no_mark(m10):
        errors.append(f"{c.GUIDE} M10 does not say that no option is marked "
                      "(one clause holding 'option' and 'no mark', 'never marked' or the like)")

    blocks = c.read(root, c.BLOCKS)
    for n, line in enumerate(blocks.splitlines(), 1):
        if c.MARK.search(line):
            errors.append(f"{c.BLOCKS}:{n}: still marks an option: {line.strip()[:100]!r}")
    for s in loose(blocks):
        errors.append(f"{c.BLOCKS} still asks for a suggested option: {s[:140]!r}")
    if not says_no_mark(blocks):
        errors.append(f"{c.BLOCKS} does not say that no option is marked "
                      "(one clause holding 'option' and 'no mark', 'never marked' or the like)")

    for n, line in enumerate(c.read(root, c.CHECK).splitlines(), 1):
        if re.search(r"suggested", line, re.I) and re.search(r"at most|One option is marked", line, re.I):
            errors.append(f"{c.CHECK}:{n}: still allows or asks for a suggested option: {line.strip()[:100]!r}")

    rows = [l for l in c.read(root, "docs/checks.md").splitlines() if "check-messages" in l]
    for s in loose("\n\n".join(rows)):
        errors.append(f"docs/checks.md still says the message check allows a suggested option: {s[:140]!r}")
    return errors


if __name__ == "__main__":
    c.main(test)
