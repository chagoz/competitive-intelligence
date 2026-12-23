"""C5: the monthly Theme Watch block is one item (I1) per active theme, with
an L6 facts row, quiet themes on one grey line (C6), and a stored table that
keeps each row's threat score and Talk or Implement.

Stored source: docs/examples/groundline-monthly-review.md, its first table
whose first column title holds "Theme". A row is a gap row when a cell
opens with a gap word (Not scanned, Stopped early, Could not be read, Not
confirmed, Missing); quiet when its activity cell (the column titled
Activity...) opens with "Nothing"; active otherwise. A row's stored score is
its first "n/5", "threat n" or "<Level> n"; its Talk or Implement is the
word Talk or Implement (or the emoji) in the row; "New signal" when the row
holds those words.
Page: docs/examples/groundline-monthly-page.html, its edition view, the
block titled "Theme Watch".
Asserts:
 1. The stored table exists, with at least one active row and one quiet
    row (the contract's example), and every active row stores a score.
 2. The block holds one item per active row, its title being the row's
    theme (words of one hold the other).
 3. Each item's meta line has, in order: Talk or Implement only when the
    stored row has it (and the same word), then exactly one
    "<Level> threat <n>" with n the stored score and the level its band
    (1-2 Low, 3 Moderate, 4-5 High), then "New signal" exactly when the
    stored row says New signal; nothing else.
 4. Each item has a body paragraph and an L6 facts row: dl.facts with a dt
    reading Activity this cycle and a non-empty dd.
 5. Outside the items, one grey line (p.gl) names every quiet theme, and no
    quiet theme is an item. Each gap row's theme is named on a grey line
    with the alert icon (#i-alert).
 6. templates/monthly-review-template.md says "New signal", never "No
    earlier edition", and its Theme Watch part (every ## section whose title holds Theme Watch)
    names the score ("score")
    and Talk or Implement.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

BLOCK = "Theme Watch"
GAP = re.compile(r"^\W*(Not scanned|Stopped early|Could not be read|Not confirmed|Missing)\b", re.I)
SCORE = re.compile(r"\b([1-5])/5\b|threat\s+([1-5])\b|\b(?:High|Moderate|Low)\s+([1-5])\b", re.I)
BAND = {1: "Low", 2: "Low", 3: "Moderate", 4: "High", 5: "High"}


def stored_rows(root):
    md = h.read(root, h.MONTHLY_MD)
    tables = [t for t in h.md_tables(md.splitlines()) if t[0] and "theme" in t[0][0].lower()]
    if not tables:
        raise h.Fail(f"{h.MONTHLY_MD} holds no Theme Watch table (first column title holding Theme)")
    head, rows = tables[0]
    act = next((i for i, c in enumerate(head) if c.lower().startswith("activity")), None)
    out = []
    for r in rows:
        line = " | ".join(r)
        theme = re.sub(r"[*_`]", "", r[0]).strip()
        if any(GAP.match(re.sub(r"[*_`]", "", c)) for c in r[1:]):
            kind = "gap"
        elif act is not None and act < len(r) and re.match(r"\W*Nothing\b", r[act]):
            kind = "quiet"
        else:
            kind = "active"
        m = SCORE.search(line)
        score = int(next(g for g in m.groups() if g)) if m else None
        ti = ("Talk" if re.search(r"\bTalk\b|\U0001F5E3", line) else None)
        if re.search(r"\bImplement\b|\U0001F527", line):
            ti = None if ti else "Implement"
        new = bool(re.search(r"\bnew signal\b", line, re.I))
        out.append(dict(theme=theme, kind=kind, score=score, ti=ti, new=new, line=line))
    return out


def same_theme(a, b):
    a, b = h.words(re.sub(r"^not ours:?", "", a, flags=re.I)), h.words(re.sub(r"^not ours:?", "", b, flags=re.I))
    return bool(a) and bool(b) and (a in b or b in a)


def page_part(root):
    errors = []
    rows = stored_rows(root)
    active = [r for r in rows if r["kind"] == "active"]
    quiet = [r for r in rows if r["kind"] == "quiet"]
    if not active:
        errors.append(f"{h.MONTHLY_MD}: the Theme Watch table has no active row")
    if not quiet:
        errors.append(f"{h.MONTHLY_MD}: the Theme Watch table has no quiet row ('Nothing this cycle')")
    for r in active:
        if r["score"] is None:
            errors.append(f"{h.MONTHLY_MD}: Theme Watch row '{r['theme']}' stores no threat score")
    raw = h.read(root, h.MONTHLY_PAGE)
    v = h.edition_view(h.parse(raw), h.MONTHLY_PAGE, "monthly")
    _, nodes = h.block(v, BLOCK, h.MONTHLY_PAGE)
    items = h.items_in(nodes)
    if len(items) != len(active):
        errors.append(f"{h.MONTHLY_PAGE}: Theme Watch holds {len(items)} items for {len(active)} active themes")
    for it in items:
        title = h.item_title(it)
        r = next((r for r in rows if same_theme(title, r["theme"])), None)
        where = f"{h.MONTHLY_PAGE}: Theme Watch item '{title[:50]}'"
        if r is None:
            errors.append(f"{where} matches no stored theme")
            continue
        if r["kind"] != "active":
            errors.append(f"{where} is a {r['kind']} theme drawn as an item")
        metas = [n for n in it.iter() if n.has("meta")]
        parts = [t for _, t in h.meta_parts(metas[0])] if metas else []
        want = ([r["ti"]] if r["ti"] else []) + \
               ([f"{BAND[r['score']]} threat {r['score']}"] if r["score"] else ["<score>"]) + \
               (["New signal"] if r["new"] else [])
        if parts != want:
            errors.append(f"{where}: meta line {parts}, expected {want} from the stored row '{r['line']}'")
        body = [p for p in it.iter() if p.tag == "p" and p.parent is it and p.text()
                and not p.has("src") and not p.has("qn") and not p.has("gl")]
        if not body:
            errors.append(f"{where} has no body paragraph (the reading)")
        dls = [d for d in it.iter() if d.tag == "dl" and d.has("facts")]
        ok = False
        for d in dls:
            els = d.elements()
            for k, e in enumerate(els):
                if e.tag == "dt" and re.fullmatch(r"(?i)activity this cycle", e.text()) \
                        and k + 1 < len(els) and els[k + 1].tag == "dd" and els[k + 1].text():
                    ok = True
        if not ok:
            errors.append(f"{where} has no facts row (dl.facts) 'Activity this cycle' with a value")
    gls = [n for n in nodes if n.has("gl") and not any(h.is_item(a) for a in n.ancestors())]
    if quiet:
        if not any(all(h.words(q["theme"]) in h.words(g.text()) for q in quiet) for g in gls):
            errors.append(f"{h.MONTHLY_PAGE}: no single grey line in Theme Watch names every quiet theme "
                          f"({', '.join(q['theme'] for q in quiet)})")
    for r in rows:
        if r["kind"] == "gap" and not any(g.uses("i-alert") and h.words(r["theme"]) in h.words(g.text()) for g in gls):
            errors.append(f"{h.MONTHLY_PAGE}: the theme not read '{r['theme']}' has no gap line with the alert icon")
    return errors


def template_part(root):
    errors = []
    tpl = h.read(root, "templates/monthly-review-template.md")
    if "No earlier edition" in tpl:
        errors.append("templates/monthly-review-template.md still says 'No earlier edition'")
    if "New signal" not in tpl:
        errors.append("templates/monthly-review-template.md does not say 'New signal'")
    part = "\n".join(m.group(0) for m in re.finditer(r"(?ms)^##[^\n]*Theme Watch.*?(?=^## |\Z)", tpl))
    if not (re.search(r"\bscore", part, re.I) and re.search(r"talk or implement", part, re.I)):
        errors.append("templates/monthly-review-template.md: its Theme Watch part (a ## section titled with Theme Watch) does not "
                      "name each row's threat score and Talk or Implement")
    return errors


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
