"""C3: docs read back: the FAQ row on a missing data folder says the same as
the skills.

Asserts, in docs/faq.md (HTML comments removed), under "Something broke":
 1. one table row whose first cell (the problem) names the data folder and
    an absence (missing, can't find, does not exist, not built, not there),
    or a skill or run stopping on it, and whose second cell (the fix) says
    to write `run competitive digest` (in backticks, not negated);
 2. no row whose problem is the data folder missing sends the person to
    type setup again (`/ci-system-setup`, `continue setup`, setup again).
A row on a folder that exists ("exists but everything is empty") is not
read as a missing folder. Other rows on the data folder, such as a
conversation outside the project, may stay.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

CANT = re.compile(r"can['’]?t find|cannot find|could ?n['’]?t find|can['’]?t read", re.I)
EXISTS = re.compile(r"data folder\W{0,3}\s*(exists|is there)", re.I)
AGAIN = re.compile(r"/ci-system-setup|\bcontinue setup\b|\bsetup again\b|\bre-?run setup\b", re.I)


def run():
    faq = h.read(h.FAQ)
    lines = faq.splitlines()
    start = next((i for i, l in enumerate(lines) if re.match(r"^#+\s+Something broke", l.strip(), re.I)), None)
    if start is None:
        return [f"{h.FAQ} has no 'Something broke' section"]
    rows = []
    for l in lines[start + 1:]:
        if re.match(r"^#+\s", l.strip()):
            break
        if l.strip().startswith("|") and not re.match(r"^\|\s*:?-", l.strip()):
            cells = [c.strip() for c in l.strip().strip("|").split("|")]
            if len(cells) >= 2:
                rows.append(cells)
    problems = []
    candidates = []
    for cells in rows:
        prob, fix = cells[0], " ".join(cells[1:])
        if "data folder" in prob.lower() and (h.ABSENT.search(prob) or CANT.search(prob)) \
                and not EXISTS.search(prob):
            candidates.append((prob, fix))
            low = fix.lower()
            for m in AGAIN.finditer(low):
                if not h.negated(low, m.start()):
                    problems.append(f"{h.FAQ}: the row '{prob}' sends the person to setup again: {fix[:160]}")
                    break
    if not any(h.points(fix) for _, fix in candidates):
        msg = (f"{h.FAQ}, Something broke: no row on a missing data folder says to write "
               "`run competitive digest`")
        if candidates:
            msg += ". Rows read: " + " || ".join(f"{p} | {f[:120]}" for p, f in candidates)
        problems.append(msg)
    return problems


if __name__ == "__main__":
    h.finish(run)
