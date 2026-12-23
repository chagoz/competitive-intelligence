"""C4: the Groundline monthly example shows a grouped gap line for at least
two unread themes that share a reason, in the stored review and on the page.

Stored: docs/examples/groundline-monthly-review.md, the gap lines right
under its Theme Watch table (see harness.py). Page:
docs/examples/groundline-monthly-page.html, its edition view, the block
titled Theme Watch, its grey lines with the alert icon.
Asserts:
 1. At least one stored line under the table is grouped:
    "<Word>, <reason>: <A>, <B>[, ...]." with two or more theme names, none
    of them a row of the table.
 2. The page's Theme Watch block draws that line once as a grey line with
    the alert icon (p.gl using #i-alert, outside items), in the same
    grouped form: same opening word, same reason, the same names in the
    same order (words compared loosely).
 3. digest_check.py payload passes on the stored review.
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def key(g):
    return (g["word"], h.words(g["reason"]), [h.words(n) for n in g["names"]])


def run(root):
    errors = []
    try:
        _, rows, gaps = h.stored_theme_watch(root)
        themes = {h.words(r[0]) for r in rows}
        grouped = [(l, g) for l, g in gaps if g and g["grouped"] and len(g["names"]) >= 2
                   and not any(h.words(n) in themes for n in g["names"])]
        if not grouped:
            errors.append(f"{h.MONTHLY_MD}: no grouped gap line ('<Word>, <reason>: <A>, <B>.') naming two or more "
                          f"unread themes sits under the Theme Watch table; lines there: {[l for l, _ in gaps]}")
        raw = h.read(root, h.MONTHLY_PAGE)
        _, _, alerts = h.drawn_theme_watch(raw)
        drawn = [h.gap(t) for _, t in alerts]
        for l, g in grouped:
            hits = [d for d in drawn if d and d["grouped"] and key(d) == key(g)]
            if len(hits) != 1:
                errors.append(f"{h.MONTHLY_PAGE}: the Theme Watch block draws the grouped gap line '{h.clean(l)}' "
                              f"{len(hits)} times as a grey line with the alert icon; it must draw it once. "
                              f"Drawn: {[t for _, t in alerts]}")
    except h.Fail as e:
        errors.append(str(e))
    try:
        ok, out = h.payload(root, h.path(root, h.MONTHLY_MD))
        if not ok:
            errors.append(f"digest_check.py payload fails on {h.MONTHLY_MD}:\n" + h.short(out, 400))
    except h.Fail as e:
        errors.append(str(e))
    return errors


if __name__ == "__main__":
    h.main(run)
