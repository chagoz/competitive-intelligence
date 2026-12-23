"""C8: each Next week watch list row stores the competitor or topic as a bold
title, with what to watch on its own line under it.

- templates/digest-template-structure.md says so: one paragraph (or line)
  names the watch list and holds "bold" and one of "own line", "line under",
  "line below", "next line", "under it", "below it", "beneath".
- docs/examples/groundline-weekly-digest.md, section Next week watch list
  (up to its first divider or the What's for us line): every content line is
  either a title line, wholly one bold span (a list marker before it, a colon
  inside or after it and a closing backslash or two spaces for the line
  break are allowed), or a watch line, the next content line after a title
  line, not bold at its start. Each title line is followed by exactly one
  watch line. Grey lines are skipped. At least one row.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

TITLE = re.compile(r"^(?:[-+*]\s+)?\*\*[^*]+?\*\*:?\s*\\?\s*$")
UNDER = re.compile(r"own line|line (under|below|beneath)|next line|(under|below|beneath) (it|the title|the name)", re.I)


def run(root):
    errors = []
    tpl = h.read(root, h.TEMPLATE)
    ok = False
    for p in h.paragraphs(tpl):
        for unit in [p] + p.splitlines():
            if re.search(r"watch list", unit, re.I) and re.search(r"\bbold\b", unit, re.I) and UNDER.search(unit):
                ok = True
    if not ok:
        errors.append(f"{h.TEMPLATE} does not say a watch list row is a bold title with what to watch on its own line under it")
    ex = h.example(root)
    lines = [l for l in h.content_lines(h.section(ex, "next week watch list")) if not h.is_grey(l)]
    rows, expect_watch = 0, None
    for l in lines:
        s = l.strip()
        if TITLE.match(s):
            if expect_watch is not None:
                errors.append(f"{h.EXAMPLE}: watch list title has no watch line under it: {expect_watch.strip()[:80]}")
            expect_watch = l
            continue
        if expect_watch is not None and not s.startswith("**"):
            rows += 1
            expect_watch = None
            continue
        errors.append(f"{h.EXAMPLE}: watch list line is neither a bold title alone on its line nor the watch line "
                      f"right under one: {s[:80]}")
        expect_watch = None
    if expect_watch is not None:
        errors.append(f"{h.EXAMPLE}: watch list title has no watch line under it: {expect_watch.strip()[:80]}")
    if not rows:
        errors.append(f"{h.EXAMPLE}: the Next week watch list has no row (a bold title, then what to watch under it)")
    return errors


if __name__ == "__main__":
    h.main(run)
