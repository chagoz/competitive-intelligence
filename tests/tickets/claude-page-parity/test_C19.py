"""C19: more wrong pages a looser parity check let pass still fail. A
second review of the build found pages a reader would read wrong that still
passed: a kit table whose header row is not the stored one, cells split
another way than the stored ones while every word is kept, a reader heading
titled with the words Working record at its start, and a stored table with
a header row and no body rows that the page leaves out. Each planted case
must fail for its own cause, shown by a control that passes.

Fixtures beside this test (the test folder's own copy, not <pr_root>'s), all
from the Groundline world already used by C11, C12, C15, C16 and C18:
  fixtures/monthly-theme-watch-2026-11.md + monthly-theme-watch-page.html
    (view month-2026-11)
  fixtures/old-form-profile-claimwise.md + old-form-profile-page.html (view
    claimwise)
  fixtures/flash-report-2026-12-09.md + flash-page.html (the flash view)

Checks, each a parity run from <pr_root> on copies in a temp folder outside
<pr_root>.

The kit table's header is the stored header row; kit header words in
another arrangement, or no header at all, fail (monthly Theme Watch matrix,
stored header "Theme watch | Activity this cycle | Since last cycle |
Reading"):
 1. the page's <thead> row replaced by "Story | Signals | Status | Threat"
    fails;
 2. replaced by "Competitor | Threat | Status | Group" fails;
 3. replaced by "Threat | Status" (two header cells over four-cell rows)
    fails;
 4. the <thead> removed from the page entirely fails.

A row's cells are the stored cells; the same words split another way fail:
 5. the National coverage row drawn as "<td>National coverage
    Claimwise</td><td>lists 15 transpositions,</td><td>24 November</td>"
    and its last two cells (C18 case 7 plus one more split: five cells)
    fails;
 6. the Evidence trail row drawn as five cells, its stored cell "Nothing
    this cycle" split into "Nothing" and "this cycle", fails;
 7. the Evidence trail row drawn as three cells, its threat reading "⚪
    Quiet" moved into the "Since last cycle" cell ("Unchanged ⚪ Quiet"),
    fails.

A reader heading whose title starts with the words Working record is still a
reader heading (the Working record is the profile's own `#### **Working
record: ...**` heading, not any heading using its words):
 8. the old-form pair with the Reality check gap "### Where the claim is
    checked" retitled "### Working record of the board" on both sides (page
    <h3> the same) passes;
 9. that pair with, on the page only, that gap's heading, its text, its
    verdict and the Where we win and Do not fight here sections removed
    fails.

A stored table with a header row and no body rows is still a stored table:
 10. the flash report with "| Company | What opened |" and "|---|---|"
    added after the LabelTrust item, the page unchanged (no such table),
    fails.

Controls that must pass: the unmodified monthly, old-form and flash pairs
(run first as baselines) and case 8. A kit table whose header is the kit's
own fixed header, not a stored header row (L5 "What they say | Talk or
Implement" over joined cells), still passes: C2 covers it, as C18 states.

The planted cases are run either way and reported. Exit 0 pass, 1 fail.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness as h  # noqa: E402

FX = os.path.join(HERE, "fixtures")
PROFILE = ("old-form-profile-claimwise.md", "old-form-profile-page.html", "claimwise")
MONTHLY = ("monthly-theme-watch-2026-11.md", "monthly-theme-watch-page.html", "month-2026-11")
FLASH = ("flash-report-2026-12-09.md", "flash-page.html",
         "flash-2026-12-09-who-checks-claims-before-a-designer-publishes")

THEAD = ("<thead><tr><th>Theme watch</th><th>Activity this cycle</th><th>Since last cycle</th>"
         "<th>Reading</th></tr></thead>")


def thead(*cells):
    return "<thead><tr>" + "".join(f"<th>{c}</th>" for c in cells) + "</tr></thead>"


HEAT = '<td><span class="gw"><svg class="ic"><use href="#i-up"/></svg>Heating</span></td>'
ROW_NC = ("<tr><td>National coverage</td><td>Claimwise lists 15 transpositions, 24 November</td>" + HEAT +
          "<td>🟡 Coverage is becoming a baseline</td></tr>")
ROW_NC_SPLIT = ("<tr><td>National coverage Claimwise</td><td>lists 15 transpositions,</td><td>24 November</td>" +
                HEAT + "<td>🟡 Coverage is becoming a baseline</td></tr>")
ROW_ET = "<tr><td>Evidence trail</td><td>Nothing this cycle</td><td>Unchanged</td><td>⚪ Quiet</td></tr>"
ROW_ET_5 = ("<tr><td>Evidence trail</td><td>Nothing</td><td>this cycle</td><td>Unchanged</td>"
            "<td>⚪ Quiet</td></tr>")
ROW_ET_3 = "<tr><td>Evidence trail</td><td>Nothing this cycle</td><td>Unchanged ⚪ Quiet</td></tr>"

GAP_MD = "### Where the claim is checked\n"
GAP_HTML = "<h3>Where the claim is checked</h3>"
GAP_CUT = ('<h3>{t}</h3>\n'
           '<p>They check a claim after the artwork is done, in a review queue. We check it while it is written, '
           'since September 10, 2026.</p>\n'
           '<blockquote><p><strong>Verdict: 🔧 Implement, and it is a different moment from ours.</strong><br>'
           'Do not argue coverage. Argue timing.</p></blockquote>\n')
TITLE = "Working record of the board"

TABLE_AFTER_MD = "No date was given for the first store. 🗣️ Talk · ⚪ Low 2/5.\n" \
                 "[Self-declared] 🟠 Reported, [LabelTrust blog](https://labeltrust.example/blog), 2 December 2026.\n"
EMPTY_TABLE_MD = "\n| Company | What opened |\n|---|---|\n"


def fixture(name):
    p = os.path.join(FX, name)
    try:
        with open(p, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise h.Fail(f"cannot read fixture {p}: {e}")


def once(text, old, what):
    if text.count(old) != 1:
        raise h.Fail(f"fixture: {what}: {old[:70]!r} is not there exactly once")


def run(root):
    errors = []
    psrc, ppage = fixture(PROFILE[0]), fixture(PROFILE[1])
    msrc, mpage = fixture(MONTHLY[0]), fixture(MONTHLY[1])
    fsrc, fpage = fixture(FLASH[0]), fixture(FLASH[1])
    for name, text, key in ((PROFILE[1], ppage, PROFILE[2]), (MONTHLY[1], mpage, MONTHLY[2]),
                            (FLASH[1], fpage, FLASH[2])):
        h.view(h.parse(text), key, "fixtures/" + name)

    for old in (THEAD, ROW_NC, ROW_ET):
        once(mpage, old, "the monthly page's Theme Watch table")
    once(msrc, "| Theme watch | Activity this cycle | Since last cycle | Reading |\n",
         "the monthly edition's Theme Watch header row")
    once(psrc, GAP_MD, "the old-form profile's second gap heading")
    once(ppage, GAP_CUT.format(t="Where the claim is checked"), "the old-form page's second gap with its verdict")
    for sec in ('<section class="sec" id="claimwise--where-we-win">',
                '<section class="sec join" id="claimwise--do-not-fight-here">'):
        once(ppage, sec, "the old-form page's callout section")
    once(fsrc, TABLE_AFTER_MD, "the flash report's LabelTrust item")
    if "| Company |" in fsrc:
        raise h.Fail("fixture: the flash report already holds a Company table")

    def callouts_cut(page):
        out = page
        for sid in ("claimwise--where-we-win", "claimwise--do-not-fight-here"):
            doc = h.parse(out)
            n = [x for x in doc.iter() if x.tag == "section" and x.attrs.get("id") == sid]
            out = h.cut(out, n[0])
        return out

    baselines = [
        ("the monthly Theme Watch pair", MONTHLY, msrc, mpage),
        ("the old-form profile pair", PROFILE, psrc, ppage),
        ("the flash pair", FLASH, fsrc, fpage),
    ]
    cases = [
        (1, False, "the Theme Watch header replaced by 'Story | Signals | Status | Threat'", MONTHLY, msrc,
         mpage.replace(THEAD, thead("Story", "Signals", "Status", "Threat"))),
        (2, False, "the Theme Watch header replaced by 'Competitor | Threat | Status | Group'", MONTHLY, msrc,
         mpage.replace(THEAD, thead("Competitor", "Threat", "Status", "Group"))),
        (3, False, "the Theme Watch header replaced by 'Threat | Status' over four-cell rows", MONTHLY, msrc,
         mpage.replace(THEAD, thead("Threat", "Status"))),
        (4, False, "the Theme Watch header removed from the page (no <thead>)", MONTHLY, msrc,
         mpage.replace(THEAD, "")),
        (5, False, "the National coverage row's words split into other cells (five cells, words in order)",
         MONTHLY, msrc, mpage.replace(ROW_NC, ROW_NC_SPLIT)),
        (6, False, "the Evidence trail row as five cells, 'Nothing this cycle' split in two", MONTHLY, msrc,
         mpage.replace(ROW_ET, ROW_ET_5)),
        (7, False, "the Evidence trail row as three cells, '⚪ Quiet' moved into the Since last cycle cell",
         MONTHLY, msrc, mpage.replace(ROW_ET, ROW_ET_3)),
    ]
    src8 = psrc.replace(GAP_MD, "### " + TITLE + "\n")
    page8 = ppage.replace(GAP_HTML, "<h3>" + TITLE + "</h3>")
    cut9 = callouts_cut(page8.replace(GAP_CUT.format(t=TITLE), ""))
    cases += [
        (8, True, f"the old-form pair with the gap retitled {TITLE!r} on both sides", PROFILE, src8, page8),
        (9, False, f"the gap {TITLE!r}, its text and verdict, and Where we win and Do not fight here dropped "
                   "from the page", PROFILE, src8, cut9),
        (10, False, "the flash report with a header-only table '| Company | What opened |' added, the page "
                    "leaving it out", FLASH, fsrc.replace(TABLE_AFTER_MD, TABLE_AFTER_MD + EMPTY_TABLE_MD), fpage),
    ]

    with h.Scratch() as s:
        for what, fx, src, page in baselines:
            ok, out = h.parity(root, s.write("b.md", src), s.write("b.html", page), fx[2])
            if not ok:
                errors.append(f"baseline: {what} does not pass parity --view {fx[2]}, so a planted case proves "
                              "less:\n" + h.short(out, 500))
        for i, must_pass, what, fx, src, page in cases:
            ok, out = h.parity(root, s.write(f"c{i}.md", src), s.write(f"c{i}.html", page), fx[2])
            if must_pass and not ok:
                errors.append(f"case {i}: parity fails on {what}; it must pass:\n" + h.short(out, 500))
            elif not must_pass and ok:
                errors.append(f"case {i}: parity passes on the copy ({what}); it must fail")
    return errors


if __name__ == "__main__":
    h.main(run)
