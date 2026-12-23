"""C2: the Stories page gets the current design the same way.

Asserts:
 1. `scripts/refresh-page.py <old page> <out.html>` on a copy of
    fixtures/old-pages/stories-page-kit2.html (kit meta 2, the kit 2 styles
    and script plus an old rule and line, the older header) exits 0, prints
    a line starting REFRESHED and writes out.html, where:
    - the head's ci-page-kit meta is templates/page-kit/VERSION;
    - the styles hold templates/page-kit/kit.css and the script
      templates/page-kit/kit.js, and neither old mark is left;
    - data-address is the old page's (the invented Stories page address);
    - every view is kept, home included (the Stories table): same keys,
      same order, each reading word for word as before;
    - the header is the current Stories header of
      docs/examples/groundline-stories-page.html (link addresses aside), and
      the brand and Latest edition links keep the real digest address, the
      Competitors link its placeholder.
 2. refresh-page.py on the page it wrote: exit 0, a line starting CURRENT,
    nothing written.
 3. rules/operating-rules.md section 11 and skills/weekly-digest/SKILL.md
    each hold a paragraph that names refresh-page.py, the Stories page
    ("Stories"), and says the operator gets no message; section 11 no
    longer says the Stories page is "not rebuilt yet".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

WANTS = [
    ("the Stories page", r"(?i)\bstories\b"),
    ("the operator", r"(?i)\boperator\b"),
    ("no message to the operator", h.NO_MESSAGE),
]


def page_part(root):
    errors = []
    with h.Scratch() as s:
        errs, out = h.refresh_old(root, "stories", h.STORIES_KIT2, s.dir, "the kit 2 Stories page")
        errors += errs
        if out:
            errors += h.current_errors(root, "the Stories page it refreshed", out, s.dir)
    return errors


def rules_part(root):
    errors = []
    for where, text in h.rules_texts(root):
        errors += h.rule_errors(where, text, WANTS)
        if where.startswith(h.RULES) and re.search(r"(?i)stories page[^.]*not rebuilt yet", text):
            errors.append(f"{where} still says the Stories page is not rebuilt yet")
    return errors


def run(root):
    errors = []
    for part in (page_part, rules_part):
        try:
            errors += part(root)
        except h.Fail as e:
            errors.append(str(e))
    return errors


if __name__ == "__main__":
    h.main(run)
