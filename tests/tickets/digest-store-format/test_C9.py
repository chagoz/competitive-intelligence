"""C9: the weekly page title stores no date; a Flash Report title has none
either.

- templates/digest-template-structure.md and skills/weekly-digest/SKILL.md
  each hold `Competitive Intelligence Digest #[N]` at least once, and no
  occurrence is followed by a date: an optional closing backtick, a
  separator (comma, middle dot, colon, bar or dash) or nothing, then [Date],
  a digit or a month name.
- docs/examples/groundline-weekly-digest.md: its title line is exactly
  "# Competitive Intelligence Digest #<number>", nothing after the number.
- skills/weekly-digest/SKILL.md holds a Flash Report title written as
  `Flash Report: [placeholder]` (any placeholder words in brackets), and no
  occurrence of it is followed by a date in the same way.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
DATE_AFTER = re.compile(r"^`?\s*[,·:|–-]?\s*(?:\[\s*date\b|\d|(?:" + MONTHS + r")\b)", re.I)


def run(root):
    errors = []
    for rel in (h.TEMPLATE, h.SKILL):
        t = h.read(root, rel)
        hits = [m for m in re.finditer(r"Competitive Intelligence Digest #\[N\]", t)]
        if not hits:
            errors.append(f"{rel} does not hold the title form 'Competitive Intelligence Digest #[N]'")
        for m in hits:
            if DATE_AFTER.match(t[m.end():m.end() + 30]):
                line = t[t.rfind("\n", 0, m.start()) + 1:t.find("\n", m.end())]
                errors.append(f"{rel}: the weekly page title carries a date: {line.strip()[:90]}")
    skill = h.read(root, h.SKILL)
    flash = list(re.finditer(r"Flash Report: \[[^\]\n]+\]", skill))
    if not flash:
        errors.append(f"{h.SKILL} does not hold a Flash Report title written as 'Flash Report: [the question]'")
    for m in flash:
        if DATE_AFTER.match(skill[m.end():m.end() + 30]):
            line = skill[skill.rfind("\n", 0, m.start()) + 1:skill.find("\n", m.end())]
            errors.append(f"{h.SKILL}: the Flash Report title carries a date: {line.strip()[:90]}")
    ex = h.example(root)
    title = h.title_line(ex)
    if not re.fullmatch(r"#\s+Competitive Intelligence Digest #\d+\s*", title):
        errors.append(f"{h.EXAMPLE}: the title line is not 'Competitive Intelligence Digest #N' alone: {title.strip()}")
    return errors


if __name__ == "__main__":
    h.main(run)
