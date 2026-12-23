"""C3: item titles in a digest carry no number and no closing full stop.

- templates/digest-template-structure.md states the form: one paragraph (or
  table row) that names item titles ("title") and says, with a negation, that
  they carry no number (number, numbered, numbering) and no closing full stop
  (full stop, period, closing stop). "Unnumbered" counts as the first.
- docs/examples/groundline-weekly-digest.md: in Three things to remember,
  This week in AI, Regulation watch and Opportunities, every item title
  (a ### heading, a line opening with bold: its first bold span, or a
  numbered list line) has no number at its start (after any emoji such as
  the flame) and does not end with a full stop. Three things to remember
  must show at least one title. Quote lines (callouts) and grey lines are
  not titles.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

SECTIONS = ["three things to remember", "this week in ai", "regulation watch", "opportunities"]
NUM_NEG = re.compile(r"(\b(no|not|never|without)\b[^\n]{0,60}\bnumber|unnumbered)", re.I)
STOP_NEG = re.compile(r"\b(no|not|never|without)\b[^\n]{0,80}\b(full stop|full-stop|period|closing stop|final stop)", re.I)


def run(root):
    errors = []
    tpl = h.read(root, h.TEMPLATE)
    ok = False
    for p in h.paragraphs(tpl):
        for unit in [p] + p.splitlines():
            if re.search(r"\btitles?\b", unit, re.I) and NUM_NEG.search(unit) and STOP_NEG.search(unit):
                ok = True
    if not ok:
        errors.append(f"{h.TEMPLATE} does not state that item titles carry no number and no closing full stop")
    ex = h.example(root)
    for name in SECTIONS:
        lines = h.section(ex, name, required=(name == "three things to remember"))
        if lines is None:
            continue
        titles = h.item_titles(lines)
        if name == "three things to remember" and not titles:
            errors.append(f"{h.EXAMPLE}: Three things to remember shows no item title")
        for raw, title in titles:
            t = " ".join(h.EMOJI.sub("", title).split())
            if re.match(r"^(#?\d+[.):]?)(\s|$)", t):
                errors.append(f"{h.EXAMPLE} ({name}): item title carries a number: {raw.strip()[:80]}")
            if t.rstrip().endswith("."):
                errors.append(f"{h.EXAMPLE} ({name}): item title ends with a full stop: {raw.strip()[:80]}")
    return errors


if __name__ == "__main__":
    h.main(run)
