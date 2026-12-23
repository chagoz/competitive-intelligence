"""C2: the page check reads the grouped Unconfirmed row back and fails when
a name is dropped from it, added to it or swapped in it on the page.

Run from <pr_root> as `python3 -I -B skills/weekly-digest/digest_check.py
parity docs/examples/groundline-weekly-digest.md --rendered <page copy>
--view <weekly view key>` (exit 0 and a PASS line is a pass). The page
copies are written to a temp folder outside <pr_root>.
The grouped row is the drawn Other competitors row whose first name opens
the first stored grouped Unconfirmed row (see harness.py). A planted name is
drawn as its siblings are: a link with class cn to its own profile anchor.
Asserts:
 1. Parity passes on an unmodified copy of the page.
 2. Parity fails on each planted copy, only the grouped row's name cell
    changed:
    a. dropped: its last name taken out (link and the comma before it);
    b. added: ", Quillmere" added after the last name;
    c. swapped: its first name replaced by "Quillmere".
Exit 0 pass, 1 fail.
"""
import html as htmlmod
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

EXTRA = "Quillmere"


def link_like(tpl, name):
    """A copy of the link html tpl for another name and its own anchor."""
    out = re.sub(r'(href="[^"#]*#)[^"]*"', lambda m: m.group(1) + h.slug(name) + '"', tpl, count=1)
    return re.sub(r"(?is)(<a\b[^>]*>).*?(</a>)", lambda m: m.group(1) + htmlmod.escape(name) + m.group(2), out, count=1)


def cases(raw, d):
    cell = d["cells"][0]
    links = d["names"]
    cs = d["html"].find(cell)
    base = d["start"] + cs
    first, last = links[0], links[-1]
    prev_end = links[-2]["span"][1]
    out = []
    dropped = cell[:prev_end] + cell[last["span"][1]:]
    out.append(("its last name dropped", dropped))
    added = cell[:last["span"][1]] + ", " + link_like(cell[last["span"][0]:last["span"][1]], EXTRA) + cell[last["span"][1]:]
    out.append(("a name added", added))
    swapped = cell[:first["span"][0]] + link_like(cell[first["span"][0]:first["span"][1]], EXTRA) + cell[first["span"][1]:]
    out.append(("its first name swapped for another", swapped))
    return [(w, raw[:base] + c + raw[base + len(cell):]) for w, c in out]


def run(root):
    errors = []
    md, raw, stored, g, drawn, d = h.grouped_pair(root)
    if len(d["names"]) < 2:
        return [f"{h.WEEKLY_PAGE}: the drawn row for {g['names']} names {len(d['names'])} linked competitor(s); "
                "it must draw each name as a link"]
    key, _ = h.weekly_view(raw)
    src = h.path(root, h.WEEKLY_MD)
    with h.Scratch() as s:
        ok, out = h.parity(root, src, s.write("base.html", raw), key)
        if not ok:
            return [f"parity fails on the unmodified {h.WEEKLY_PAGE} --view {key}; it must pass:\n" + h.short(out, 500)]
        for i, (what, page) in enumerate(cases(raw, d), 1):
            if page == raw:
                errors.append(f"case {i} ({what}): the planted change did not change the page")
                continue
            ok, out = h.parity(root, src, s.write(f"case-{i}.html", page), key)
            if ok:
                errors.append(f"case {i}: parity passes on the weekly page with the grouped row's {what} "
                              f"(--view {key}); it must fail")
    return errors


if __name__ == "__main__":
    h.main(run)
