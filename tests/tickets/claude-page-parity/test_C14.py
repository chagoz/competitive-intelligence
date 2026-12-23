"""C14: a quiet weekly digest drawn on a Claude page passes parity, with every
section that has nothing to report written as the method says, and a
dropped, changed or added grey line or Other competitors row still fails.

Fixtures beside this test (the test folder's own copy, not <pr_root>'s), an
invented quiet week in the Groundline world:
  fixtures/quiet-weekly-digest.md   the stored digest
  fixtures/quiet-week-page.html     its page, one edition view week-2026-12-14
The stored digest is written in the forms of
templates/digest-template-structure.md and passes the check's own payload
mode: This week in AI and Regulation watch found nothing, so each holds only
its grey line "Nothing new on [short names]." (Regulation watch also a gap
line, "Could not be read: ..."); Competitor pulse has no active entry, only
the bold label Other competitors and a Quiet row for every direct competitor
(Inkhaus, Claimwise, Sorrel). Three things to remember holds three items from
groups 2 to 4. The page draws it as docs/design-system.md says for a weekly
digest: the grey lines as C6 (info icon, alert icon for the gap line), the
Other competitors label as T4 and the rows as L2 (table.tb.cmp), as
docs/examples/groundline-digest-page.html does.

Checks, each a parity run from <pr_root> on copies in a temp folder outside
<pr_root>:
 1. the fixture pair passes parity --view week-2026-12-14.
Then, the stored digest unchanged, each planted change to a copy of the page
must make parity fail:
 2. This week in AI: its only grey line removed (the section left with its
    title only);
 3. Regulation watch: "Nothing new on ECGT or the Green Claims Directive."
    changed to "Nothing new on ECGT or CSRD.";
 4. Regulation watch: the gap line "Could not be read: ..." removed;
 5. Other competitors: the Sorrel row removed;
 6. Other competitors: the Claimwise row's note changed, "1 December" to
    "2 December";
 7. Other competitors: a row "Halden & Moor · Quiet · Last signal 30
    September 2026." added;
 8. This week in AI: a second grey line "Nothing new on AI pricing." added.
The baseline is run first; the planted cases are run either way and reported.
Exit 0 pass, 1 fail.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness as h  # noqa: E402

VIEW = "week-2026-12-14"
SOURCE = os.path.join(HERE, "fixtures", "quiet-weekly-digest.md")
PAGE = os.path.join(HERE, "fixtures", "quiet-week-page.html")
PNAME = "fixtures/quiet-week-page.html"


def fixture(p):
    try:
        with open(p, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise h.Fail(f"cannot read fixture {p}: {e}")


def innermost(v, test, what):
    c = [n for n in v.iter() if n is not v and test(n)]
    if not c:
        raise h.Fail(f"cannot plant a change on {PNAME}: {what} not found")
    return min(c, key=lambda n: n.end - n.start)


def edit(raw, n, old, new, what):
    i = raw.find(old, n.start, n.end)
    if i < 0:
        raise h.Fail(f"cannot plant a change on {PNAME}: {what}: {old!r} not found in its markup")
    return raw[:i] + new + raw[i + len(old):]


def section(v, name):
    s = [n for n in v.iter() if n.tag == "section" and n.text().startswith(name)]
    if len(s) != 1:
        raise h.Fail(f"fixture: section {name!r} not found once in the view")
    return s[0]


def run(root):
    errors = []
    src, page = fixture(SOURCE), fixture(PAGE)
    lines = src.splitlines()
    for line in ("*Nothing new on AI claim checks or AI design assistants.*",
                 "*Nothing new on ECGT or the Green Claims Directive.*\\",
                 "**Other competitors**", "*Sorrel · Quiet · Last signal 4 December 2026.*"):
        if line not in lines:
            raise h.Fail(f"fixture: the stored digest has no line {line!r}")
    v = h.view(h.parse(page), VIEW, PNAME)
    ai, reg, pulse = section(v, "This week in AI"), section(v, "Regulation watch"), section(v, "Competitor pulse")
    if any(n.tag == "article" for n in pulse.iter()) or any(n.tag == "article" for n in ai.iter()):
        raise h.Fail("fixture: the quiet sections hold an item")
    ai_gl = innermost(ai, lambda x: "gl" in x.classes(), "the This week in AI grey line")
    reg_gl = innermost(reg, lambda x: "gl" in x.classes() and x.text().startswith("Nothing new on ECGT"),
                       "the Regulation watch grey line")
    gap = innermost(reg, lambda x: "gl" in x.classes() and x.text().startswith("Could not be read:"),
                    "the Regulation watch gap line")
    sorrel = innermost(pulse, lambda x: x.tag == "tr" and x.text().startswith("Sorrel"), "the Sorrel row")
    claimwise = innermost(pulse, lambda x: x.tag == "tr" and x.text().startswith("Claimwise"), "the Claimwise row")
    cases = [
        ("This week in AI with its only grey line removed", h.cut(page, ai_gl)),
        ("Regulation watch with 'the Green Claims Directive' changed to 'CSRD'",
         edit(page, reg_gl, "ECGT or the Green Claims Directive.", "ECGT or CSRD.", "change")),
        ("Regulation watch with its gap line removed", h.cut(page, gap)),
        ("Other competitors with the Sorrel row removed", h.cut(page, sorrel)),
        ("Other competitors with the Claimwise note's '1 December' changed to '2 December'",
         edit(page, claimwise, "Last signal 1 December 2026.", "Last signal 2 December 2026.", "change")),
        ("Other competitors with a row 'Halden & Moor · Quiet · Last signal 30 September 2026.' added",
         page[:sorrel.end] + '<tr><td><a class="cn" href="[profiles page address]#halden-moor">Halden &amp; Moor</a></td>'
         '<td class="s14">Quiet</td><td class="g s14">Last signal 30 September 2026.</td></tr>' + page[sorrel.end:]),
        ("This week in AI with a second grey line 'Nothing new on AI pricing.' added",
         page[:ai_gl.end] + '<p class="gl"><svg class="ic"><use href="#i-info"/></svg>Nothing new on AI pricing.</p>'
         + page[ai_gl.end:]),
    ]

    with h.Scratch() as s:
        sp = s.write("w.md", src)
        ok, out = h.parity(root, sp, s.write("w.html", page), VIEW)
        if not ok:
            errors.append("case 1: the quiet-week fixture (empty sections as grey lines, Other competitors all Quiet) "
                          "does not pass parity --view week-2026-12-14:\n" + h.short(out, 600))
        for i, (what, text) in enumerate(cases, 2):
            if text == page:
                errors.append(f"case {i} ({what}): the planted change did not change the page")
                continue
            ok, out = h.parity(root, sp, s.write(f"w-{i}.html", text), VIEW)
            if ok:
                errors.append(f"case {i}: parity passes on the copy ({what}); it must fail")
    return errors


if __name__ == "__main__":
    h.main(run)
