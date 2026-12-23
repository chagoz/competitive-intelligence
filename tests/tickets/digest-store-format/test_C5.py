"""C5: quiet and unconfirmed competitors are stored at the end of Competitor
pulse under the label "Other competitors", one row each: the name, the word
Quiet or Unconfirmed, and a short note.

- templates/digest-template-structure.md and rules/language-guidelines.md
  each hold "Other competitors" and the words Quiet and Unconfirmed
  (capitalised as written).
- docs/examples/groundline-weekly-digest.md, section Competitor pulse: one
  line whose stripped text is "Other competitors" (a trailing colon is
  allowed; bold, italic or a ### heading are all fine). No ### heading comes
  after it in the section. Every content line after it (blank lines, table
  separators, table header rows skipped; a grey line without a status word
  is skipped) is a row: its stripped text holds the word Quiet or
  Unconfirmed, with a name (a letter) before it and a note (at least three
  letters) after it. At least one row.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

STATUS = re.compile(r"\b(Quiet|Unconfirmed)\b")


def run(root):
    errors = []
    for rel in (h.TEMPLATE, h.GUIDELINES):
        t = h.read(root, rel)
        for word in ("Other competitors", "Quiet", "Unconfirmed"):
            if word not in t:
                errors.append(f"{rel} does not hold '{word}'")
    ex = h.example(root)
    lines = h.section(ex, "competitor pulse")
    at = None
    for i, l in enumerate(lines):
        s = h.strip(re.sub(r"^#{1,6}\s+", "", l.strip())).rstrip(":").strip()
        if s == "Other competitors":
            at = i
    if at is None:
        errors.append(f"{h.EXAMPLE}: Competitor pulse has no 'Other competitors' label")
        return errors
    after = lines[at + 1:]
    for l in after:
        if re.match(r"^#{1,6}\s", l.strip()):
            errors.append(f"{h.EXAMPLE}: a heading follows 'Other competitors', so it is not at the end of "
                          f"Competitor pulse: {l.strip()[:80]}")
    rows = 0
    for l in h.content_lines(after):
        s = h.strip(l)
        m = STATUS.search(s)
        if not m:
            if h.is_grey(l):
                continue
            errors.append(f"{h.EXAMPLE}: line under 'Other competitors' has no Quiet or Unconfirmed: {l.strip()[:80]}")
            continue
        name, note = s[:m.start()], s[m.end():]
        if not re.search(r"[A-Za-z]", name):
            errors.append(f"{h.EXAMPLE}: row under 'Other competitors' has no name before its status: {l.strip()[:80]}")
        elif len(re.findall(r"[A-Za-z]", note)) < 3:
            errors.append(f"{h.EXAMPLE}: row under 'Other competitors' has no note after its status: {l.strip()[:80]}")
        else:
            rows += 1
    if not rows:
        errors.append(f"{h.EXAMPLE}: no row under 'Other competitors' (name, Quiet or Unconfirmed, a note)")
    return errors


if __name__ == "__main__":
    h.main(run)
