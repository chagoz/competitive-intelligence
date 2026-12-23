"""C18: wrong pages that a looser parity check let pass still fail. Each
planted case is a page a reader would read wrong; each must fail for its own
cause, shown by a control that passes with that one cause taken away.

Fixtures beside this test (the test folder's own copy, not <pr_root>'s), all
from the Groundline world already used by C11, C12, C15 and C16:
  fixtures/old-form-profile-claimwise.md + old-form-profile-page.html (view
    claimwise)
  fixtures/monthly-theme-watch-2026-11.md + monthly-theme-watch-page.html
    (view month-2026-11)
  fixtures/flash-report-2026-12-09.md + flash-page.html (the flash view)

Checks, each a parity run from <pr_root> on copies in a temp folder outside
<pr_root>.

A reader heading whose title only holds the words "Signal history" or
"Working record" is still a reader heading (the Working record and Signal
history are the profile's own headings, not any heading using their words):
 1. the old-form pair with the Reality check gap "### Where the claim is
    checked" retitled "### Where the claim is checked, per its Signal
    history" on both sides (page <h3> the same) passes;
 2. that pair with, on the page only, that gap's heading, its text, its
    verdict and the Where we win and Do not fight here sections removed
    fails;
 3. as 1, retitled "..., in its Working record" on both sides, passes;
 4. as 2 on the case 3 pair, fails.

A kit table's rows are compared cell by cell, its header and its marks too
(monthly Theme Watch matrix, L5 table, header drawn from the stored header
row):
 5. the header cell "Since last cycle" changed to "Since last cycle (we lead
    every theme)" fails;
 6. the Reading cell "🔴 The check moved into the editor" changed to "⚪ The
    check moved into the editor" fails (the mark is the reading's threat);
 7. in the row National coverage, the word "Claimwise" shifted from the
    second cell to the first ("<td>National coverage Claimwise</td><td>lists
    15 transpositions, 24 November</td>"), every word kept in order, fails.
A kit table whose header is the kit's own fixed header, not a stored header
row, still passes: C2 covers it (every profile view of the example profiles
page draws What they claim as L5 under "What they say | Talk or Implement",
a header no stored profile holds). No case here puts the L5 header over a
stored table with a different header row: L5 has two columns and no rule
says how a stored four-column table would be drawn under it.

A stored table the page leaves out fails even when its cells' words stand
elsewhere on the page in order:
 8. control: the flash report with a short table added at the end of What is
    hot elsewhere (| Company | What opened |, rows Sorrel / evidence vault
    and LabelTrust / registry), and the page with that table drawn as
    <table class="tb"> after the LabelTrust item, passes;
 9. the same stored report, the page unchanged (no table; "Sorrel",
    "evidence vault", "LabelTrust" and "registry" are all in its item text,
    in that order), fails.

The baseline pairs are run first (the unmodified old-form, monthly and flash
pairs must pass); the planted cases are run either way and reported.
Exit 0 pass, 1 fail.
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

GAP_MD = "### Where the claim is checked\n"
GAP_HTML = "<h3>Where the claim is checked</h3>"
GAP_CUT = ('<h3>{t}</h3>\n'
           '<p>They check a claim after the artwork is done, in a review queue. We check it while it is written, '
           'since September 10, 2026.</p>\n'
           '<blockquote><p><strong>Verdict: 🔧 Implement, and it is a different moment from ours.</strong><br>'
           'Do not argue coverage. Argue timing.</p></blockquote>\n')

TH_OLD = "<th>Since last cycle</th>"
TH_NEW = "<th>Since last cycle (we lead every theme)</th>"
MARK_OLD = "<td>🔴 The check moved into the editor</td>"
MARK_NEW = "<td>⚪ The check moved into the editor</td>"
CELL_OLD = "<td>National coverage</td><td>Claimwise lists 15 transpositions, 24 November</td>"
CELL_NEW = "<td>National coverage Claimwise</td><td>lists 15 transpositions, 24 November</td>"

TABLE_AFTER_MD = "No date was given for the first store. 🗣️ Talk · ⚪ Low 2/5.\n" \
                 "[Self-declared] 🟠 Reported, [LabelTrust blog](https://labeltrust.example/blog), 2 December 2026.\n"
TABLE_MD = ("\n| Company | What opened |\n|---|---|\n| Sorrel | evidence vault |\n| LabelTrust | registry |\n")
TABLE_AFTER_HTML = '<span class="pop">Dated 2 Dec 2026.</span></span></span></div></article>'
TABLE_HTML = ('<table class="tb"><thead><tr><th>Company</th><th>What opened</th></tr></thead><tbody>'
              '<tr><td>Sorrel</td><td>evidence vault</td></tr><tr><td>LabelTrust</td><td>registry</td></tr>'
              '</tbody></table>')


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

    once(psrc, GAP_MD, "the old-form profile's second gap heading")
    once(ppage, GAP_CUT.format(t="Where the claim is checked"), "the old-form page's second gap with its verdict")
    for sec in ('<section class="sec" id="claimwise--where-we-win">', '<section class="sec join" id="claimwise--do-not-fight-here">'):
        once(ppage, sec, "the old-form page's callout section")
    for old in (TH_OLD, MARK_OLD, CELL_OLD):
        once(mpage, old, "the monthly page's Theme Watch table")
    once(fsrc, TABLE_AFTER_MD, "the flash report's LabelTrust item")
    once(fpage, TABLE_AFTER_HTML, "the flash page's LabelTrust item")
    for w in ("Sorrel", "evidence vault", "LabelTrust", "registry"):
        if w not in fpage:
            raise h.Fail(f"fixture: the flash page does not hold {w!r}")

    def callouts_cut(page):
        out = page
        for sid in ("claimwise--where-we-win", "claimwise--do-not-fight-here"):
            doc = h.parse(out)
            n = [x for x in doc.iter() if x.tag == "section" and x.attrs.get("id") == sid]
            out = h.cut(out, n[0])
        return out

    def heading_pair(title):
        src = psrc.replace(GAP_MD, "### " + title + "\n")
        page = ppage.replace(GAP_HTML, "<h3>" + title + "</h3>")
        cut = callouts_cut(page.replace(GAP_CUT.format(t=title), ""))
        return src, page, cut

    baselines = [
        ("the old-form profile pair", PROFILE, psrc, ppage),
        ("the monthly Theme Watch pair", MONTHLY, msrc, mpage),
        ("the flash pair", FLASH, fsrc, fpage),
    ]
    cases = []
    for i, title in ((1, "Where the claim is checked, per its Signal history"),
                     (3, "Where the claim is checked, in its Working record")):
        src, page, cut = heading_pair(title)
        cases.append((i, True, f"the old-form pair with the gap retitled {title!r} on both sides", PROFILE, src, page))
        cases.append((i + 1, False, f"the gap {title!r}, its text and verdict, and Where we win and Do not fight "
                                    "here dropped from the page", PROFILE, src, cut))
    cases += [
        (5, False, "a Theme Watch header cell changed to 'Since last cycle (we lead every theme)'", MONTHLY, msrc,
         mpage.replace(TH_OLD, TH_NEW)),
        (6, False, "a Theme Watch Reading cell's mark changed from 🔴 to ⚪", MONTHLY, msrc,
         mpage.replace(MARK_OLD, MARK_NEW)),
        (7, False, "'Claimwise' shifted from the second cell to the first in the National coverage row", MONTHLY, msrc,
         mpage.replace(CELL_OLD, CELL_NEW)),
    ]
    fsrc_t = fsrc.replace(TABLE_AFTER_MD, TABLE_AFTER_MD + TABLE_MD)
    cases += [
        (8, True, "the flash report with a short table added, drawn on the page as a table", FLASH, fsrc_t,
         fpage.replace(TABLE_AFTER_HTML, TABLE_AFTER_HTML + TABLE_HTML)),
        (9, False, "the flash report with a short table added, the page leaving it out (its words elsewhere in order)",
         FLASH, fsrc_t, fpage),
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
