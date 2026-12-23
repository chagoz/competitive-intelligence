"""C1: a competitor profile whose reality check source line joins two
tagged sources with a middle dot passes the page check when its page draws
it faithfully (the 15 Dec run's case, invented here).

Run from <pr_root> as `python3 -I -B skills/weekly-digest/digest_check.py
parity fixtures/profile-brandsure.md --rendered <page> --view brandsure`
(exit 0 and a PASS line is a pass). The profile is not changed: its source
line keeps " · " between the two tagged sources.
Asserts:
 1. The fixture profile's source line is two tagged sources (backtick
    chips, markdown links) joined by " · ".
 2. Parity passes on fixtures/profile-page.html, which draws that line
    faithfully: chips as plain words, links as anchors with the link text,
    " · " kept. The view is not in the page kit's sectioned form.
 3. Parity passes on a copy of that page whose chips are drawn as <code>
    elements (the same words, another faithful drawing).
 4. Parity passes on the same profile and page with that line left out of
    both (so a failure above is caused by the line, not the fixture).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def run(root):
    prof = h.read_file(h.PROFILE)
    page = h.read_file(h.PAGE)
    line = h.source_line(prof)
    if re.search(r'<section\b[^>]*class="sec"', page):
        raise h.Fail("fixture page: the view must not be in the page kit's sectioned form")
    errors = []
    with h.Scratch() as s:
        a, b = h.drawn_line(page)
        base_ok, out = h.parity(root, s.write("base.md", prof.replace(line + "\n", "")),
                                s.write("base.html", page[:a] + page[b:]))
        if not base_ok:
            return ["parity fails on the fixture profile and page with the source line left out of both; "
                    "the fixture must pass without it:\n" + h.short(out)]
        ok, out = h.parity(root, h.PROFILE, h.PAGE)
        if not ok:
            errors.append("parity fails on a page that draws the profile faithfully, its source line "
                          f"'{line}' kept with ' · ' (--view {h.VIEW}); it must pass:\n" + h.short(out))
        chips = page[:a] + re.sub(r"\b(Independent|Self-declared) (✅ Confirmed)", r"<code>\1</code> <code>\2</code>", page[a:b]) + page[b:]
        if chips == page:
            errors.append("the <code> chip copy did not change the page")
        else:
            ok, out = h.parity(root, h.PROFILE, s.write("chips.html", chips))
            if not ok:
                errors.append("parity fails on the faithful page with its chips drawn as <code> elements; "
                              "it must pass:\n" + h.short(out))
    return errors


if __name__ == "__main__":
    h.main(run)
