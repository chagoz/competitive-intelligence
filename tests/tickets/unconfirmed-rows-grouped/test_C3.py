"""C3: the example weekly digest shows a grouped Unconfirmed row, stored and
drawn.

Stored: docs/examples/groundline-weekly-digest.md, its Other competitors
rows. Page: docs/examples/groundline-digest-page.html, its weekly view, the
table.tb.cmp after the "Other competitors" eyebrow (see harness.py).
Asserts:
 1. A stored row is a grouped Unconfirmed row naming two or more
    competitors, "*<A>, <B>[, ...] · Unconfirmed · <note>*"; no other
    Unconfirmed row shares its note (same words), no name in it is also in
    another row, and every stored Quiet row names one competitor.
 2. The page draws it as one row: its first cell holds the same names in
    the same order, each a link with class cn to its own profile anchor
    (an href ending "#<slug>", the name lowercased with each run of other
    characters as one hyphen, so Halden & Moor is #halden-moor), and no
    other words but the commas between them; its status cell reads
    Unconfirmed with the alert icon; its note cell reads the stored note
    (words compared loosely). No other drawn row names any of these names.
 3. The page draws as many rows as are stored.
 4. digest_check.py payload passes on the stored digest.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def run(root):
    errors = []
    md, raw, stored, g, drawn, d = h.grouped_pair(root)
    names = [h.words(n) for n in g["names"]]
    for r in stored:
        if r is None:
            errors.append(f"{h.WEEKLY_MD}: an Other competitors row does not read '*<names> · Quiet or Unconfirmed · <note>*'")
            continue
        if r is g:
            continue
        if r["status"] == "Unconfirmed" and h.words(r["note"]) == h.words(g["note"]):
            errors.append(f"{h.WEEKLY_MD}: another Unconfirmed row shares the grouped row's reason: {r['text']}")
        dup = [n for n in r["names"] if h.words(n) in names]
        if dup:
            errors.append(f"{h.WEEKLY_MD}: {', '.join(dup)} is named in the grouped row and in another row")
        if r["status"] == "Quiet" and len(r["names"]) != 1:
            errors.append(f"{h.WEEKLY_MD}: a Quiet row names more than one competitor: {r['text']}")
    got = [h.words(a["name"]) for a in d["names"]]
    if got != names:
        errors.append(f"{h.WEEKLY_PAGE}: the drawn row names {[a['name'] for a in d['names']]}, "
                      f"the stored row {g['names']} (same names, same order)")
    for a, n in zip(d["names"], g["names"]):
        if not a["cn"]:
            errors.append(f"{h.WEEKLY_PAGE}: {a['name']} in the grouped row is not a link with class cn")
        if not a["href"].endswith("#" + h.slug(n)):
            errors.append(f"{h.WEEKLY_PAGE}: {a['name']} in the grouped row links to {a['href'] or '(no href)'}, "
                          f"not its own profile anchor #{h.slug(n)}")
    rest = h.words(" ".join(h.text(x) for x in re.split(r"(?is)<a\b[^>]*>.*?</a>", d["cells"][0])))
    if rest:
        errors.append(f"{h.WEEKLY_PAGE}: the grouped row's name cell holds words other than the names: '{rest}'")
    if h.words(d["status"]) != "unconfirmed" or not d["alert"]:
        errors.append(f"{h.WEEKLY_PAGE}: the grouped row's status cell reads '{d['status']}'; it must read "
                      "Unconfirmed with the alert icon")
    if h.words(d["note"]) != h.words(g["note"]):
        errors.append(f"{h.WEEKLY_PAGE}: the grouped row's note reads '{d['note']}', stored '{g['note']}'")
    for r in drawn:
        if r is d:
            continue
        dup = [a["name"] for a in r["names"] if h.words(a["name"]) in names]
        if dup:
            errors.append(f"{h.WEEKLY_PAGE}: {', '.join(dup)} is drawn in the grouped row and in another row")
    if len(drawn) != len(stored):
        errors.append(f"{h.WEEKLY_PAGE}: draws {len(drawn)} Other competitors rows, {h.WEEKLY_MD} stores {len(stored)}")
    ok, out = h.payload(root, h.path(root, h.WEEKLY_MD))
    if not ok:
        errors.append(f"digest_check.py payload fails on {h.WEEKLY_MD}:\n" + h.short(out, 400))
    return errors


if __name__ == "__main__":
    h.main(run)
