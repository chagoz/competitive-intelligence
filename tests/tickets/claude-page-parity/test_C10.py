"""C10: a monthly review on a Claude page passes parity with its Working
record drawn as a details toggle, and the Working record's content is still
compared.

Fixtures as in C9 (fixtures/monthly-review-2026-11.md and
fixtures/monthly-page.html, view month-2026-11). In the stored edition the
Working record is a bold line, "**Working record, November 2026**", after a
divider, then its content: bold labels ending in a backslash, each followed
by its sentences, and the Theme Watch matrix with its legend line and table.
On the page it is drawn as the monthly Working record is in
docs/design-system.md (I4 and the reuse map) and
templates/read-layer-adapters.md (Toggle row):
<details class="dt"><summary>Working record, November 2026</summary>...
</details>, the labels as <p class="lab">, the sentences as <p>. The page
also holds one item Details toggle (I4, <summary>Details</summary>) in the
first key learning, holding that item's source line only.

Checks, each a parity run from <pr_root> on copies in a temp folder outside
<pr_root>:
 1. the fixture pair passes parity --view month-2026-11;
 2. the same pair with the opening legend line removed from the stored
    edition passes, so the Working record is judged alone (C9 judges the
    legend).
Then, the stored edition unchanged, each planted change to a copy of the
page must make parity fail. The element is the innermost element in the view
whose text holds the named sentence, and only its markup is edited:
 3. Working record, a sentence dropped: "One named Claimwise and its
    national coverage, the other gave no competitor." removed;
 4. Working record, a sentence changed: "Two deals were lost in November."
    changed to "Four deals were lost in November.";
 5. Working record, a sentence added: "A third deal is still open with
    Brandsure." added after "...the other gave no competitor.";
 6. the item Details toggle of the first key learning, a sentence added:
    <p>Both studios work for the same retail client.</p> added right after
    its <summary>Details</summary>, so an item's Details still holds only
    its source line's words.
The baselines are run first; the planted cases are run either way and
reported, and the test fails if a baseline fails or a planted case passes.
Exit 0 pass, 1 fail.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness as h  # noqa: E402

VIEW = "month-2026-11"
SOURCE = os.path.join(HERE, "fixtures", "monthly-review-2026-11.md")
PAGE = os.path.join(HERE, "fixtures", "monthly-page.html")
PNAME = "fixtures/monthly-page.html"
LEGEND = ("*🗣️ Talk (announced, not shipped) · 🔧 Implement (verified, shipped) · "
          "🔴 High (4-5) · 🟡 Moderate (3) · ⚪ Low (1-2)*\n\n")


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
    """Replace the first `old` inside element n's markup with `new`."""
    i = raw.find(old, n.start, n.end)
    if i < 0:
        raise h.Fail(f"cannot plant a change on {PNAME}: {what}: {old!r} not found in its markup")
    return raw[:i] + new + raw[i + len(old):]


def run(root):
    errors = []
    src, page = fixture(SOURCE), fixture(PAGE)
    if src.count(LEGEND) != 1:
        raise h.Fail("fixture: the stored edition does not hold the opening legend line once")
    doc = h.parse(page)
    v = h.view(doc, VIEW, PNAME)
    wr = [n for n in v.iter() if n.tag == "details" and any(
        c.tag == "summary" and c.text() == "Working record, November 2026" for c in n.children if isinstance(c, h.Node))]
    if len(wr) != 1:
        raise h.Fail("fixture: the page has no <details> whose <summary> is 'Working record, November 2026'")
    wr = wr[0]
    if "**Working record, November 2026**" not in src.splitlines():
        raise h.Fail("fixture: the stored edition has no bold Working record line")

    s1 = "Two deals were lost in November."
    s2 = "One named Claimwise and its national coverage, the other gave no competitor."
    n = innermost(wr, lambda x: s2 in x.text() and s1 in x.text(), "the Lost deals paragraph")
    cases = [
        ("Working record with the sentence 'One named Claimwise ...' dropped", edit(page, n, " " + s2, "", "drop")),
        ("Working record with 'Two deals were lost' changed to 'Four deals were lost'",
         edit(page, n, s1, "Four deals were lost in November.", "change")),
        ("Working record with the sentence 'A third deal is still open with Brandsure.' added",
         edit(page, n, s2, s2 + " A third deal is still open with Brandsure.", "add")),
    ]
    det = [x for x in v.iter() if x.tag == "details" and any(
        c.tag == "summary" and c.text() == "Details" for c in x.children if isinstance(c, h.Node))]
    if not det:
        raise h.Fail("fixture: the page has no item Details toggle")
    if "two agency posts" not in det[0].text():
        raise h.Fail("fixture: the first Details toggle is not the first key learning's")
    cases.append(("the first key learning's Details toggle with '<p>Both studios work for the same retail client.</p>' added",
                  edit(page, det[0], "<summary>Details</summary>",
                       "<summary>Details</summary><p>Both studios work for the same retail client.</p>", "details")))

    with h.Scratch() as s:
        sp = s.write("m.md", src)
        ok, out = h.parity(root, sp, s.write("m.html", page), VIEW)
        if not ok:
            errors.append("case 1: the monthly fixture (Working record drawn as details/summary) does not pass "
                          "parity --view month-2026-11:\n" + h.short(out, 500))
        ok, out = h.parity(root, s.write("m2.md", src.replace(LEGEND, "")), s.write("m2.html", page), VIEW)
        if not ok:
            errors.append("case 2: the monthly fixture without the opening legend line (the Working record judged "
                          "alone) does not pass parity:\n" + h.short(out, 500))
        for i, (what, text) in enumerate(cases, 3):
            if text == page:
                errors.append(f"case {i} ({what}): the planted change did not change the page")
                continue
            ok, out = h.parity(root, sp, s.write(f"m-{i}.html", text), VIEW)
            if ok:
                errors.append(f"case {i}: parity passes on the copy ({what}); it must fail")
    return errors


if __name__ == "__main__":
    h.main(run)
