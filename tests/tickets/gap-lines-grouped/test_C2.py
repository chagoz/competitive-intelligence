"""C2: on the monthly review, themes not read are no longer rows of the
stored Theme Watch table. They are stored as gap lines right under the
table, grouped by reason, and the Claude page draws the same grey lines
with the alert icon inside the Theme Watch block. The monthly template
writes the rule.

Stored: docs/examples/groundline-monthly-review.md (see harness.py for the
table and the lines under it). Page: docs/examples/groundline-monthly-page.html,
its edition view, the block titled Theme Watch.
Asserts:
 1. No row of the stored Theme Watch table holds a gap word (Not scanned,
    Stopped early, Could not be read, Not confirmed, Missing) in a cell
    after the theme.
 2. At least one gap line sits right under the table, and each reads as a
    gap line: grouped "<Word>, <reason>: <A>, <B>." or single
    "<Word>: <theme>, <reason>.".
 3. No two of those lines share their opening word and reason (lines
    sharing them are one grouped line), and no theme they name is also a
    row of the table or named twice.
 4. The Theme Watch block on the page holds exactly as many grey lines
    with the alert icon (p.gl using #i-alert, outside items) as there are
    stored gap lines, each one's text the same words as its stored line, in
    the stored order.
 5. templates/monthly-review-template.md, its Theme Watch part (every ##
    section whose title holds Theme Watch): shows a grouped gap line
    ("<Word>, <reason>: <A>, <B>."), says the gap lines sit under (or below,
    or after) the table, and no longer says an unread theme keeps the gap
    line in its Activity cell ("gap line in Activity").
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def stored_part(root):
    errors = []
    head, rows, gaps = h.stored_theme_watch(root)
    themes = [h.words(r[0]) for r in rows]
    for r in rows:
        if h.row_is_gap(r):
            errors.append(f"{h.MONTHLY_MD}: the Theme Watch table still holds the unread theme "
                          f"'{r[0]}' as a row ({' | '.join(r)[:80]}); it belongs in a gap line under the table")
    if not gaps:
        errors.append(f"{h.MONTHLY_MD}: no gap line sits right under the Theme Watch table")
    seen, named = {}, []
    for line, g in gaps:
        if g is None:
            errors.append(f"{h.MONTHLY_MD}: the line under Theme Watch '{line[:80]}' is neither "
                          "'<Word>, <reason>: <A>, <B>.' nor '<Word>: <theme>, <reason>.'")
            continue
        key = (g["word"], h.words(g["reason"]))
        if key in seen:
            errors.append(f"{h.MONTHLY_MD}: '{seen[key][:60]}' and '{line[:60]}' share their opening word and "
                          "reason; they must be one grouped line")
        seen.setdefault(key, line)
        for n in g["names"]:
            if h.words(n) in themes:
                errors.append(f"{h.MONTHLY_MD}: the unread theme '{n}' is both a gap line and a table row")
            if h.words(n) in named:
                errors.append(f"{h.MONTHLY_MD}: the unread theme '{n}' is named in two gap lines")
            named.append(h.words(n))
    return gaps, errors


def page_part(root, gaps):
    errors = []
    raw = h.read(root, h.MONTHLY_PAGE)
    _, _, alerts = h.drawn_theme_watch(raw)
    want = [h.words(h.clean(l)) for l, _ in gaps]
    got = [h.words(t) for _, t in alerts]
    if got != want:
        errors.append(f"{h.MONTHLY_PAGE}: the Theme Watch block draws the gap lines {[t for _, t in alerts]} "
                      f"(grey, alert icon); the stored lines under the table are {[h.clean(l) for l, _ in gaps]}")
    return errors


def template_part(root):
    errors = []
    tpl = h.read(root, h.MONTHLY_TPL)
    part = "\n".join(m.group(0) for m in re.finditer(r"(?ms)^##[^\n]*Theme Watch.*?(?=^## |\Z)", tpl))
    if not part:
        return [f"{h.MONTHLY_TPL} has no ## section titled with Theme Watch"]
    if not h.GROUPED_EXAMPLE.search(part):
        errors.append(f"{h.MONTHLY_TPL}: its Theme Watch part shows no grouped gap line ('<Word>, <reason>: <A>, <B>.')")
    if not re.search(r"\b(under|below|after) the (table|matrix)\b", part, re.I):
        errors.append(f"{h.MONTHLY_TPL}: its Theme Watch part does not say the unread themes' gap lines sit under the table")
    if re.search(r"gap line in (its |the )?Activity", part, re.I):
        errors.append(f"{h.MONTHLY_TPL}: its Theme Watch part still keeps an unread theme's gap line in the Activity cell")
    return errors


def run(root):
    errors = []
    try:
        gaps, e = stored_part(root)
        errors += e
        errors += page_part(root, gaps)
    except h.Fail as e:
        errors.append(str(e))
    errors += template_part(root)
    return errors


if __name__ == "__main__":
    h.main(run)
