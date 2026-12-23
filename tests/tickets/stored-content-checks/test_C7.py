"""C7: the docs say what is now true. Checked loosely.
1. docs/data-contract.md or rules/operating-rules.md has a line naming
   check-data and at least three of the new checks' words: Signal history,
   Threat, Origin, Certainty, Dated, Prepared by, signature, Medium.
2. docs/data-contract.md or rules/operating-rules.md has a line naming the
   TO FIX lines (the line kind new-content faults are printed on).
3. skills/weekly-digest/SKILL.md and skills/monthly-reality-check/SKILL.md
   each have a line naming TO FIX and the improvement matrix together: the
   skill puts each TO FIX line once in the improvements matrix at the end of
   the run (rule M15), never as a stop.
4. The Never stored table of rules/language-guidelines.md holds one idea per
   sentence in its "Write instead" cells: each cell ends with a full stop,
   holds no semicolon, joins no second clause after a comma (", write",
   ", remove" and the like), and every sentence starts with a capital. The
   Medium row says "Write Moderate".
(The published-page check mode was dropped from this ticket, so no skill is
required to run check-pages with it.)
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

WORDS = ["signal history", "threat", "origin", "certainty", "dated", "prepared by", "signature", "medium"]
SKILLS = ["skills/weekly-digest/SKILL.md", "skills/monthly-reality-check/SKILL.md"]
GLUED = h.GLUED


def never_stored_rows(text):
    """The rows of the table under the '### Never stored' heading, as lists of cells."""
    lines = text.splitlines()
    try:
        start = next(i for i, l in enumerate(lines) if re.match(r"#{2,4}\s+Never stored\b", l.strip()))
    except StopIteration:
        return None
    rows = []
    for l in lines[start + 1:]:
        if l.startswith("#"):
            break
        if l.strip().startswith("|"):
            cells = [c.strip() for c in l.strip().strip("|").split("|")]
            if cells and not set(cells[0]) <= set("-: ") and cells[0].lower() != "never write":
                rows.append(cells)
        elif rows and l.strip():
            break
    return rows


def run(root, scratch):
    errors = []
    lines = (h.read(root, h.CONTRACT) + "\n" + h.read(root, "rules/operating-rules.md")).splitlines()
    if not any("check-data" in l and sum(w in l.lower() for w in WORDS) >= 3 for l in lines):
        errors.append("neither docs/data-contract.md nor rules/operating-rules.md has a line naming check-data and "
                      "the new data checks (three of: " + ", ".join(WORDS) + ")")
    if not any(h.LABEL in l for l in lines):
        errors.append("neither docs/data-contract.md nor rules/operating-rules.md names the TO FIX lines check-data "
                      "prints for faults in new content")

    for rel in SKILLS:
        text = h.read(root, rel)
        if not any(h.LABEL in l and "matrix" in l.lower() and "improvement" in l.lower() for l in text.splitlines()):
            errors.append(f"{rel} has no line naming the TO FIX lines and the improvement matrix together "
                          "(each TO FIX line goes once in the improvements matrix at the end of the run, M15)")

    rows = never_stored_rows(h.read(root, "rules/language-guidelines.md"))
    if not rows:
        errors.append("rules/language-guidelines.md has no Never stored table")
        return errors
    for cells in rows:
        if len(cells) < 3:
            errors.append(f"Never stored row {cells} has no Write instead cell")
            continue
        word, cell = cells[0], cells[2]
        bad = []
        if not cell.endswith("."):
            bad.append("does not end with a full stop")
        if ";" in cell:
            bad.append("joins sentences with a semicolon")
        if GLUED.search(cell):
            bad.append("glues a second idea on after a comma")
        for s in re.split(r"(?<=\.)\s+", cell):
            if s and not (s[0].isupper() or s[0] in "`*\"'["):
                bad.append(f"a sentence does not start with a capital ({s[:30]})")
        if bad:
            errors.append(f"Never stored, Write instead for {word}: \"{cell}\" " + ", ".join(bad)
                          + ". One idea per sentence, as \"Medium is never a level. Write Moderate.\"")
    medium = [c for c in rows if "medium" in c[0].lower()]
    if not medium or len(medium[0]) < 3 or not re.search(r"\bWrite Moderate\b", medium[0][2]):
        errors.append("the Never stored row for Medium does not say \"Write Moderate\" in its Write instead cell")
    return errors


if __name__ == "__main__":
    h.main(run)
