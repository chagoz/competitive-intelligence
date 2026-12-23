"""C1: kit.js adds I1's copy control, when the page opens, to every content
block of the kinds this ticket names, and the control copies that block's
text. The stored markup does not change.

Why at open: a run only inserts the new edition and never rewrites a
published page's styles or script (operating-rules section 11). A control
stored in the markup would show unstyled on a page published with an older
kit; added by kit.js, it shows only where the page's own script and styles
know it.

Blocks (harness.content_blocks): follow-up rows (.fr), watch list rows
(.wr), ledes (.lede0) of views without data-default, facts rows (each dt of
a dl.facts with the dd that follow it), body rows of content tables
(table.tb that is neither .hub nor .sty). Tooltips (.pop) left out.

kit.js is read statically, the way stored-content-checks test_C8 reads it
(harness.Step): the open-time step is a top-level statement that runs at
open and, outside event callbacks, holds the control's markup (class cp,
#i-copy) and inserts it. Its targets are the selectors it passes to
querySelectorAll or querySelector; its closest(...) and matches(...) tests
exclude (if(...) return, or under a !) or require; :not(...) is read.
Asserts:
 1. templates/page-kit/kit.js has that step; the control it adds is I1's:
    a <button> of class cp with #i-copy and the aria-label of the I1
    snippet's control, no visible text; it skips an element that already
    holds a .cp (no duplicates: a selector ending in .cp in the step).
 2. On each docs/examples/*-page.html: the step selects exactly one element
    in each block (the block, or one element inside it; for a facts row its
    dt or its dd). A control placed there is found by kit.js's copy handler
    (harness.Resolver) as that block; for a facts row, as an element holding
    the dt and its dd and no other dt, or the handler reads the dt or dd's
    sibling and names dt, dd or facts, so it copies the label and the value.
 3. The page's styles show the added control on hover and on focus: a rule
    with .cp whose part before :hover (and :focus-within or :focus) matches
    the block or the element holding the control (for a facts row, a part
    naming .facts also counts), setting opacity 1.
 4. Stored markup unchanged: no block of those kinds holds a stored .cp on
    any example page; each example page's script carries kit.js as it is.
 5. Items keep their stored control: a .cp directly in an item (article or
    .it) still copies its item.
Self-check first: this reading passes fixtures/open-page.html with
fixtures/open-kit.js.txt, fails it with fixtures/main-kit.js.txt (no step),
and fails fixtures/built-page.html (controls stored in the markup).
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def judge(raw, js, where, label="Copy"):
    st = h.Step(js)
    if not st.found:
        return [f"{where}: {h.KIT_JS} has no open-time step adding the copy control: {st.why}"] + \
            h.stored_faults(h.parse(raw), where)
    res = h.Resolver(js)
    faults = h.step_control_faults(st, label, h.KIT_JS)
    if not st.dup_guard:
        faults.append(f"{h.KIT_JS}: the open-time step does not skip an element that already holds a .cp "
                      "(no selector ending in .cp in the step), so a stored control would get a twin")
    faults += h.simulate_faults(raw, st, res, js, where, label)
    doc = h.parse(raw)
    faults += h.stored_faults(doc, where)
    for it in [n for n in h.content_nodes(doc) if n.tag == "article" or n.has("it")]:
        for c in [x for x in it.elements() if h.is_control(x)]:
            if res.block(c) is not it:
                faults.append(f"{where}: the copy control of item '{it.text()[:50]}' no longer copies its item")
    return faults


def self_check():
    out = []
    page, opn, main = h.fixture("open-page.html"), h.fixture("open-kit.js.txt"), h.fixture("main-kit.js.txt")
    good = judge(page, opn, "fixtures/open-page.html")
    if good:
        out.append("test self-check: this test's reading fails its own open-time fixture: " + "; ".join(good[:3]))
    if not judge(page, main, "fixtures/open-page.html"):
        out.append("test self-check: this test's reading passes main's kit.js, which adds nothing at open")
    if not judge(h.fixture("built-page.html"), opn, "fixtures/built-page.html"):
        out.append("test self-check: this test's reading passes a page with controls stored in the markup")
    return out


def run(root):
    errors = self_check()
    js = h.read(root, h.KIT_JS)
    label = h.i1_label(root)
    first = True
    for rel, raw in h.pages(root):
        f = judge(raw, js, rel, label)
        if not first:
            f = [x for x in f if not x.startswith(h.KIT_JS)]
        first = False
        errors += f
        if js.strip() not in h.page_script(raw):
            errors.append(f"{rel}: its script does not carry {h.KIT_JS} as it is")
    return list(dict.fromkeys(errors))


if __name__ == "__main__":
    h.main(run)
