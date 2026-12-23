"""C6 (written rules): the five system rules are written in
docs/design-system.md, its block map names the drawn component of the five
blocks, R5 is stated as a method rule, and the page check runs in CI.

docs/design-system.md, read line by line (a table row is one line):
 R1: a line naming a table and its title, the eyebrow, and a bold label as
     what it never (or not) is ("label" or "lab");
 R2: a line naming the story icon ("story icon" or "i-story") and where it
     marks stories: a column, a label or a section title;
 R3: a line naming a competitor name, semibold (or .cn), standing alone,
     and a cell or row;
 R4: a line naming Talk or Implement, the threat, and the order ("first"
     or "order"); and a line naming the "<Level> threat <n>" form (the words
     "threat" and a digit 1 to 5, or "<n>") and that a page never mixes or
     never shows a bare level ("mix" or "bare");
 R5: a line naming Talk or Implement, agreeing signals ("agree") and mixed
     ones ("mixed").
Block map (section 5 reuse map, rows of three cells, first cell Flash,
Monthly or Profile): the What users say row names I1 and T5; Stories that
built names L3; Who owns whom names L2 and not I1; Bets reading names I1
and C1; Theme Watch names I1, L6 and C6 and not L5.
R5 as method: rules/analysis-rules.md or templates/monthly-review-template.md
has a line naming Talk, Implement, agree and mixed.
CI: scripts/run-checks.py names check-pages.py.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def has_line(lines, *tests):
    return any(all(t(l) for t in tests) for l in lines)


def w(*alts):
    return lambda l: any(re.search(a, l, re.I) for a in alts)


TI = w(r"talk or implement", r"talk/implement", r"talk and implement")


def run(root):
    errors = []
    text = h.read(root, h.DESIGN)
    lines = text.splitlines()
    rules = {
        "R1 (a table's title is an eyebrow, never a bold label)":
            [w(r"\btables?\b"), w(r"\btitle"), w(r"eyebrow"), w(r"\blab(el)?\b"), w(r"\bnever\b", r"\bnot\b", r"\bno\b")],
        "R2 (the story icon marks every block listing stories)":
            [w(r"story icon", r"i-story"), w(r"column", r"\blabel", r"section title")],
        "R3 (a competitor name standing alone is semibold .cn)":
            [w(r"competitor name"), w(r"semibold", r"\.cn\b", r"`cn`"), w(r"alone", r"standing"), w(r"\bcells?\b", r"\brows?\b")],
        "R4 (meta line order: Talk or Implement, then threat)":
            [TI, w(r"threat"), w(r"\bfirst\b", r"\border\b")],
        "R4 (levels always '<Level> threat <n>', never mixed or bare)":
            [w(r"threat\s*(\[?<?n>?\]?|[1-5])"), w(r"\bmix", r"\bbare\b")],
        "R5 (several signals take their Talk or Implement when all agree, none when mixed)":
            [TI, w(r"\bagree"), w(r"\bmixed\b")],
    }
    for name, tests in rules.items():
        if not has_line(lines, *tests):
            errors.append(f"{h.DESIGN} does not write rule {name} on any line")

    rows = []
    for l in lines:
        cells = [c.strip() for c in l.strip().strip("|").split("|")] if l.strip().startswith("|") else []
        if len(cells) == 3 and cells[0] in ("Flash", "Monthly", "Profile"):
            rows.append(cells)
    wants = [
        ("Flash", r"what users", ["I1", "T5"], []),
        ("Monthly", r"stories that built", ["L3"], []),
        ("Monthly", r"who owns whom", ["L2"], ["I1"]),
        ("Profile", r"bets reading", ["I1", "C1"], []),
        ("Monthly", r"theme watch", ["I1", "L6", "C6"], ["L5"]),
    ]
    for page, block, need, never in wants:
        r = [c for c in rows if c[0] == page and re.search(block, c[1], re.I)]
        if not r:
            errors.append(f"{h.DESIGN} block map has no row {page} | {block}")
            continue
        built = r[0][2]
        for cid in need:
            if not re.search(r"\b" + cid + r"\b", built):
                errors.append(f"{h.DESIGN} block map row {page} | {r[0][1]} does not name {cid}: '{built}'")
        for cid in never:
            if re.search(r"\b" + cid + r"\b", built):
                errors.append(f"{h.DESIGN} block map row {page} | {r[0][1]} still names {cid}: '{built}'")

    method = ""
    for rel in ("rules/analysis-rules.md", "templates/monthly-review-template.md"):
        if os.path.isfile(h.path(root, rel)):
            method += "\n" + h.read(root, rel)
    if not has_line(method.splitlines(), w(r"\btalk\b"), w(r"\bimplement\b"), w(r"\bagree"), w(r"\bmixed\b")):
        errors.append("neither rules/analysis-rules.md nor templates/monthly-review-template.md states R5: "
                      "a line naming Talk, Implement, signals that agree and mixed ones")

    rc = h.read(root, "scripts/run-checks.py")
    if "check-pages" not in rc:
        errors.append("scripts/run-checks.py does not run scripts/check-pages.py")
    return errors


if __name__ == "__main__":
    h.main(run)
