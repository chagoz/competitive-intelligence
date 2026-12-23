"""C2: the three renamed parts of the Working record carry their new names
everywhere they are named, and the language guidelines record them.

Marks and case ignored throughout. The new names: "Not kept this month"
(was "Candidates not selected"), "Dates to read with care" (was "Date traps
found"), "What this month did not read" (was "Coverage gaps").
- <pr_root>/templates/monthly-review-template.md: Section 7 (from
  "## Section 7" to the next "## ") names all three new names; the template
  nowhere holds an old name.
- <pr_root>/skills/monthly-reality-check/SKILL.md: names all three new
  names; holds neither "candidates not selected" nor "date traps found"
  anywhere, and no paragraph that names the working record holds "coverage
  gaps" (today Step 3 lists "coverage gaps, date traps found").
- <pr_root>/rules/language-guidelines.md: names all three new names.
- <pr_root>/docs/examples/groundline-monthly-review.md: its Working record
  names "Not kept this month" and "What this month did not read" (the
  example holds an unselected candidate and a source it could not read),
  and the example holds no old name.
- <pr_root>/docs/examples/groundline-monthly-page.html (the Claude page
  drawn from that example): its Working record (from id="working-record"
  to the next </details>, tags taken out) names "Not kept this month" and
  "What this month did not read", and the page holds no old name.
- <pr_root>/templates/read-layer-adapters.md and docs/design-system.md: they
  do not describe the Working record's inner parts today; the test only
  asserts that neither holds an old name, so they cannot disagree.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

LG = "rules/language-guidelines.md"
EXAMPLE = "docs/examples/groundline-monthly-review.md"
PAGE = "docs/examples/groundline-monthly-page.html"
OTHERS = ["templates/read-layer-adapters.md", "docs/design-system.md"]


def has(text, name):
    return name.lower() in h.norm(text)


def run(root):
    errors = []
    tpl = h.read(root, h.TEMPLATE)
    s7 = h.section_7(root)
    for new in h.NEW:
        if not has(s7, new):
            errors.append(f"{h.TEMPLATE}: Section 7 does not name '{new}'")
    for old in h.OLD:
        if has(tpl, old):
            errors.append(f"{h.TEMPLATE}: still names '{old}'")

    skill = h.read(root, h.SKILL)
    for new in h.NEW:
        if not has(skill, new):
            errors.append(f"{h.SKILL}: does not name '{new}'")
    for old in h.OLD[:2]:
        if has(skill, old):
            errors.append(f"{h.SKILL}: still names '{old}'")
    for p in h.paragraphs(skill):
        if "working record" in p and "coverage gaps" in p:
            errors.append(f"{h.SKILL}: a paragraph on the working record still names 'coverage gaps': {p[:120]!r}")

    lg = h.read(root, LG)
    for new in h.NEW:
        if not has(lg, new):
            errors.append(f"{LG}: does not record the part name '{new}'")

    ex = h.read(root, EXAMPLE)
    wr = h.working_record(ex)
    if not wr:
        errors.append(f"{EXAMPLE}: no Working record found")
    for new in [h.NEW[0], h.NEW[2]]:
        if wr and not has(wr, new):
            errors.append(f"{EXAMPLE}: the Working record does not name '{new}'")
    for old in h.OLD:
        if has(ex, old):
            errors.append(f"{EXAMPLE}: still names '{old}'")

    html = h.read(root, PAGE)
    m = re.search(r'(?s)id="working-record".*?</details>', html)
    if not m:
        errors.append(f"{PAGE}: no Working record (id=\"working-record\" ... </details>) found")
    else:
        block = re.sub(r"<[^>]+>", " ", m.group(0))
        for new in [h.NEW[0], h.NEW[2]]:
            if not has(block, new):
                errors.append(f"{PAGE}: the Working record does not name '{new}'")
    page = re.sub(r"<[^>]+>", " ", html)
    for old in h.OLD:
        if has(page, old):
            errors.append(f"{PAGE}: still names '{old}'")

    for rel in OTHERS:
        t = h.read(root, rel)
        for old in h.OLD:
            if has(t, old):
                errors.append(f"{rel}: names the old part name '{old}'")
    return errors


if __name__ == "__main__":
    h.main(run)
