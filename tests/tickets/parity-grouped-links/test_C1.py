"""C1: on a Claude page, the page check fails a grouped Other competitors row
where a name has no profile link of its own or links to another
competitor's profile.

Run from <pr_root> as `python3 -I -B skills/weekly-digest/digest_check.py
parity docs/examples/groundline-weekly-digest.md --rendered <page copy>
--view <weekly view key>` (exit 0 and a PASS line is a pass). The page
copies are written to a temp folder outside <pr_root>; only the grouped
row's name cell (Fernwood Advisory, Shopform in the example) is changed.
Asserts:
 1. Parity passes on an unmodified copy of the page (so a failure below is
    caused by the plant).
 2. Parity fails on each planted copy:
    a. one link: a single a.cn wrapping both names ("Fernwood Advisory,
       Shopform"), its anchor the slug of that text
       (#fernwood-advisory-shopform), so the link reads as its own;
    b. wrong profile: the second name's href points to the first name's
       profile id (main's anchor-matches-text rule already fails this; kept
       so the build does not lose it);
    c. no link: the second name drawn as plain text, no <a>.
Exit 0 pass, 1 fail.
"""
import html as htmlmod
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def cases(cell, ls):
    first, second = ls[0], ls[1]
    out = []
    # a. one <a> around all the names, its anchor the slug of the joined text
    text = ", ".join(l["name"] for l in ls)
    tag = h.set_anchor(first["open"], h.slug(text))
    out.append(("names wrapped in one link",
                cell[:first["span"][0]] + tag + htmlmod.escape(text, quote=False) + "</a>" + cell[ls[-1]["span"][1]:]))
    # b. the second name links to the first name's profile
    tag = h.set_anchor(second["open"], h.anchor(first["href"]))
    out.append(("second name linking to the first name's profile",
                cell[:second["span"][0]] + tag + cell[second["span"][0] + len(second["open"]):]))
    # c. the second name with no link
    out.append(("second name drawn with no link",
                cell[:second["span"][0]] + htmlmod.escape(second["name"], quote=False) + cell[second["span"][1]:]))
    return out


def run(root):
    raw = h.read(root, h.WEEKLY_PAGE)
    key, _ = h.weekly_view(raw)
    at, cell, ls = h.grouped_cell(raw)
    if not h.anchor(ls[0]["href"]) or h.anchor(ls[0]["href"]) == h.anchor(ls[1]["href"]):
        raise h.Fail(f"{h.WEEKLY_PAGE}: the grouped row's first two links do not point to two profiles: "
                     f"{ls[0]['href']}, {ls[1]['href']}")
    errors = []
    with h.Scratch() as s:
        ok, out = h.parity(root, s.write("base.html", raw), key)
        if not ok:
            return [f"parity fails on the unmodified {h.WEEKLY_PAGE} --view {key}; it must pass:\n" + h.short(out)]
        for i, (what, new) in enumerate(cases(cell, ls), 1):
            page = h.with_cell(raw, at, cell, new)
            if page == raw:
                errors.append(f"case {i} ({what}): the planted change did not change the page")
                continue
            ok, out = h.parity(root, s.write(f"case-{i}.html", page), key)
            if ok:
                errors.append(f"case {i}: parity passes on the weekly page with the grouped row's {what} "
                              f"(--view {key}); it must fail")
    return errors


if __name__ == "__main__":
    h.main(run)
