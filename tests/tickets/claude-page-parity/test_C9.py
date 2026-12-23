"""C9: a monthly review on a Claude page passes parity when its stored
edition opens with the legend line; the legend is not required as page text.

The stored edition and its page are fixtures beside this test, in
fixtures/ (a monthly review in the invented Groundline world, drawn as the
page kit draws a monthly view, view key month-2026-11):
  fixtures/monthly-review-2026-11.md   the stored edition
  fixtures/monthly-page.html           the page, one edition view
The stored edition opens, under its two grey context lines, with the legend
line written as in language-guidelines.md Part 1:
  *🗣️ Talk (announced, not shipped) · 🔧 Implement (verified, shipped) ·
   🔴 High (4-5) · 🟡 Moderate (3) · ⚪ Low (1-2)*
The page does not draw that line: its side-rail key stands in for it.

Checks, each a parity run from <pr_root> on a copy in a temp folder outside
<pr_root>:
 1. precondition: the stored edition holds that legend line, and the
    page's view text holds neither "announced, not shipped" nor "verified,
    shipped" (so the page truly leaves the legend out);
 2. the fixture pair passes parity --view month-2026-11;
 3. the same pair with the Working record cut from both sides (the stored
    block from its divider to the divider before the closing lines, and the
    page's Working record section and its side-rail link) passes, so the
    legend is judged alone;
 4. still caught: the page copy with the opening's own sentence "Every
    direct competitor's release notes were read this run." dropped from its
    lede fails, so leaving the legend out does not leave out the opening.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness as h  # noqa: E402

VIEW = "month-2026-11"
SOURCE = os.path.join(HERE, "fixtures", "monthly-review-2026-11.md")
PAGE = os.path.join(HERE, "fixtures", "monthly-page.html")
LEGEND = ("*🗣️ Talk (announced, not shipped) · 🔧 Implement (verified, shipped) · "
          "🔴 High (4-5) · 🟡 Moderate (3) · ⚪ Low (1-2)*")


def fixture(p):
    try:
        with open(p, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise h.Fail(f"cannot read fixture {p}: {e}")


def without_working_record(src, page):
    i = src.find("---\n\n**Working record")
    j = src.find("---\n\n*A check at the point of writing")
    if i < 0 or j < i:
        raise h.Fail("fixture: the stored Working record block was not found")
    doc = h.parse(page)
    secs = [n for n in doc.iter() if n.tag == "section" and n.attrs.get("id") == "working-record"]
    if len(secs) != 1:
        raise h.Fail("fixture: the page's Working record section was not found")
    page = h.cut(page, secs[0])
    doc = h.parse(page)
    links = [n for n in doc.iter() if n.tag == "a" and n.attrs.get("data-to") == "working-record"
             and any("rail" in a.classes() for a in n.ancestors())]
    if len(links) != 1:
        raise h.Fail("fixture: the side rail's Working record link was not found")
    return src[:i] + src[j:], h.cut(page, links[0])


def run(root):
    errors = []
    src, page = fixture(SOURCE), fixture(PAGE)
    if LEGEND not in src.splitlines():
        raise h.Fail("fixture: the stored edition does not hold the opening legend line")
    vtext = h.view(h.parse(page), VIEW, "fixtures/monthly-page.html").text()
    for w in ("announced, not shipped", "verified, shipped"):
        if w in vtext:
            raise h.Fail(f"fixture: the page's view holds {w!r}, so it does not leave the legend out")

    with h.Scratch() as s:
        ok, out = h.parity(root, s.write("m.md", src), s.write("m.html", page), VIEW)
        if not ok:
            errors.append("case 1: the monthly fixture (stored edition opening with the legend line, page without it) "
                          "does not pass parity --view month-2026-11:\n" + h.short(out, 500))
        src2, page2 = without_working_record(src, page)
        ok, out = h.parity(root, s.write("m2.md", src2), s.write("m2.html", page2), VIEW)
        if not ok:
            errors.append("case 2: the monthly fixture with its Working record cut from both sides (the legend judged "
                          "alone) does not pass parity:\n" + h.short(out, 500))
        lede = " Every direct competitor's release notes were read this run."
        if page.count(lede) != 1:
            raise h.Fail("fixture: the lede sentence to drop was not found once")
        ok, out = h.parity(root, s.write("m3.md", src), s.write("m3.html", page.replace(lede, "")), VIEW)
        if ok:
            errors.append("case 3: parity passes on a page copy whose opening sentence 'Every direct competitor's "
                          "release notes were read this run.' was dropped; it must fail")
    return errors


if __name__ == "__main__":
    h.main(run)
