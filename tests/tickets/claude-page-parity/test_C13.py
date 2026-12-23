"""C13: a competitor profile drawn on a Claude page passes parity with its
tracked employees drawn as an L6 facts row, and a dropped, changed or added
name in that row still fails.

Fixtures beside this test (the test folder's own copy, not <pr_root>'s):
  fixtures/profile-sorrel.md     the stored Sorrel profile of
                                 docs/examples/groundline-profiles/ with one
                                 field added to its frontmatter:
                                 "Tracked Employees": "Ines Holloway, Teo Brandt"
                                 (two invented names)
  fixtures/profile-page.html     a profiles page holding a home view and the
                                 sorrel view of docs/examples/groundline-profiles-page.html,
                                 with one facts row added after Evidence:
                                 <dt>Tracked employees</dt><dd>Ines Holloway, Teo Brandt</dd>
Tracked Employees is a Competitor Profiles field (docs/data-contract.md,
Fields per collection), kept as a field and never written as text
(competitor-profile-template.md, Tracked employees); the page draws it as an
L6 facts row (docs/design-system.md, L6 "Also: tracked employees", and reuse
map, Profile, Tracked employees).

Checks, each a parity run from <pr_root> on copies in a temp folder outside
<pr_root>:
 1. the fixture pair passes parity --view sorrel.
Then, the stored profile unchanged, each planted change to a copy of the page
must make parity fail:
 2. the Tracked employees row (its <dt> and <dd>) removed;
 3. one name dropped from the row ("Ines Holloway");
 4. one name changed ("Teo Brandt" to "Teo Brand");
 5. a name added to the row (", Mara Quist").
The baseline is run first; the planted cases are run either way and reported.
Exit 0 pass, 1 fail.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness as h  # noqa: E402

VIEW = "sorrel"
SOURCE = os.path.join(HERE, "fixtures", "profile-sorrel.md")
PAGE = os.path.join(HERE, "fixtures", "profile-page.html")
PNAME = "fixtures/profile-page.html"
FIELD = '"Tracked Employees": "Ines Holloway, Teo Brandt"'
ROW = "<dt>Tracked employees</dt><dd>Ines Holloway, Teo Brandt</dd>"


def fixture(p):
    try:
        with open(p, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise h.Fail(f"cannot read fixture {p}: {e}")


def run(root):
    errors = []
    src, page = fixture(SOURCE), fixture(PAGE)
    if FIELD not in src.split("\n---\n", 1)[0].splitlines():
        raise h.Fail("fixture: the stored profile's frontmatter has no Tracked Employees field")
    v = h.view(h.parse(page), VIEW, PNAME)
    dl = [n for n in v.iter() if n.tag == "dl" and "facts" in n.classes()]
    if len(dl) != 1 or page.count(ROW) != 1 or not (dl[0].start < page.find(ROW) < dl[0].end):
        raise h.Fail("fixture: the sorrel view's facts list (dl.facts) does not hold the Tracked employees row once")
    cases = [
        ("the Tracked employees row removed", page.replace(ROW, "")),
        ("'Ines Holloway' dropped from the row", page.replace(ROW, "<dt>Tracked employees</dt><dd>Teo Brandt</dd>")),
        ("'Teo Brandt' changed to 'Teo Brand'",
         page.replace(ROW, "<dt>Tracked employees</dt><dd>Ines Holloway, Teo Brand</dd>")),
        ("', Mara Quist' added to the row",
         page.replace(ROW, "<dt>Tracked employees</dt><dd>Ines Holloway, Teo Brandt, Mara Quist</dd>")),
    ]

    with h.Scratch() as s:
        sp = s.write("p.md", src)
        ok, out = h.parity(root, sp, s.write("p.html", page), VIEW)
        if not ok:
            errors.append("case 1: the profile fixture (Tracked employees as an L6 facts row) does not pass "
                          "parity --view sorrel:\n" + h.short(out, 600))
        for i, (what, text) in enumerate(cases, 2):
            if text == page:
                errors.append(f"case {i} ({what}): the planted change did not change the page")
                continue
            ok, out = h.parity(root, sp, s.write(f"p-{i}.html", text), VIEW)
            if ok:
                errors.append(f"case {i}: parity passes on the copy ({what}); it must fail")
    return errors


if __name__ == "__main__":
    h.main(run)
