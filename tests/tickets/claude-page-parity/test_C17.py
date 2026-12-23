"""C17: on a competitor profile still in the old store form, drawn on a Claude
page, the parity check fails a page that shows Working record content. On a
Claude Artifact the Working record (Signal history, older claims, previous
changelogs, closed decisions, open questions kept there) is not drawn
(read-layer-adapters.md, Working record and Signal history rows; design-system.md
section 6, Competitor profile: never shown to readers), whatever heading level
the old store gives it.

Fixtures: the C15 pair (fixtures/old-form-profile-claimwise.md and
fixtures/old-form-profile-page.html, view claimwise), read from the test
folder's own copy, not <pr_root>'s. In the stored profile the Working record
starts at its level 4 bold heading and runs to the end of the file; it holds
Open questions as a bold label and a numbered list.

Checks, each a parity run from <pr_root> on copies in a temp folder outside
<pr_root>:
 1. the fixture pair passes parity --view claimwise.
Then, the stored profile unchanged, each planted addition to a copy of the
page, after the Do not fight here section, must make parity fail:
 2. the Working record's Open questions drawn as a C5 section (eyebrow Open
    questions, its two lines in ol.oq);
 3. the Working record drawn as a closed toggle at the bottom of the view
    (<details class="dt"><summary>Working record</summary>, as Notion draws
    it), holding the Signal history table;
 4. the Working record's "So what for us" callout drawn as a C1 box
    ("What's for us" and its two sentences);
 5. the Working record's previous changelog point drawn as a paragraph
    ("August 2026, the review queue added a second approver." and its text).
The baseline is run first; the planted cases are run either way and reported.
Exit 0 pass, 1 fail.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness as h  # noqa: E402

VIEW = "claimwise"
SOURCE = os.path.join(HERE, "fixtures", "old-form-profile-claimwise.md")
PAGE = os.path.join(HERE, "fixtures", "old-form-profile-page.html")
ANCHOR = "</section>\n</div><aside class=\"rail\">"
COPY = '<button class="cp" aria-label="Copy"><svg><use href="#i-copy"/></svg></button>'

ADDED = [
    ("the Working record's Open questions drawn as a section",
     '<section class="sec" id="claimwise--open-questions"><p class="eyebrow">Open questions</p>'
     '<p class="sub">What we do not know yet.</p><ol class="oq">'
     '<li>Whether the partner programme is priced per agency or per brand.</li>'
     '<li>When the four missing markets get rule pages.</li></ol></section>\n'),
    ("the Working record drawn as a closed toggle holding the Signal history table",
     '<details class="dt"><summary>Working record</summary><table class="tb"><thead>\n'
     '<tr><th>Date</th><th>Type</th><th>What happened</th><th>Grade</th><th>Source</th></tr>\n'
     '</thead><tbody>\n'
     '<tr><td>2026-10-05</td><td>Signal</td><td>National ECGT rules for 12 markets</td><td>🔧 Implement</td>'
     '<td>Self-declared ✅ Confirmed <a href="https://claimwise.example.com/releases">release notes</a></td></tr>\n'
     '<tr><td>2026-09-10</td><td>Partnership</td><td>Partner programme for packaging agencies opened</td>'
     '<td>🗣️ Talk</td><td>Self-declared 🟠 Reported <a href="https://claimwise.example.com/partners">partners page</a>'
     '</td></tr>\n'
     '<tr><td>2026-05-20</td><td>Signal</td><td>Claims review moved to a per-market price</td><td>🔧 Implement</td>'
     '<td>Independent ✅ Confirmed pricing page</td></tr>\n'
     '</tbody></table></details>\n'),
    ("the Working record's So what for us callout drawn as a What's for us box",
     '<section class="sec join" id="claimwise--so-what"><div class="fu cpb">' + COPY + "<b>What's for us</b>"
     'Every loss to Claimwise came from a legal-led evaluation. Reach the design team before legal does.'
     '</div></section>\n'),
    ("the Working record's previous changelog point drawn as a paragraph",
     '<section class="sec" id="claimwise--previous-changelog"><p><strong>August 2026, the review queue added a '
     'second approver.</strong><br>Legal and brand now sign off in turn. Nothing changed for designers.</p>'
     '</section>\n'),
]


def fixture(p):
    try:
        with open(p, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise h.Fail(f"cannot read fixture {p}: {e}")


def run(root):
    errors = []
    src, page = fixture(SOURCE), fixture(PAGE)
    h.view(h.parse(page), VIEW, "fixtures/old-form-profile-page.html")
    if page.count(ANCHOR) != 1:
        raise h.Fail("fixture: the end of the claimwise view's main column is not found once on the page")
    wr = src.split("#### **Working record: ", 1)
    if len(wr) != 2 or "**Open questions**" not in wr[1] or "So what for us" not in wr[1] \
            or "second approver" not in wr[1] or "Claims review moved to a per-market price" not in wr[1]:
        raise h.Fail("fixture: the stored profile's Working record does not hold the parts this test draws")
    with h.Scratch() as s:
        sp = s.write("p.md", src)
        ok, out = h.parity(root, sp, s.write("p.html", page), VIEW)
        if not ok:
            errors.append("case 1: the old-form profile fixture pair (C15) does not pass parity --view claimwise, "
                          "so a planted change proves nothing:\n" + h.short(out, 600))
        for i, (what, block) in enumerate(ADDED, 2):
            text = page.replace(ANCHOR, "</section>\n" + block + "</div><aside class=\"rail\">")
            ok, out = h.parity(root, sp, s.write(f"p-{i}.html", text), VIEW)
            if ok:
                errors.append(f"case {i}: parity passes on the copy ({what}); it must fail")
    return errors


if __name__ == "__main__":
    h.main(run)
