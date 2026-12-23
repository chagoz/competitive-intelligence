"""C3: the monthly Who owns whom block is drawn as compact rows (L2).

Page: docs/examples/groundline-monthly-page.html, its edition view, the
block titled "Who owns whom". Stored source:
docs/examples/groundline-monthly-review.md, the part titled Who owns whom.
Asserts:
 1. The block holds a table of classes tb and cmp with at least one row
    (the example holds at least one change).
 2. Each row has three cells: the company name as .cn; a status word, the
    cell's whole text being New owner, Bought or Renamed; a grey note (the
    cell or an element in it of class g) holding a date.
 3. Each row's company name is in the stored Who owns whom part.
 4. templates/monthly-review-template.md, in a paragraph naming Who owns
    whom, names the three status words New owner, Bought and Renamed, and
    the one grey line when nothing changed ("grey line").
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

BLOCK = "Who owns whom"
STATUS = ("New owner", "Bought", "Renamed")


def page_part(root):
    errors = []
    raw = h.read(root, h.MONTHLY_PAGE)
    v = h.edition_view(h.parse(raw), h.MONTHLY_PAGE, "monthly")
    _, nodes = h.block(v, BLOCK, h.MONTHLY_PAGE)
    tables = [n for n in nodes if n.tag == "table" and n.has("tb") and n.has("cmp")]
    if not tables:
        return [f"{h.MONTHLY_PAGE}: the {BLOCK} block holds no compact table (table.tb.cmp)"]
    rows = [r for r in tables[0].iter() if r.tag == "tr" and any(c.tag == "td" for c in r.elements())]
    if not rows:
        errors.append(f"{h.MONTHLY_PAGE}: the {BLOCK} table has no row; the example must hold a change")
    md = h.read(root, h.MONTHLY_MD)
    sec = h.md_section(md, BLOCK)
    if sec is None:
        errors.append(f"{h.MONTHLY_MD} has no part titled {BLOCK}")
    for r in rows:
        cells = [c for c in r.elements() if c.tag == "td"]
        if len(cells) != 3:
            errors.append(f"{h.MONTHLY_PAGE}: {BLOCK} row '{r.text()[:50]}' has {len(cells)} cells, not 3")
            continue
        cn = next((x for x in cells[0].iter() if x.has("cn")), None)
        if cn is None or not cn.text():
            errors.append(f"{h.MONTHLY_PAGE}: {BLOCK} row '{r.text()[:50]}': the company name is not .cn")
        if cells[1].text() not in STATUS:
            errors.append(f"{h.MONTHLY_PAGE}: {BLOCK} row '{r.text()[:50]}': status '{cells[1].text()}' is not one of {', '.join(STATUS)}")
        grey = any(x.has("g") for x in cells[2].iter())
        if not grey:
            errors.append(f"{h.MONTHLY_PAGE}: {BLOCK} row '{r.text()[:50]}': the note is not grey (class g)")
        if not h.DATE_RE.search(cells[2].text()):
            errors.append(f"{h.MONTHLY_PAGE}: {BLOCK} row '{r.text()[:50]}': the note holds no date")
        if sec is not None and cn is not None and h.words(cn.text()) not in h.words("\n".join(sec)):
            errors.append(f"{h.MONTHLY_MD}: {BLOCK} does not store '{cn.text()}'")
    return errors


def template_part(root):
    tpl = h.read(root, "templates/monthly-review-template.md")
    paras = [p for p in re.split(r"\n\s*\n", tpl) if BLOCK.lower() in p.lower()]
    ok = any(all(s in p for s in STATUS) and re.search(r"gr[ae]y line", p, re.I) for p in paras)
    if not ok:
        return ["templates/monthly-review-template.md: no Who owns whom paragraph names the status words "
                "New owner, Bought and Renamed and the grey line when nothing changed"]
    return []


def run(root):
    errors = []
    try:
        errors += page_part(root)
    except h.Fail as e:
        errors.append(str(e))
    errors += template_part(root)
    return errors


if __name__ == "__main__":
    h.main(run)
