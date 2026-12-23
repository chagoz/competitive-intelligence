"""C5: a digest page that drops or flips a lone Talk or Implement mark fails
the page parity check.

The parity check is run as the skill names it, from <pr_root>:
`python3 -I -B skills/weekly-digest/digest_check.py parity <source>
--rendered <page> --view <view key>`. Source: docs/examples/
groundline-weekly-digest.md; page: docs/examples/groundline-digest-page.html;
view: the edition view holding the Cyclometric pulse entry. The entry is the
`<article>` linking `#cyclometric`; its mark is its `class="meta"` element,
which holds Talk or Implement and no threat (a lone mark). In the source, the
lone mark is the line under `### Cyclometric` that is only `🗣️ Talk` or
`🔧 Implement`. Planted copies are written outside <pr_root>.
Asserts:
 1. The unchanged example passes (exit 0).
 2. The page with the Cyclometric meta element removed fails (exit 1).
 3. The page with that mark flipped (Talk to Implement or back, word and
    icon) fails (exit 1).
 4. The source with its lone mark flipped, against the unchanged page, fails
    (exit 1).
 5. The check script embedded in skills/weekly-digest/SKILL.md (the ```python
    block under `## Check script`) is identical to digest_check.py, line ends
    and trailing blank lines aside.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

SOURCE = "docs/examples/groundline-weekly-digest.md"
PAGE = "docs/examples/groundline-digest-page.html"
SKILL = "skills/weekly-digest/SKILL.md"
FLIP = {"Talk": "Implement", "Implement": "Talk"}
ICON = {"Talk": "#i-talk", "Implement": "#i-impl-a"}
EMOJI = {"Talk": "\U0001f5e3\ufe0f", "Implement": "\U0001f527"}


def parity(root, source, page, view):
    return h.run(root, h.DIGEST_CHECK, ["parity", source, "--rendered", page, "--view", view])


def element_end(html, start, tag):
    """The offset just after the element of tag opened at start, nested tags of the same name counted."""
    depth, pos = 0, start
    rx = re.compile(r"<(/?)%s\b[^>]*>" % tag, re.I)
    for m in rx.finditer(html, start):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.end()
    raise h.Fail(f"{PAGE}: an unclosed <{tag}>")


def cyclometric_meta(page):
    """(start, end, mark) of the meta element in the article linking #cyclometric."""
    link = re.search(r'href="[^"]*#cyclometric"', page)
    if not link:
        raise h.Fail(f"{PAGE} has no link to #cyclometric")
    art = page.rfind("<article", 0, link.start())
    if art < 0:
        raise h.Fail(f"{PAGE}: the #cyclometric link sits in no <article>")
    art_end = element_end(page, art, "article")
    m = re.search(r'<(\w+)\b[^>]*class="[^"]*\bmeta\b[^"]*"', page[art:art_end])
    if not m:
        raise h.Fail(f"{PAGE}: the Cyclometric pulse entry has no meta element (no Talk or Implement mark drawn)")
    start = art + m.start()
    end = element_end(page, start, m.group(1))
    text = re.sub(r"<[^>]+>", " ", page[start:end])
    marks = re.findall(r"\b(Talk|Implement)\b", text)
    if len(marks) != 1 or re.search(r"threat|/5|\d", text, re.I):
        raise h.Fail(f"{PAGE}: the Cyclometric meta element is not a lone Talk or Implement mark: {' '.join(text.split())!r}")
    return start, end, marks[0]


def view_of(page, at):
    views = [(m.start(), m.group(1)) for m in re.finditer(r'data-view="([^"]+)"', page) if m.start() < at]
    if not views:
        raise h.Fail(f"{PAGE}: the Cyclometric entry sits in no view")
    return views[-1][1]


def embedded(root):
    skill = h.read(root, SKILL)
    m = re.search(r"(?ms)^## Check script\s*\n.*?^```python[ \t]*\n(.*?)^```[ \t]*$", skill)
    if not m:
        return None
    return m.group(1)


def norm(s):
    lines = [l.rstrip() for l in s.replace("\r\n", "\n").split("\n")]
    while lines and not lines[-1]:
        lines.pop()
    return lines


def test(root, scratch):
    errors = []
    src_path, page_path = os.path.join(root, SOURCE), os.path.join(root, PAGE)
    page = h.read(root, PAGE)
    source = h.read(root, SOURCE)
    start, end, mark = cyclometric_meta(page)
    view = view_of(page, start)

    code, out = parity(root, src_path, page_path, view)
    if code != 0:
        errors.append(f"the unchanged example does not pass parity (exit {code}):\n{h.tail(out)}")

    dropped = h.write(os.path.join(scratch, "dropped.html"), page[:start] + page[end:])
    code, out = parity(root, src_path, dropped, view)
    if code != 1:
        errors.append(f"the page with Cyclometric's lone {mark} mark removed: parity exit {code}, expected 1:\n{h.tail(out, 4)}")

    other = FLIP[mark]
    seg = page[start:end].replace(ICON[mark], ICON[other])
    seg = re.sub(r"\b%s\b" % mark, other, seg)
    flipped = h.write(os.path.join(scratch, "flipped.html"), page[:start] + seg + page[end:])
    code, out = parity(root, src_path, flipped, view)
    if code != 1:
        errors.append(f"the page with Cyclometric's lone mark drawn as {other} instead of {mark}: parity exit {code}, "
                      f"expected 1:\n{h.tail(out, 4)}")

    sec = re.search(r"(?ms)^###\s+Cyclometric\b.*?(?=^#{1,3}\s|^\*\*Other competitors|\Z)", source)
    if not sec:
        raise h.Fail(f"{SOURCE} has no ### Cyclometric entry")
    lone = re.search(r"(?m)^\s*(?:\U0001f5e3\ufe0f?|\U0001f527)\s*(Talk|Implement)\s*$", sec.group(0))
    if not lone:
        raise h.Fail(f"{SOURCE}: the Cyclometric entry has no line that is only its Talk or Implement mark")
    a, b = sec.start() + lone.start(), sec.start() + lone.end()
    s_other = FLIP[lone.group(1)]
    src_flipped = h.write(os.path.join(scratch, "groundline-weekly-digest.md"),
                          source[:a] + f"{EMOJI[s_other]} {s_other}" + source[b:])
    code, out = parity(root, src_flipped, page_path, view)
    if code != 1:
        errors.append(f"the source with Cyclometric's lone mark flipped to {s_other}, page unchanged: parity exit "
                      f"{code}, expected 1:\n{h.tail(out, 4)}")

    copy = embedded(root)
    if copy is None:
        errors.append(f"{SKILL} has no ```python block under '## Check script'")
    elif norm(copy) != norm(h.read(root, h.DIGEST_CHECK)):
        errors.append(f"the check script embedded in {SKILL} differs from {h.DIGEST_CHECK}")
    return errors


if __name__ == "__main__":
    h.main(test)
