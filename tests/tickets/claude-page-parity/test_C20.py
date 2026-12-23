"""C20: a kit header or the L5 join on a table it does not belong to fails.
A third review of the build found wrong pages that still passed: a kit
header row from another component (L1, L4) accepted over any stored table
of the same width, and the L5 join (the date or name and the text in one
first cell) allowed in any table. The kit's fixed L5 header and its join
belong to a claims-like table only: one whose last column is Talk or
Implement, drawn as `table.tb.clm`. Each planted case must fail for its own
cause, shown by a control that passes.

Fixtures beside this test (the test folder's own copy, not <pr_root>'s), all
from the Groundline world already used by C11, C12, C15, C16, C18 and C19:
  fixtures/monthly-theme-watch-2026-11.md + monthly-theme-watch-page.html
    (view month-2026-11)
  fixtures/old-form-profile-claimwise.md + old-form-profile-page.html (view
    claimwise)
  fixtures/flash-report-2026-12-09.md + flash-page.html (the flash view)

Checks, each a parity run from <pr_root> on copies in a temp folder outside
<pr_root>.

A kit header from another component is not the stored header (stored Theme
Watch header "Theme watch | Activity this cycle | Since last cycle |
Reading"; stored old-form claims header "Claim | Source | Origin & certainty
| Verdict"):
 1. the Theme Watch <thead> row replaced by the L4 header "Competitor |
    Threat | Signals | Over time" fails;
 2. replaced by the L1 header "Competitor | Threat | Group | Latest signal"
    fails;
 3. the old-form profile's What they claim table (four columns, class "tb")
    given the L1 header fails.

The L5 header and join belong to a table whose last column is Talk or
Implement:
 4. the Theme Watch table (last column Reading) drawn as `<table class="tb
    clm">` under the L5 header "What they say | Talk or Implement", each
    row's first three cells joined into one page cell (`<span
    class="d0">Theme</span>` and the next two cells), its Reading cell
    second, fails;
 5. a vocabulary-shaped table added to the flash report, "| Company | What
    they call it | First seen |" (last column a date, not Talk or
    Implement), drawn exactly as the control below draws its vocabulary
    table (L5 header, name and text joined, the date in the right cell),
    fails.

A table that is not L5 keeps its stored cells; the join is not allowed
there:
 6. the old-form What they claim table (`class="tb"`) with each row's first
    two stored cells joined into one page cell, under its stored header,
    fails;
 7. the Theme Watch table drawn as `class="tb"` (not clm) with each row's
    first two stored cells joined into one page cell, under its stored
    header, fails.

Controls that must pass: the unmodified monthly, old-form and flash pairs
(run first as baselines), and (8) a flash vocabulary table "| Company | What
they call it | Talk or Implement |" (section The vocabulary, rows Inkhaus /
Claim Check, a check while you type / Talk and Claimwise / Pre-publish
check / Implement) added to the flash report before Regulation watch and
drawn on the page as a section with `<table class="tb clm">` under the L5
header, each row's first cell `<span class="d0">Name</span>Text` and its
second the Talk or Implement mark as the profile pages draw it. The
profiles' own L5 claims tables are covered by C2.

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


def thead(*cells):
    return "<thead><tr>" + "".join(f"<th>{c}</th>" for c in cells) + "</tr></thead>"


L1 = ("Competitor", "Threat", "Group", "Latest signal")
L4 = ("Competitor", "Threat", "Signals", "Over time")
L5 = ("What they say", "Talk or Implement")

# Monthly Theme Watch table, as the fixture page draws it.
TW_OPEN = '<table class="tb clm">'
TW_THEAD = thead("Theme watch", "Activity this cycle", "Since last cycle", "Reading")
HEAT = '<span class="gw"><svg class="ic"><use href="#i-up"/></svg>Heating</span>'
TW_ROWS = [
    ("Claim checking", "Inkhaus beta live for invited agencies, 18 November", HEAT,
     "🔴 The check moved into the editor"),
    ("National coverage", "Claimwise lists 15 transpositions, 24 November", HEAT,
     "🟡 Coverage is becoming a baseline"),
    ("Evidence trail", "Nothing this cycle", "Unchanged", "⚪ Quiet"),
    ("Not ours: proof uploads at retailers",
     "Two retail groups now ask brands to upload claim proof themselves, 20 November", "Unchanged",
     "⚪ A retail change, not one of our themes"),
]


def tr(*cells):
    return "<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>"


TW_TABLE = TW_OPEN + TW_THEAD + "<tbody>" + "".join(tr(*r) for r in TW_ROWS) + "</tbody></table>"
TW_L5 = (TW_OPEN + thead(*L5) + "<tbody>" +
         "".join(tr(f'<span class="d0">{a}</span>{b} {c}', d) for a, b, c, d in TW_ROWS) + "</tbody></table>")
TW_TB_JOIN = ('<table class="tb">' + TW_THEAD + "<tbody>" +
              "".join(tr(f'<span class="d0">{a}</span>{b}', c, d) for a, b, c, d in TW_ROWS) +
              "</tbody></table>")

# Old-form profile, What they claim table, as the fixture page draws it.
OF_HEAD = "<tr><th>Claim</th><th>Source</th><th>Origin &amp; certainty</th><th>Verdict</th></tr>"
OF_R1 = ('<tr><td>"Every claim, every market, one sign-off"</td><td><a href="https://claimwise.example.com" '
         'target="_blank" rel="noopener">Homepage</a>, undated</td><td>Self-declared 🟠 Reported</td>'
         '<td>🗣️ Talk. No market list on the homepage</td></tr>')
OF_R1_JOIN = ('<tr><td>"Every claim, every market, one sign-off" <a href="https://claimwise.example.com" '
              'target="_blank" rel="noopener">Homepage</a>, undated</td><td>Self-declared 🟠 Reported</td>'
              '<td>🗣️ Talk. No market list on the homepage</td></tr>')
OF_R2 = ('<tr><td>National ECGT rules for 12 markets</td><td><a href="https://claimwise.example.com/releases" '
         'target="_blank" rel="noopener">Release notes</a>, October 5, 2026</td><td>Self-declared ✅ Confirmed</td>'
         '<td>🔧 Implement. Each market has its own rule page</td></tr>')
OF_R2_JOIN = ('<tr><td>National ECGT rules for 12 markets <a href="https://claimwise.example.com/releases" '
              'target="_blank" rel="noopener">Release notes</a>, October 5, 2026</td><td>Self-declared ✅ Confirmed'
              '</td><td>🔧 Implement. Each market has its own rule page</td></tr>')

# Flash vocabulary table: stored, and drawn as L5 the way the profile pages draw a claim.
REG_MD = "## 📊 Regulation watch\n"
REG_HTML = '<section class="sec" id="regulation-watch">'
VOCAB = [("Inkhaus", "Claim Check, a check while you type", "talk"),
         ("Claimwise", "Pre-publish check", "implement")]
SEEN = {"Inkhaus": "18 November 2026", "Claimwise": "1 December 2026"}
MARK_MD = {"talk": "🗣️ Talk", "implement": "🔧 Implement"}
MARK_HTML = {"talk": '<b class="ti"><svg class="ic"><use href="#i-talk"/></svg>Talk</b>',
             "implement": '<b class="ti"><svg class="ic"><use href="#i-impl-a"/></svg>Implement</b>'}


def vocab_md(last):
    rows = "".join(f"| {n} | {t} | {MARK_MD[m] if last == 'mark' else SEEN[n]} |\n" for n, t, m in VOCAB)
    head = "Talk or Implement" if last == "mark" else "First seen"
    return (f"## 🗣️ The vocabulary\n\n| Company | What they call it | {head} |\n|---|---|---|\n{rows}\n"
            "---\n\n")


def vocab_html(last):
    rows = "".join(tr(f'<span class="d0">{n}</span>{t}', MARK_HTML[m] if last == "mark" else SEEN[n])
                   for n, t, m in VOCAB)
    return ('<section class="sec" id="the-vocabulary"><p class="eyebrow">The vocabulary</p>'
            '<table class="tb clm">' + thead(*L5) + "<tbody>" + rows + "</tbody></table></section>\n")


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

    once(mpage, TW_TABLE, "the monthly page's Theme Watch table")
    once(msrc, "| Theme watch | Activity this cycle | Since last cycle | Reading |\n",
         "the monthly edition's Theme Watch header row")
    for old in (OF_HEAD, OF_R1, OF_R2):
        once(ppage, old, "the old-form page's What they claim table")
    once(psrc, "| Claim | Source | Origin & certainty | Verdict |\n| --- | --- | --- | --- |\n"
               "| \"Every claim, every market, one sign-off\"",
         "the old-form profile's What they claim table")
    once(fsrc, REG_MD, "the flash report's Regulation watch heading")
    once(fpage, REG_HTML, "the flash page's Regulation watch section")
    if "| Company |" in fsrc or "vocabulary" in fsrc.lower():
        raise h.Fail("fixture: the flash report already holds a Company or vocabulary table")

    baselines = [
        ("the monthly Theme Watch pair", MONTHLY, msrc, mpage),
        ("the old-form profile pair", PROFILE, psrc, ppage),
        ("the flash pair", FLASH, fsrc, fpage),
    ]
    cases = [
        (1, False, "the Theme Watch header replaced by the L4 header 'Competitor | Threat | Signals | Over time'",
         MONTHLY, msrc, mpage.replace(TW_THEAD, thead(*L4))),
        (2, False, "the Theme Watch header replaced by the L1 header 'Competitor | Threat | Group | Latest signal'",
         MONTHLY, msrc, mpage.replace(TW_THEAD, thead(*L1))),
        (3, False, "the old-form What they claim table given the L1 header", PROFILE, psrc,
         ppage.replace(OF_HEAD, "<tr>" + "".join(f"<th>{c}</th>" for c in L1) + "</tr>")),
        (4, False, "the Theme Watch table (last column Reading) drawn as L5: 'What they say | Talk or Implement', "
                   "first three cells joined", MONTHLY, msrc, mpage.replace(TW_TABLE, TW_L5)),
        (5, False, "a vocabulary-shaped table whose last column is 'First seen' drawn as L5 with joined first cells",
         FLASH, fsrc.replace(REG_MD, vocab_md("date") + REG_MD),
         fpage.replace(REG_HTML, vocab_html("date") + REG_HTML)),
        (6, False, "the old-form What they claim table (class tb) with its first two cells joined, under its "
                   "stored header", PROFILE, psrc, ppage.replace(OF_R1, OF_R1_JOIN).replace(OF_R2, OF_R2_JOIN)),
        (7, False, "the Theme Watch table drawn as class tb with its first two cells joined, under its stored "
                   "header", MONTHLY, msrc, mpage.replace(TW_TABLE, TW_TB_JOIN)),
        (8, True, "a flash vocabulary table (Company | What they call it | Talk or Implement) drawn as L5 with the "
                  "kit header and joined first cells", FLASH, fsrc.replace(REG_MD, vocab_md("mark") + REG_MD),
         fpage.replace(REG_HTML, vocab_html("mark") + REG_HTML)),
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
