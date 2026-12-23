"""C12: a monthly review drawn on a Claude page passes parity with its
Theme Watch matrix drawn as the L5 table inside the Working record toggle and
Who owns whom as its C6 grey line, and a dropped, changed or added row of the
matrix, or a dropped or changed Who owns whom line, still fails.

Fixtures beside this test (the test folder's own copy, not <pr_root>'s):
  fixtures/monthly-theme-watch-2026-11.md    the stored monthly review
  fixtures/monthly-theme-watch-page.html     its page, one view month-2026-11
They are the C9/C10 fixture pair with two changes: the Theme Watch matrix
holds a block-two row ("Not ours: ...", monthly-review-template.md, The Theme
Watch activity matrix), and the page draws the matrix as
docs/design-system.md says (reuse map: Theme Watch table, L5 table; Heating
with the arrow, as Growing in L3): <table class="tb clm">, each Heating cell
as <span class="gw"> with the up arrow icon, inside the Working record
<details> (I4). In the stored review the matrix is a Markdown table under its
bold label and legend line, as the template stores it. Who owns whom is
stored as the bold title, then the grey line "No tracked company changed
owner or name this month." (monthly-review-template.md, Section 4), and drawn
as a T4 label and a C6 grey line.

Checks, each a parity run from <pr_root> on copies in a temp folder outside
<pr_root>:
 1. the fixture pair passes parity --view month-2026-11.
Then, the stored review unchanged, each planted change to a copy of the page
must make parity fail:
 2. Theme Watch: the row "Evidence trail" removed;
 3. Theme Watch: a cell changed, "Claimwise lists 15 transpositions" to
    "Claimwise lists 18 transpositions";
 4. Theme Watch: a row "Supplier proof | Nothing this cycle | Unchanged |
    ⚪ Quiet" added at the end of the table;
 5. Who owns whom: its grey line removed, the label kept;
 6. Who owns whom: its grey line changed, "this month" to "this quarter".
The baseline is run first; the planted cases are run either way and reported.
Exit 0 pass, 1 fail.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness as h  # noqa: E402

VIEW = "month-2026-11"
SOURCE = os.path.join(HERE, "fixtures", "monthly-theme-watch-2026-11.md")
PAGE = os.path.join(HERE, "fixtures", "monthly-theme-watch-page.html")
PNAME = "fixtures/monthly-theme-watch-page.html"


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


def run(root):
    errors = []
    src, page = fixture(SOURCE), fixture(PAGE)
    lines = src.splitlines()
    for line in ("**Theme Watch activity matrix**", "| Evidence trail | Nothing this cycle | Unchanged | ⚪ Quiet |",
                 "**Who owns whom**\\", "*No tracked company changed owner or name this month.*"):
        if line not in lines:
            raise h.Fail(f"fixture: the stored review has no line {line!r}")
    v = h.view(h.parse(page), VIEW, PNAME)
    wr = [n for n in v.iter() if n.tag == "details" and any(
        isinstance(c, h.Node) and c.tag == "summary" and c.text() == "Working record, November 2026" for c in n.children)]
    if len(wr) != 1:
        raise h.Fail("fixture: the page has no <details> whose <summary> is 'Working record, November 2026'")
    tb = [n for n in wr[0].iter() if n.tag == "table" and n.classes()[:2] == ["tb", "clm"]]
    if len(tb) != 1:
        raise h.Fail("fixture: the Working record holds no <table class=\"tb clm\"> (L5)")
    tb = tb[0]
    gw = [n for n in tb.iter() if "gw" in n.classes()]
    if len(gw) != 2 or not all(n.text() == "Heating" and 'href="#i-up"' in page[n.start:n.end] for n in gw):
        raise h.Fail("fixture: the two Heating cells are not drawn with the up arrow (span.gw)")

    row = innermost(tb, lambda x: x.tag == "tr" and x.text().startswith("Evidence trail"), "the Evidence trail row")
    cell = innermost(tb, lambda x: x.tag == "td" and x.text().startswith("Claimwise lists 15"), "the National coverage cell")
    body = innermost(tb, lambda x: x.tag == "tbody", "the table body")
    gl = innermost(v, lambda x: "gl" in x.classes() and x.text() == "No tracked company changed owner or name this month.",
                   "the Who owns whom grey line")
    cases = [
        ("Theme Watch with the row 'Evidence trail' removed", h.cut(page, row)),
        ("Theme Watch with 'Claimwise lists 15 transpositions' changed to '18'",
         edit(page, cell, "Claimwise lists 15 transpositions", "Claimwise lists 18 transpositions", "change")),
        ("Theme Watch with a row 'Supplier proof | Nothing this cycle | Unchanged | Quiet' added",
         edit(page, body, "</tbody>", "<tr><td>Supplier proof</td><td>Nothing this cycle</td><td>Unchanged</td>"
                                       "<td>⚪ Quiet</td></tr></tbody>", "add")),
        ("Who owns whom with its grey line removed", h.cut(page, gl)),
        ("Who owns whom with 'this month' changed to 'this quarter'",
         edit(page, gl, "name this month.", "name this quarter.", "change")),
    ]

    with h.Scratch() as s:
        sp = s.write("m.md", src)
        ok, out = h.parity(root, sp, s.write("m.html", page), VIEW)
        if not ok:
            errors.append("case 1: the monthly fixture (Theme Watch as an L5 table with Heating arrows inside the "
                          "Working record) does not pass parity --view month-2026-11:\n" + h.short(out, 600))
        for i, (what, text) in enumerate(cases, 2):
            if text == page:
                errors.append(f"case {i} ({what}): the planted change did not change the page")
                continue
            ok, out = h.parity(root, sp, s.write(f"m-{i}.html", text), VIEW)
            if ok:
                errors.append(f"case {i}: parity passes on the copy ({what}); it must fail")
    return errors


if __name__ == "__main__":
    h.main(run)
