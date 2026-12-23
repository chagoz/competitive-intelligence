"""C2: navigation rows get no copy control: kit.js's open-time step excludes
them, none is stored, and the K1 rule says so.

Reading of "block" (criteria.md, an interpretation of K1 to confirm with the
owner): a row that is a whole-row link is navigation, not a content block,
so a hover never offers to copy a link row. Navigation rows: body rows of
table.tb.hub (the competitors hub, L1) and of table.tb.sty (the stories
table, L3: kit.js opens any .sty row as a whole), and the H2 edition rows
(a.er in .eds) of the home.
Asserts:
 1. templates/page-kit/kit.js's open-time step (harness.Step, read as in
    test_C1) selects no element of a navigation row (the row or anything
    in it) on any docs/examples/*-page.html, in the H2, L1 and L3 snippets,
    or in fixtures/open-page.html's H2 edition row; and no navigation row
    holds a stored .cp on those pages.
 2. kit.js, where it builds the H2 edition rows (the code from 'class="er"'
    to the next join( ), writes no .cp.
 3. templates/page-kit/snippets.html: the L1, L3 and H2 snippets hold no
    .cp.
 4. docs/design-system.md, in the K1 row: one sentence (or table cell)
    holding a word of exclusion (no, not, never, none, without, except)
    names the navigation rows: H2 (or "edition row"), L1 (or "competitors
    table" or "hub") and L3 (or "stories table").
Self-check first: this reading passes fixtures/open-page.html with
fixtures/open-kit.js.txt and fails it with that step's .hub and .sty
exclusion taken out.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

NEG = re.compile(r"(?i)\b(no|not|never|none|without|except)\b")
GUARD = "if(el.closest('.hub,.sty'))return;"


def judge(raw, js, where):
    st = h.Step(js)
    if not st.found:
        return [f"{where}: {h.KIT_JS} has no open-time step adding the copy control ({st.why}), "
                "so this test cannot read what it excludes"]
    return h.nav_faults(raw, st, where)


def self_check():
    out = []
    page, js = h.fixture("open-page.html"), h.fixture("open-kit.js.txt")
    good = judge(page, js, "fixtures/open-page.html")
    if good:
        out.append("test self-check: this test's reading fails its own open-time fixture: " + "; ".join(good[:3]))
    if GUARD not in js or not judge(page, js.replace(GUARD, ""), "fixtures/open-page.html"):
        out.append("test self-check: this test's reading passes a step that adds the control to hub and stories rows")
    return out


def run(root):
    errors = self_check()
    js = h.read(root, h.KIT_JS)
    for rel, raw in h.pages(root):
        errors += judge(raw, js, rel)
    eds = h.fixture("open-page.html")
    errors += [e for e in judge(eds, js, "fixtures/open-page.html (H2 edition row)") if "edition row" in e]
    for m in re.finditer(r"class=(\\?['\"])er\1|class=\"er\"|class='er'", js):
        end = js.find("join(", m.end())
        seg = js[m.start(): end if end > 0 else len(js)]
        if re.search(r"\bcp\b", seg):
            errors.append(f"{h.KIT_JS}: the code that builds the H2 edition rows writes a copy control (.cp)")
    snip = h.read(root, h.SNIPPETS)
    for cid in ("L1", "L3", "H2"):
        inner = h.snippet(snip, cid)
        if inner is None:
            errors.append(f"{h.SNIPPETS} has no {cid} snippet")
            continue
        if any(h.is_control(n) for n in h.content_nodes(h.parse(inner))):
            errors.append(f"{h.SNIPPETS}: the {cid} snippet (navigation rows) holds a copy control")
        st = h.Step(js)
        if st.found:
            errors += h.nav_faults(inner, st, f"{h.SNIPPETS} {cid} snippet")
    row = h.k1_row(h.read(root, h.DESIGN))
    ok = False
    for s in h.sentences(row):
        if NEG.search(s) and h.mentions(s, "H2", ["edition row"]) \
                and h.mentions(s, "L1", ["competitors table", "hub"]) \
                and h.mentions(s, "L3", ["stories table"]):
            ok = True
            break
    if not ok:
        errors.append(f"{h.DESIGN}: the K1 row does not say, in one sentence, that navigation rows "
                      "(H2 edition rows, L1 competitors hub, L3 stories table) carry no copy icon")
    return list(dict.fromkeys(errors))


if __name__ == "__main__":
    h.main(run)
