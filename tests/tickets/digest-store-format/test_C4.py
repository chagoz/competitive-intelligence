"""C4: Follow-up tracker rows are stored one row each, each opening with its
status word for readers, Open or Closed, Open rows before Closed.

- docs/examples/groundline-weekly-digest.md, section Follow-up tracker: every
  content line (blank lines, dividers, table separators, table header rows
  and grey lines are skipped) is one row, and its stripped text opens with
  the word Open or Closed (capitalised as written; "Open decision" counts as
  Open). At least one row. No Open row comes after a Closed row. The section
  holds none of: Still open, Escalating, Resolved, awaiting (any case).
- templates/digest-template-structure.md: some line names the tracker or a
  status and holds both Open and Closed. Every line that holds Still open,
  Escalating, Resolved or awaiting also holds a negation (no, not, never,
  without), so none of them is given as a reader status.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

OLD = re.compile(r"still open|escalating|resolved|awaiting", re.I)


def run(root):
    errors = []
    ex = h.example(root)
    lines = h.section(ex, "follow-up tracker")
    rows, seen_closed = 0, False
    for l in h.content_lines(lines):
        s = h.strip(l)
        if re.match(r"^Open\b", s):
            rows += 1
            if seen_closed:
                errors.append(f"{h.EXAMPLE}: an Open row comes after a Closed row: {l.strip()[:80]}")
        elif re.match(r"^Closed\b", s):
            rows += 1
            seen_closed = True
        elif h.is_grey(l):
            continue
        else:
            errors.append(f"{h.EXAMPLE}: Follow-up tracker line does not open with Open or Closed: {l.strip()[:80]}")
    if not rows:
        errors.append(f"{h.EXAMPLE}: the Follow-up tracker has no row opening with Open or Closed")
    for l in lines:
        m = OLD.search(l)
        if m:
            errors.append(f"{h.EXAMPLE}: Follow-up tracker uses the old status word '{m.group(0)}': {l.strip()[:80]}")
    tpl = h.read(root, h.TEMPLATE)
    if not any(re.search(r"tracker|status", l, re.I) and re.search(r"\bOpen\b", l) and re.search(r"\bClosed\b", l)
               for l in tpl.splitlines()):
        errors.append(f"{h.TEMPLATE} does not give Open and Closed as the Follow-up tracker status words")
    for i, l in enumerate(tpl.splitlines(), 1):
        m = OLD.search(l)
        if m and not h.NEG.search(l):
            errors.append(f"{h.TEMPLATE}:{i}: gives '{m.group(0)}' as a status: {l.strip()[:90]}")
    return errors


if __name__ == "__main__":
    h.main(run)
