"""C1: every item in the monthly Working record is a bold title on its own
line, then one or two plain lines, and the check holds the shape.

Reads <pr_root>/templates/monthly-review-template.md, Section 7 (from
"## Section 7" to the next "## ", marks and case ignored): one paragraph
states the item shape: it says "bold" and "title", and gives the line count
("one or two", "1 or 2", "one to two", "at most two", "up to two", "no more
than two" or "two lines").

Runs <pr_root>/skills/monthly-reality-check/monthly_check.py <page> (no
flags) on pages copied to a temp folder:
- wr-three-clean.md and wr-one-clean.md (three and one learnings, the
  Working record in the new shape: each renamed part's name on its own
  line, then its items, each a bold title then one or two plain lines;
  kept parts listing items the same way): pass;
- wr-placeholder.md (a copy of month-fewer-learnings' one-clean.md, whose
  Working record is one grey placeholder line): passes, so the rule does not
  break that ticket's clean pages;
- wr-today.md (today's shape, as a real run wrote it: old names, items
  joined under one bold label by line breaks, For/Against, method words):
  fails;
- wr-dense-new-names.md (new names and plain words, but each part name with
  its items joined under it by line breaks, today's paragraph shape): fails;
- wr-items-joined.md (part names on their own lines, but two items, each
  with its bold title, joined in one paragraph by line breaks): fails;
- wr-kept-part-dense.md (the clean page, but Follow-ups closed still lists
  three follow-ups joined under its bold label): fails;
- wr-three-clean.md with one renamed part given back its old name, once for
  each of the three old names (Candidates not selected, Date traps found,
  Coverage gaps): each fails;
- wr-three-clean.md with "**Not kept this month**" swapped for the heading
  "#### Candidates not selected": fails;
- wr-three-clean.md with Follow-ups closed written as its bold name ending
  in a line break, then two plain item lines with no bold titles: fails
  (every part name stands alone in its paragraph);
- wr-three-clean.md with the Not kept this month items written as
  "- **Title**: line" bullets: fails.
Runs the same check on <pr_root>/docs/examples/groundline-monthly-review.md
(it holds Candidates not selected and Coverage gaps today, so it must be
rewritten): passes, its Working record holds none of the old names as a
part name, and every paragraph of it that starts with a part name (kept or
renamed) is that name in bold alone: "**Name**", nothing else.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

EXAMPLE = "docs/examples/groundline-monthly-review.md"
# Every part name the Working record may hold, kept and renamed.
PARTS = ["Lost deals in the period", "Direct competitors to recheck", "Theme Watch activity matrix",
         "Follow-ups closed", "Registry and record corrections"] + h.NEW
FOLLOWUPS = """**Follow-ups closed**

**Brandsure's date for its ECGT module**\\
The help centre still names no date. Nothing on file speaks against a launch in early 2027.
"""
FOLLOWUPS_PLAIN = """**Follow-ups closed**\\
Brandsure's date for its ECGT module: no date yet.\\
Claimwise's German coverage: the list now names Germany.
"""
NOT_KEPT = """**Not kept this month**

**Inkhaus store of ready-made claims**\\
Only the October announcement is on file. Nothing shows the store opened on 9 November.

**Brandsure's 2025 accounts, a net loss of EUR 2.1 million**\\
The filing has no date, so it can't be placed in November.
"""
NOT_KEPT_BULLETS = """**Not kept this month**

- **Inkhaus store of ready-made claims**: only the October announcement is on file, and nothing shows the store opened on 9 November.
- **Brandsure's 2025 accounts, a net loss of EUR 2.1 million**: the filing has no date, so it can't be placed in November.
"""
LINES = re.compile(r"one or two|1 or 2|one to two|at most two|up to two|no more than two|two lines")


def label_lines(text):
    """Lines that stand as a label: marks, heading signs, a trailing colon and
    a trailing line break taken out, normalised."""
    out = []
    for l in text.splitlines():
        s = l.strip().rstrip("\\").strip()
        s = re.sub(r"^#+\s*", "", s)
        out.append(h.norm(s).rstrip(":").strip())
    return out


def parts_alone(wr):
    """Errors for each paragraph of the example's Working record that starts
    with a part name but is not that bold name alone (**Name**, nothing
    else in the paragraph)."""
    errors = []
    for block in re.split(r"\n\s*\n", wr):
        lines = [l.strip() for l in block.strip().splitlines() if l.strip()]
        if not lines:
            continue
        first = label_lines(lines[0])[0]
        for part in PARTS:
            if first == part.lower() and (len(lines) != 1 or not re.fullmatch(r"\*\*" + re.escape(part) + r"\*\*", lines[0], re.I)):
                errors.append(f"{EXAMPLE}: in the Working record the part name '{part}' is not a bold line alone in its paragraph: {block.strip()[:120]!r}")
    return errors


def run(root):
    errors = []
    s7 = h.section_7(root)
    if not any("bold" in p and "title" in p and LINES.search(p) for p in h.paragraphs(s7)):
        errors.append(f"{h.TEMPLATE}: Section 7 does not state the item shape (a bold title, then one or two plain lines)")

    errors += h.expect(root, "wr-three-clean.md", True, "three learnings, Working record in the new item shape")
    errors += h.expect(root, "wr-one-clean.md", True, "one learning, Working record in the new item shape")
    errors += h.expect(root, "wr-placeholder.md", True, "month-fewer-learnings' clean page, a placeholder Working record")
    errors += h.expect(root, "wr-today.md", False, "today's dense Working record with the old names")
    errors += h.expect(root, "wr-dense-new-names.md", False, "new names, but items joined under each part name by line breaks")
    errors += h.expect(root, "wr-items-joined.md", False, "two titled items joined in one paragraph")
    errors += h.expect(root, "wr-kept-part-dense.md", False, "Follow-ups closed lists three items joined under its label")
    for new, old in zip(h.NEW, h.OLD):
        text = h.variant("wr-three-clean.md", f"**{new}**\n", f"**{old}**\n")
        errors += h.expect(root, f"wr-three-clean.md with '{old}'", False, "an old part name", text)
    text = h.variant("wr-three-clean.md", "**Not kept this month**\n", "#### Candidates not selected\n")
    errors += h.expect(root, "wr-three-clean.md with '#### Candidates not selected'", False, "an old part name as a heading", text)
    text = h.variant("wr-three-clean.md", FOLLOWUPS, FOLLOWUPS_PLAIN)
    errors += h.expect(root, "wr-three-clean.md with Follow-ups closed holding two untitled lines", False,
                       "a part name with plain item lines joined under it, no bold titles", text)
    text = h.variant("wr-three-clean.md", NOT_KEPT, NOT_KEPT_BULLETS)
    errors += h.expect(root, "wr-three-clean.md with Not kept this month as '- **Title**: line' bullets", False,
                       "items written as bullets, not a bold title on its own line", text)

    ex = h.read(root, EXAMPLE)
    wr = h.working_record(ex)
    if not wr:
        errors.append(f"{EXAMPLE}: no Working record found")
    else:
        labels = label_lines(wr)
        for old in h.OLD:
            if old.lower() in labels:
                errors.append(f"{EXAMPLE}: the Working record still has the old part name '{old}'")
        errors += parts_alone(wr)
    errors += h.expect(root, EXAMPLE, True, "the Groundline example, rewritten in the new shape", ex)
    return errors


if __name__ == "__main__":
    h.main(run)
