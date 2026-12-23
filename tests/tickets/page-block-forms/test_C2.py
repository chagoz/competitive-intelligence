"""C2: the monthly Stories that built block is drawn as the stories table
(L3).

Page: docs/examples/groundline-monthly-page.html, its edition view, the
block titled "Stories that built". Stored source:
docs/examples/groundline-monthly-review.md, the part titled Stories that
built (a heading or a bold line standing alone).
Asserts:
 1. The block holds a table of classes tb and sty, with at least one body
    row.
 2. Its first column title reads Story and carries the story icon
    (#i-story). Its column titles include Signals and Status, and none
    reads Competitors.
 3. In each body row, the first cell holds the story name as .cn, then more
    text (the latest step), then "N competitors" (or "1 competitor") whose
    tooltip (.tip with .pop) names exactly N companies (one per .li2 row,
    or one per b when there are no .li2 rows). The first cell, its tooltip
    left out, holds no date ("3 Nov", "Nov 2026", "2026-11-03" and the
    like).
 4. The Signals cell is a whole number, and the stored part holds the story
    name with that number as a word on the same line or in the same
    paragraph (the step count). The Status cell is not empty.
 5. templates/monthly-review-template.md has a paragraph naming Stories
    that built, the "latest step" and "competitors" (the stored form).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

BLOCK = "Stories that built"


def page_part(root):
    errors = []
    raw = h.read(root, h.MONTHLY_PAGE)
    v = h.edition_view(h.parse(raw), h.MONTHLY_PAGE, "monthly")
    _, nodes = h.block(v, BLOCK, h.MONTHLY_PAGE)
    tables = [n for n in nodes if n.tag == "table" and n.has("tb") and n.has("sty")]
    if not tables:
        return [f"{h.MONTHLY_PAGE}: the {BLOCK} block holds no stories table (table.tb.sty)"]
    t = tables[0]
    ths = [x for x in t.iter() if x.tag == "th"]
    heads = [x.text() for x in ths]
    if not ths or not re.fullmatch(r"(?i)story", heads[0]):
        errors.append(f"{h.MONTHLY_PAGE}: {BLOCK} table's first column title is not Story: {heads}")
    elif not ths[0].uses("i-story"):
        errors.append(f"{h.MONTHLY_PAGE}: {BLOCK} table's Story column title carries no story icon (#i-story)")
    for need in ("Signals", "Status"):
        if not any(x.lower() == need.lower() for x in heads):
            errors.append(f"{h.MONTHLY_PAGE}: {BLOCK} table has no {need} column: {heads}")
    if any(re.fullmatch(r"(?i)competitors?", x) for x in heads):
        errors.append(f"{h.MONTHLY_PAGE}: {BLOCK} table has a Competitors column: {heads}")
    rows = [r for r in t.iter() if r.tag == "tr" and any(c.tag == "td" for c in r.elements())]
    if not rows:
        errors.append(f"{h.MONTHLY_PAGE}: {BLOCK} table has no body row")
    md = h.read(root, h.MONTHLY_MD)
    sec = h.md_section(md, BLOCK)
    if sec is None:
        errors.append(f"{h.MONTHLY_MD} has no part titled {BLOCK}")
    col = {x.lower(): i for i, x in enumerate(heads)}
    for r in rows:
        cells = [c for c in r.elements() if c.tag == "td"]
        first = cells[0]
        cn = next((x for x in first.iter() if x.has("cn")), None)
        name = cn.text() if cn else ""
        if not cn:
            errors.append(f"{h.MONTHLY_PAGE}: {BLOCK} row '{first.text()[:40]}' has no story name as .cn")
        plain = first.text(skip=lambda x: x.has("pop"))
        rest = plain.replace(name, "", 1)
        m = re.search(r"\b(\d+) competitors?\b", rest)
        if not m:
            errors.append(f"{h.MONTHLY_PAGE}: {BLOCK} row '{name}' has no 'N competitors' under the name")
        else:
            if not h.words(rest[:m.start()]):
                errors.append(f"{h.MONTHLY_PAGE}: {BLOCK} row '{name}' shows no latest step before 'N competitors'")
            tips = [x for x in first.iter() if x.has("tip") and any(y.has("pop") for y in x.iter())
                    and m.group(0) in x.text(skip=lambda y: y.has("pop"))]
            if not tips:
                errors.append(f"{h.MONTHLY_PAGE}: {BLOCK} row '{name}': '{m.group(0)}' has no tooltip listing the names")
            else:
                pop = next(y for y in tips[0].iter() if y.has("pop"))
                ents = [y for y in pop.iter() if y.has("li2")] or [y for y in pop.iter() if y.tag == "b"]
                if len(ents) != int(m.group(1)):
                    errors.append(f"{h.MONTHLY_PAGE}: {BLOCK} row '{name}': '{m.group(0)}' but its tooltip names {len(ents)}")
        d = h.DATE_RE.search(plain)
        if d:
            errors.append(f"{h.MONTHLY_PAGE}: {BLOCK} row '{name}' shows a date under the name: '{d.group(0)}'")
        if "signals" in col and col["signals"] < len(cells):
            sig = cells[col["signals"]].text()
            if not re.fullmatch(r"\d+", sig):
                errors.append(f"{h.MONTHLY_PAGE}: {BLOCK} row '{name}': Signals cell '{sig}' is not a number")
            elif sec is not None and name:
                paras = re.split(r"\n\s*\n|\\\n", "\n".join(sec)) + sec
                if not any(h.words(name) in h.words(p) and re.search(r"(?<![\w/])" + sig + r"(?![\w/])", p) for p in paras):
                    errors.append(f"{h.MONTHLY_MD}: {BLOCK} does not store '{name}' with its step count {sig}")
        if "status" in col and col["status"] < len(cells) and not cells[col["status"]].text():
            errors.append(f"{h.MONTHLY_PAGE}: {BLOCK} row '{name}' has an empty Status cell")
    return errors


def template_part(root):
    tpl = h.read(root, "templates/monthly-review-template.md")
    paras = [p for p in re.split(r"\n\s*\n", tpl) if re.search(r"stories that built", p, re.I)]
    if not any(re.search(r"latest step", p, re.I) and re.search(r"competitors", p, re.I) for p in paras):
        return ["templates/monthly-review-template.md: no Stories that built paragraph names the latest step "
                "and the number of competitors"]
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
