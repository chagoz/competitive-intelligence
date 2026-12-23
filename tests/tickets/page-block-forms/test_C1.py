"""C1: the flash What users actually say block has one stored form and is
drawn as I1 items with an optional T5 quote.

Page: docs/examples/groundline-flash-page.html, its edition view (see
harness.py), the block titled "What users actually say". Stored source:
docs/examples/groundline-flash-report.md, the section whose heading holds
"What users actually say".
Asserts:
 1. The block holds at least one item (article or class "it"), each with a
    title (h2 to h5, or class lead) and a source line (.src).
 2. Every quote (blockquote.q) in the block sits inside an item, and at
    least one item holds one. In such an item the quote comes after the
    title, the next element after the quote is the grey where-said line
    (p.qn) holding a date ("13 Aug 2026" and the like), and the source line
    comes after it. An item holds at most one quote; an item without a
    quote holds no p.qn.
 3. The stored section exists. Each page item's title words appear in it,
    and each quote's words and its where-said line's words (its date left
    out) appear in the stored section after that item's title and before
    the next item's title: the quote and where-said are parts of the item.
 4. templates/flash-report-template.md, on a line or paragraph naming What
    users actually say, describes the quote and where it was said ("quote"
    and "where"), and that an item with no verbatim sentence has no quote
    ("no quote", "without a quote", "verbatim").
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

BLOCK = "What users actually say"


def run(root):
    errors = []
    try:
        errors += page_part(root)
    except h.Fail as e:
        errors.append(str(e))
    errors += template_part(root)
    return errors


def page_part(root):
    errors = []
    raw = h.read(root, h.FLASH_PAGE)
    doc = h.parse(raw)
    v = h.edition_view(doc, h.FLASH_PAGE, "flash")
    title, nodes = h.block(v, BLOCK, h.FLASH_PAGE)
    items = h.items_in(nodes)
    if not items:
        errors.append(f"{h.FLASH_PAGE}: the {BLOCK} block holds no item (I1)")
    quotes = [n for n in nodes if n.tag == "blockquote" and n.has("q")]
    if not quotes:
        errors.append(f"{h.FLASH_PAGE}: the {BLOCK} block holds no quote (blockquote.q)")
    for q in quotes:
        if not any(q in list(it.iter()) for it in items):
            errors.append(f"{h.FLASH_PAGE}: the quote '{q.text()[:50]}' is not inside an item")
    pairs = []
    for it in items:
        t = h.item_title(it)
        if not t:
            errors.append(f"{h.FLASH_PAGE}: an item in {BLOCK} has no title")
        src = [n for n in it.iter() if n.has("src")]
        if not src:
            errors.append(f"{h.FLASH_PAGE}: item '{t[:50]}' has no source line (.src)")
        qs = [n for n in it.iter() if n.tag == "blockquote" and n.has("q")]
        qns = [n for n in it.iter() if n.has("qn")]
        if len(qs) > 1:
            errors.append(f"{h.FLASH_PAGE}: item '{t[:50]}' holds {len(qs)} quotes; at most one")
        if not qs:
            if qns:
                errors.append(f"{h.FLASH_PAGE}: item '{t[:50]}' has a where-said line (p.qn) but no quote")
            pairs.append((t, None, None))
            continue
        q = qs[0]
        heads = [n for n in it.iter() if n is not it and (n.tag in ("h2", "h3", "h4", "h5") or n.has("lead"))]
        if heads and q.start < heads[0].end:
            errors.append(f"{h.FLASH_PAGE}: item '{t[:50]}': the quote comes before the title")
        sibs = q.parent.elements()
        i = next(k for k, s in enumerate(sibs) if s is q)
        qn = sibs[i + 1] if i + 1 < len(sibs) else None
        if qn is None or not qn.has("qn"):
            errors.append(f"{h.FLASH_PAGE}: item '{t[:50]}': the quote is not followed by its where-said line (p.qn)")
            pairs.append((t, q, None))
            continue
        if not h.DATE_RE.search(qn.text()):
            errors.append(f"{h.FLASH_PAGE}: item '{t[:50]}': the where-said line '{qn.text()}' holds no date")
        if src and not any(s.start >= qn.end for s in src):
            errors.append(f"{h.FLASH_PAGE}: item '{t[:50]}': the source line does not come after the where-said line")
        pairs.append((t, q, qn))

    md = h.read(root, h.FLASH_MD)
    sec = h.md_section(md, BLOCK)
    if sec is None:
        errors.append(f"{h.FLASH_MD} has no section headed {BLOCK}")
    else:
        stored = h.words("\n".join(sec))
        pos = []
        for t, q, qn in pairs:
            tw = h.words(t)
            p = stored.find(tw) if tw else -1
            if p < 0:
                errors.append(f"{h.FLASH_MD}: the {BLOCK} section does not hold the item title '{t}'")
            pos.append(p)
        for k, (t, q, qn) in enumerate(pairs):
            if q is None or pos[k] < 0:
                continue
            nxt = min([p for p in pos if p > pos[k]] or [len(stored)])
            span = stored[pos[k]:nxt]
            if h.words(q.text()) not in span:
                errors.append(f"{h.FLASH_MD}: the quote of item '{t[:50]}' is not stored in that item")
            if qn is not None:
                said = h.words(h.DATE_RE.sub(" ", qn.text()))
                if said and said not in h.words(h.DATE_RE.sub(" ", span)):
                    errors.append(f"{h.FLASH_MD}: the where-said line '{qn.text()}' of item '{t[:50]}' is not stored in that item")
    return errors


def template_part(root):
    errors = []
    tpl = h.read(root, "templates/flash-report-template.md")
    paras = re.split(r"\n\s*\n", tpl)
    hit = [p for p in paras if re.search(r"what users (actually )?say", p, re.I)
           and re.search(r"\bquote", p, re.I) and re.search(r"\bwhere\b", p, re.I)
           and re.search(r"no quote|without a quote|verbatim", p, re.I)]
    if not hit:
        errors.append("templates/flash-report-template.md has no paragraph on What users actually say that "
                      "describes the quote, where it was said, and no quote without a verbatim sentence")
    return errors


if __name__ == "__main__":
    h.main(run)
