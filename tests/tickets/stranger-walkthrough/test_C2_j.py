"""C2 (j), round 5 B10: the docs never promise that setup shows grades.

The README says setup "shows you what it understood and grades each
input", the FAQ's "What if my data is thin?" says "It grades each input
and names what is missing", and the glossary defines Good, Thin and
Missing as "How setup grades each input before your first digest". Setup
keeps those verdicts internal and never shows a grade, so a stranger waits
for a grade report that never comes.

Setup may still name what is missing and what the first digest needs.
Good, Thin and Missing may stay defined, when the definition says they are
not shown to the operator.

Asserts, for README.md, docs/faq.md, docs/setup-guide.md,
docs/using-the-system.md and docs/glossary.md (HTML comments removed):
 1. no sentence (a table cell counts as one) has a grade word (grade,
    grades, graded, grading) together with setup, an input, a gap or an
    answer, unless the grade word is negated ("does not grade", "never
    shows a grade", "no grade") or the sentence says the grading stays
    internal or is not shown ("setup grades each input internally and
    never shows it");
 2. no paragraph or table row names the three levels Good, Thin and
    Missing (capitalised) unless it also says they stay internal or are
    not shown to the reader ("internal", "never shows", "not shown",
    "you never see", "hidden").
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

FILES = ("README.md", "docs/faq.md", "docs/setup-guide.md",
         "docs/using-the-system.md", "docs/glossary.md")
GRADE = re.compile(r"\bgrad(e|es|ed|ing)\b")
SCOPE = re.compile(r"\bsetup\b|\binputs?\b|\bgaps?\b|\banswers?\b")
LEVELS = (re.compile(r"\bGood\b"), re.compile(r"\bThin\b"), re.compile(r"\bMissing\b"))
HIDDEN = re.compile(r"\binternal|\bhidden\b|\b(never|not|n['’]t)\s+(\w+\s+){0,2}?"
                    r"(show|see|display|report)\w*\b")


def grade_claim(sentence):
    low = sentence.lower()
    if not SCOPE.search(low) or HIDDEN.search(low):
        return False
    for m in GRADE.finditer(low):
        if h.negated(low, m.start()):
            continue
        if re.search(r"\bno\s+$", low[:m.start()]):
            continue
        return True
    return False


def levels_shown(par):
    if not all(p.search(par) for p in LEVELS):
        return False
    return not HIDDEN.search(par.lower())


problems = []
for rel in FILES:
    text = h.read(rel)
    if text is None:
        continue
    for s in h.sentences(text):
        if grade_claim(s):
            problems.append(f"{rel} says setup grades the inputs, which setup never shows: \"{s[:120]}\"")
    for p in h.paragraphs(h.plain(text)):
        if levels_shown(p):
            problems.append(f"{rel} presents Good, Thin and Missing as grades the reader sees, "
                            f"without saying they stay internal: \"{p[:120]}\"")
h.finish(problems, "the docs never promise that setup shows grades")
