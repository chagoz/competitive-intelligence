"""C7: the page check (digest_check.py parity) passes on the example pages
drawn in the new forms, and fails a page that drops or changes these
blocks.

Pairs, each run from <pr_root> as `python3 -I -B
skills/weekly-digest/digest_check.py parity <stored> --rendered <page>
--view <key>` (exit 0 and a PASS line is a pass):
- flash: docs/examples/groundline-flash-report.md with
  docs/examples/groundline-flash-page.html, its edition view;
- monthly: docs/examples/groundline-monthly-review.md with
  docs/examples/groundline-monthly-page.html, its edition view;
- profile: for each profile view of docs/examples/groundline-profiles-page.html
  holding a Bets reading block, docs/examples/groundline-profiles/<key>.md.
Each unmodified pair passes (on a temp copy of the page). Then each planted
change, written to a temp copy outside <pr_root>, must make parity fail:
 flash, block What users actually say:
  1. the first quote (blockquote.q) removed;
  2. the first quote's text changed (its last word replaced by "rarely");
  3. the first quote's where-said line (p.qn) removed;
 monthly, block Stories that built:
  4. the first body row removed;
  5. a Competitors column added (a th "Competitors" after the first, and in
     each row a td naming "Brandsure");
  6. a date added under the first story name (a span.d2 "Since 3 Nov 2026"
     after the .cn);
 monthly, block Who owns whom:
  7. the first row removed;
  8. the first row's status word swapped (New owner to Renamed, anything
     else to New owner);
 monthly, block Theme Watch:
  9. the first item removed;
 10. the first item's score changed ("threat n" to n+1, or 4 when n is 5);
 11. the quiet themes' grey line removed;
 profile, block Bets reading (first view holding one):
 12. the item removed;
 13. "A second team was hired for it." added to the What it means for us
     callout.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def first(nodes, test, what, page):
    for n in nodes:
        if test(n):
            return n
    raise h.Fail(f"cannot plant a change on {page}: {what} not found")


def body_rows(t):
    return [r for r in t.iter() if r.tag == "tr" and any(c.tag == "td" for c in r.elements())]


def replace_span(raw, n, new):
    return raw[:n.start] + new + raw[n.end:]


def last_word_changed(raw, q):
    seg = raw[q.start:q.end]
    inner_from = seg.find(">") + 1
    inner = seg[inner_from:]
    m = None
    for m in re.finditer(r"(?<![<&#/\w])[A-Za-z]{3,}(?![^<]*>)", inner):
        pass
    if m is None:
        return raw
    inner = inner[:m.start()] + "rarely" + inner[m.end():]
    return raw[:q.start] + seg[:inner_from] + inner + raw[q.end:]


def flash_cases(raw, page):
    v = h.edition_view(h.parse(raw), page, "flash")
    _, nodes = h.block(v, "What users actually say", page)
    q = first(nodes, lambda n: n.tag == "blockquote" and n.has("q"), "a quote", page)
    qn = first(nodes, lambda n: n.has("qn"), "a where-said line", page)
    return [("flash page without its first quote", h.cut(raw, q)),
            ("flash page with the first quote's last word changed", last_word_changed(raw, q)),
            ("flash page without the first quote's where-said line", h.cut(raw, qn))]


def monthly_cases(raw, page):
    out = []
    v = h.edition_view(h.parse(raw), page, "monthly")
    _, nodes = h.block(v, "Stories that built", page)
    t = first(nodes, lambda n: n.tag == "table" and n.has("sty"), "the stories table", page)
    rows = body_rows(t)
    if not rows:
        raise h.Fail(f"cannot plant a change on {page}: the stories table has no row")
    out.append(("monthly page without its first Stories that built row", h.cut(raw, rows[0])))
    # Competitors column: edit from the end so offsets stay valid.
    edits = []
    th = next(x for x in t.iter() if x.tag == "th")
    edits.append((th.end, th.end, "<th>Competitors</th>"))
    for r in rows:
        td = next(c for c in r.elements() if c.tag == "td")
        edits.append((td.end, td.end, "<td>Brandsure</td>"))
    text = raw
    for s, e, new in sorted(edits, reverse=True):
        text = text[:s] + new + text[e:]
    out.append(("monthly page with a Competitors column in Stories that built", text))
    cn = first([x for x in rows[0].iter()], lambda n: n.has("cn"), "the first story name", page)
    out.append(("monthly page with a date under the first story name",
                raw[:cn.end] + '<span class="d2">Since 3 Nov 2026</span>' + raw[cn.end:]))

    _, nodes = h.block(v, "Who owns whom", page)
    t = first(nodes, lambda n: n.tag == "table" and n.has("cmp"), "the Who owns whom table", page)
    rows = body_rows(t)
    if not rows:
        raise h.Fail(f"cannot plant a change on {page}: the Who owns whom table has no row")
    out.append(("monthly page without its first Who owns whom row", h.cut(raw, rows[0])))
    tds = [c for c in rows[0].elements() if c.tag == "td"]
    if len(tds) < 2:
        raise h.Fail(f"cannot plant a change on {page}: the first Who owns whom row has no status cell")
    st = tds[1].text()
    new = "Renamed" if st == "New owner" else "New owner"
    seg = raw[tds[1].start:tds[1].end]
    out.append(("monthly page with the first Who owns whom status changed",
                raw[:tds[1].start] + seg.replace(st, new, 1) + raw[tds[1].end:]))

    _, nodes = h.block(v, "Theme Watch", page)
    items = h.items_in(nodes)
    if not items:
        raise h.Fail(f"cannot plant a change on {page}: Theme Watch holds no item")
    out.append(("monthly page without its first Theme Watch item", h.cut(raw, items[0])))
    seg = raw[items[0].start:items[0].end]
    m = re.search(r"threat\s+([1-5])", seg)
    if not m:
        raise h.Fail(f"cannot plant a change on {page}: the first Theme Watch item shows no 'threat n'")
    n = int(m.group(1))
    seg2 = seg[:m.start(1)] + str(n + 1 if n < 5 else 4) + seg[m.end(1):]
    out.append(("monthly page with the first Theme Watch score changed",
                raw[:items[0].start] + seg2 + raw[items[0].end:]))
    gl = first(nodes, lambda x: x.has("gl") and not any(h.is_item(a) for a in x.ancestors()),
               "the quiet themes' grey line", page)
    out.append(("monthly page without the quiet themes' grey line", h.cut(raw, gl)))
    return out


def profile_cases(raw, page):
    doc = h.parse(raw)
    for v in h.views(doc):
        if "data-default" in v.attrs or not v.attrs.get("data-view"):
            continue
        hit = [nodes for t, nodes in h.blocks(v) if "bets reading" in t.text().lower()]
        if not hit:
            continue
        items = h.items_in(hit[0])
        if not items:
            raise h.Fail(f"cannot plant a change on {page}: Bets reading of {v.attrs['data-view']} holds no item")
        it = items[0]
        fu = first([x for x in it.iter()], lambda x: x.has("fu"), "the What it means for us callout", page)
        close = raw.rfind("</", fu.start, fu.end)
        return v.attrs["data-view"], [
            ("profile view without its Bets reading item", h.cut(raw, it)),
            ("profile view with a sentence added to What it means for us",
             raw[:close] + " A second team was hired for it." + raw[close:]),
        ]
    raise h.Fail(f"{page}: no profile view has a Bets reading block")


def run(root):
    errors = []
    plans = []
    for page, md, kind in ((h.FLASH_PAGE, h.FLASH_MD, "flash"), (h.MONTHLY_PAGE, h.MONTHLY_MD, "monthly")):
        try:
            raw = h.read(root, page)
            h.read(root, md)
            key = h.edition_view(h.parse(raw), page, kind).attrs["data-view"]
            cases = flash_cases(raw, page) if kind == "flash" else monthly_cases(raw, page)
            plans.append((page, h.path(root, md), key, raw, cases))
        except h.Fail as e:
            errors.append(str(e))
    try:
        raw = h.read(root, h.PROFILES_PAGE)
        key, cases = profile_cases(raw, h.PROFILES_PAGE)
        md = f"{h.PROFILES_DIR}/{key}.md"
        h.read(root, md)
        plans.append((h.PROFILES_PAGE, h.path(root, md), key, raw, cases))
    except h.Fail as e:
        errors.append(str(e))
    if not os.path.isfile(h.path(root, h.CHECK)):
        errors.append(f"{h.CHECK} is missing")
        return errors
    i = 0
    with h.Scratch() as s:
        for page, md, key, raw, cases in plans:
            ok, out = h.parity(root, md, s.write(f"base-{key}.html", raw), key)
            if not ok:
                errors.append(f"parity fails on the unmodified {page} --view {key}; it must pass:\n" + h.short(out, 500))
                continue
            for what, text in cases:
                i += 1
                if text == raw:
                    errors.append(f"case {i} ({what}): the planted change did not change the page")
                    continue
                ok, out = h.parity(root, md, s.write(f"case-{i}.html", text), key)
                if ok:
                    errors.append(f"case {i}: parity passes on a {what} (--view {key}); it must fail")
    return errors


if __name__ == "__main__":
    h.main(run)
