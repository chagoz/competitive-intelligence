"""C11: a flash report drawn on a Claude page passes parity with its
Regulation watch and What is hot elsewhere sections, and a dropped, changed or
added sentence, title or item in them still fails.

Fixtures beside this test (the test folder's own copy, not <pr_root>'s), an
invented flash report in the Groundline world:
  fixtures/flash-report-2026-12-09.md   the stored flash report
  fixtures/flash-page.html              its page, one edition view
                                        flash-2026-12-09-who-checks-claims-before-a-designer-publishes
The stored report is written in the forms of templates/flash-report-template.md
and templates/digest-template-structure.md (Stored forms): item title in bold
ending in a backslash, body with its markers, source line; a gap line and a
neutral grey line. It passes the check's own payload mode. The page draws it
as docs/design-system.md sections 4 to 6 say for a flash report: Regulation
watch and What is hot elsewhere as I1 items (meta line, body, source line),
the neutral line as a C6 grey line with the info icon, the gap line with the
alert icon. The sections the coverage map already shows passing on a real
run (strategy brief, vocabulary, Talk versus implement, What users actually
say, Where nobody is playing) are left out: this fixture judges the two
conditional sections.

Checks, each a parity run from <pr_root> on copies in a temp folder outside
<pr_root>:
 1. the fixture pair passes parity --view <key>.
Then, the stored report unchanged, each planted change to a copy of the page
must make parity fail (only the named element's markup is edited):
 2. Regulation watch: the sentence "Both name design files and packaging
    artwork as in scope." dropped from its item;
 3. Regulation watch: the grey line "Nothing new on the Green Claims
    Directive." removed;
 4. What is hot elsewhere: the item "LabelTrust named a retail partner for
    its registry" removed;
 5. What is hot elsewhere: the title "Sorrel opened its evidence vault to
    agencies" changed to "... to brands";
 6. What is hot elsewhere: the sentence "It also opened a help desk for
    agencies." added to the Sorrel item's body;
 7. What is hot elsewhere: a new item "Fernwood Advisory launched a claims
    audit service" (title and body only) added after the LabelTrust item.
The baseline is run first; the planted cases are run either way and reported.
Exit 0 pass, 1 fail.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness as h  # noqa: E402

VIEW = "flash-2026-12-09-who-checks-claims-before-a-designer-publishes"
SOURCE = os.path.join(HERE, "fixtures", "flash-report-2026-12-09.md")
PAGE = os.path.join(HERE, "fixtures", "flash-page.html")
PNAME = "fixtures/flash-page.html"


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
    for line in ("## 📊 Regulation watch", "## 💥 What is hot elsewhere"):
        if line not in src.splitlines():
            raise h.Fail(f"fixture: the stored report has no {line!r} heading")
    v = h.view(h.parse(page), VIEW, PNAME)
    reg, hot = section(v, "Regulation watch"), section(v, "What is hot elsewhere")

    s_drop = " Both name design files and packaging artwork as in scope."
    n = innermost(reg, lambda x: x.tag == "p" and s_drop.strip() in x.text(), "the Regulation watch body")
    cases = [("Regulation watch with the sentence 'Both name design files ...' dropped", edit(page, n, s_drop, "", "drop"))]
    gl = innermost(reg, lambda x: "gl" in x.classes() and "Nothing new on the Green Claims Directive." in x.text(),
                   "the Regulation watch grey line")
    cases.append(("Regulation watch with its grey line 'Nothing new on the Green Claims Directive.' removed", h.cut(page, gl)))
    lt = innermost(hot, lambda x: x.tag == "article" and "LabelTrust named a retail partner" in x.text(), "the LabelTrust item")
    cases.append(("What is hot elsewhere with the item 'LabelTrust named a retail partner for its registry' removed",
                  h.cut(page, lt)))
    so = innermost(hot, lambda x: x.tag == "article" and "Sorrel opened its evidence vault" in x.text(), "the Sorrel item")
    cases.append(("What is hot elsewhere with the title 'Sorrel opened its evidence vault to agencies' changed to '... to brands'",
                  edit(page, so, "Sorrel opened its evidence vault to agencies</h4>",
                       "Sorrel opened its evidence vault to brands</h4>", "title")))
    cases.append(("What is hot elsewhere with the sentence 'It also opened a help desk for agencies.' added to the Sorrel item",
                  edit(page, so, "open to brands only.</p>", "open to brands only. It also opened a help desk for agencies.</p>",
                       "add")))
    new = ('<article class="it"><button class="cp" aria-label="Copy"><svg><use href="#i-copy"/></svg></button>'
           '<h4>Fernwood Advisory launched a claims audit service</h4>'
           '<p>The service reviews a brand\'s environmental claims once a quarter.</p></article>')
    cases.append(("What is hot elsewhere with a new item 'Fernwood Advisory launched a claims audit service' added",
                  page[:lt.end] + new + page[lt.end:]))

    with h.Scratch() as s:
        sp = s.write("f.md", src)
        ok, out = h.parity(root, sp, s.write("f.html", page), VIEW)
        if not ok:
            errors.append("case 1: the flash fixture (Regulation watch and What is hot elsewhere as items, grey lines "
                          f"as C6) does not pass parity --view {VIEW}:\n" + h.short(out, 600))
        for i, (what, text) in enumerate(cases, 2):
            if text == page:
                errors.append(f"case {i} ({what}): the planted change did not change the page")
                continue
            ok, out = h.parity(root, sp, s.write(f"f-{i}.html", text), VIEW)
            if ok:
                errors.append(f"case {i}: parity passes on the copy ({what}); it must fail")
    return errors


if __name__ == "__main__":
    h.main(run)
