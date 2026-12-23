"""C15: a competitor profile still in the old store form (not yet moved to
the item shape, competitor-profile-template.md, Moving to the item shape,
section by section; operating-rules.md section 9, Old names after an update)
passes parity when drawn on a Claude page as the page kit draws it.

Fixtures beside this test (the test folder's own copy, not <pr_root>'s):
  fixtures/old-form-profile-claimwise.md   an invented Groundline-world
                                           profile in the old form
  fixtures/old-form-profile-page.html      its page: a home view and the
                                           view claimwise
The stored profile holds the old-form shapes an operator's store holds
today: frontmatter with the old Tier and Tier rationale fields; sections
under their old names (At a glance, Latest moves) and the stored subtitle
line under each; title-pairs with chip backticks after the title (Bets
reading); Latest moves points led by a bold date written "October 5, 2026."
and closed by chip backticks and a link; the positioning block as a quote
block with a title-pair; old four-column claims and evidence tables whose
cells hold chip backticks ("`🔧 Implement`. text"), links and dates; Reality
check gap headings at level 3, a sources line of chips and links joined by
" · ", and old verdicts as "> **Verdict: ...**" quote blocks (no "- Verdict:"
part); Where we win and Do not fight here as raw <aside> callouts opening
with their emoji line, bold point titles and an OKR line; then the Working
record under a level 4 bold heading, with Signal history at level 3, an
older claims table, a previous changelog, a "So what for us" callout,
Open questions, a correction mark and a last-scan line.

The page draws it as the method says (read-layer-adapters.md, Claude
Artifact column; docs/design-system.md; templates/page-kit/snippets.html):
fields in the view's top (meta line, Last scan, L6 facts with the Tier
rationale under Why direct); each "## " section as T1 (eyebrow, the stored
subtitle as its sub, italic notes as C6 grey lines); title-pairs as
<p><strong>title</strong><br>text</p>; chips as text, links as <a>; the
quote blocks (positioning, old verdicts) as <blockquote><p><strong>title
</strong><br>text</p></blockquote>; the old tables as <table class="tb">
with every stored row; gap headings as <h3>; the two callouts as C2 and C3
(section.sec holding div.fu.win, section.sec.join holding div.fu.nof, bold
point titles as p.lab, the OKR line as span.okr, no emoji); the Working
record not drawn.

Checks, each a parity run from <pr_root> on copies in a temp folder outside
<pr_root>:
 1. the fixture pair passes parity --view claimwise;
 2. the pair with the Working record heading at level 3 and Signal history
    at level 2 (the other old form a store holds) passes; the page is
    unchanged, since the Working record is not drawn.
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
WR4 = "#### **Working record: "
SH3 = "### 📒 Signal history\n"


def fixture(p):
    try:
        with open(p, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise h.Fail(f"cannot read fixture {p}: {e}")


def preconditions(src, page):
    fm = src.split("\n---\n", 1)[0]
    body = src.split("\n---\n", 1)[1] if "\n---\n" in src else ""
    need = [
        ('"Tier": 1' in fm.splitlines() and any(l.startswith('"Tier rationale": ') for l in fm.splitlines()),
         "the frontmatter holds the old Tier and Tier rationale fields"),
        ("\n## 🧭 At a glance\n" in body and "\n## 📍 Latest moves\n" in body, "sections under their old names"),
        ("- Verdict:" not in body and body.count("> **Verdict: ") == 2, "old verdicts as quote blocks, no '- Verdict:' part"),
        (body.count("\n<aside>\n") == 3 and body.count("\n</aside>\n") == 3, "raw <aside> callouts"),
        ("**October 5, 2026.** " in body and "`✅ Confirmed`." not in body and "`🔧 Implement`. " in body,
         "old-style dates and chip backticks"),
        (body.count(WR4) == 1 and body.count(SH3) == 1 and "\n## " not in body.split(WR4, 1)[-1],
         "the Working record at level 4 with Signal history at level 3, last in the file"),
    ]
    for ok, what in need:
        if not ok:
            raise h.Fail(f"fixture: the stored profile does not hold {what}")
    v = h.view(h.parse(page), VIEW, "fixtures/old-form-profile-page.html")
    vt = v.text()
    for w in ("Signal history", "Open questions", '"Claims review for legal teams"', "So what for us",
              "Working record:", "packaging agencies opened", "second approver", "priced per agency"):
        if w in vt:
            raise h.Fail(f"fixture: the page view shows Working record content ({w!r})")


def run(root):
    errors = []
    src, page = fixture(SOURCE), fixture(PAGE)
    preconditions(src, page)
    variant = src.replace(WR4, "### **Working record: ").replace(SH3, "## 📒 Signal history\n")
    with h.Scratch() as s:
        pp = s.write("p.html", page)
        ok, out = h.parity(root, s.write("p.md", src), pp, VIEW)
        if not ok:
            errors.append("case 1: the old-form profile fixture pair does not pass parity --view claimwise:\n"
                          + h.short(out, 1500))
        ok, out = h.parity(root, s.write("p-wr3.md", variant), pp, VIEW)
        if not ok:
            errors.append("case 2: with the Working record heading at level 3 and Signal history at level 2, "
                          "the pair does not pass parity --view claimwise:\n" + h.short(out, 1500))
    return errors


if __name__ == "__main__":
    h.main(run)
