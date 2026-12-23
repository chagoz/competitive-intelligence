"""C5: facts rows (L6) keep their stored form and get the copy control when
the page opens: the locked test tests/tickets/page-block-forms/test_C5.py
(Theme Watch: an L6 facts row is a dt directly inside dl.facts, with its
dd) still passes, and kit.js, not the stored markup, gives each facts row
its copy control.

Why both in one criterion: the copy control on a facts row is added by
kit.js when the page opens, so the stored facts markup keeps its dt and dd
directly in dl.facts (the first build wrapped the dt in a div and broke the
locked test). The locked test alone passes before the build; the facts rows
getting their control at open is what this ticket delivers.
Asserts:
 1. The copy of tests/tickets/page-block-forms/test_C5.py that sits beside
    this folder in the tests checkout (not <pr_root>'s, so a build cannot
    change what judges it), run as `python3 -I -B test_C5.py <pr_root>`,
    exits 0.
 2. On each docs/examples/*-page.html: every dt of a dl.facts sits directly
    in it, no facts row (a dt and the dd that follow it) holds a stored
    .cp, and templates/page-kit/kit.js's open-time step (harness.Step)
    selects exactly one element of each facts row, its dt or a dd. A
    control placed there is found by kit.js's copy handler
    (harness.Resolver) as an element holding that dt and its dd and no
    other dt, or the handler reads the sibling and names dt, dd or facts,
    so it copies the row's label and value.
 3. At least one example page holds a facts row (the Theme Watch one).
Exit 0 pass, 1 fail.
"""
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

LOCKED = os.path.join(os.path.dirname(h.HERE), "page-block-forms", "test_C5.py")


def locked(root):
    if not os.path.isfile(LOCKED):
        raise h.Fail(f"cannot find the locked test {LOCKED}")
    try:
        p = subprocess.run([sys.executable, "-I", "-B", LOCKED, root], capture_output=True, text=True, timeout=300)
    except subprocess.TimeoutExpired:
        return ["tests/tickets/page-block-forms/test_C5.py did not finish in 300 s"]
    if p.returncode != 0:
        out = (p.stdout + p.stderr).strip().splitlines()
        return ["tests/tickets/page-block-forms/test_C5.py fails on this build:"] + out[:20]
    return []


def facts_faults(root):
    errors = []
    js = h.read(root, h.KIT_JS)
    st = h.Step(js)
    res = h.Resolver(js)
    pairs = h.handler_pairs_facts(js)
    if not st.found:
        errors.append(f"{h.KIT_JS} has no open-time step adding the copy control to facts rows: {st.why}")
    seen = 0
    for rel, raw in h.pages(root):
        doc = h.parse(raw)
        for dl in [n for n in h.content_nodes(doc) if n.tag == "dl" and n.has("facts")]:
            if dl.within(lambda a: a.has("pop")):
                continue
            for dt, dds in h.facts_rows(dl):
                seen += 1
                b = (dt, dds, dl)
                what = h.describe("facts row (dl.facts)", b)
                if dt.parent is not dl:
                    errors.append(f"{rel}: the dt of {what} is not directly in dl.facts (the stored form changed)")
                if any(h.is_control(x) for x in h.block_nodes(b)):
                    errors.append(f"{rel}: {what} holds a stored copy control (.cp); kit.js adds it when the page opens")
                if not st.found:
                    continue
                cand = [x for x in [dt] + dds if st.selects(x)]
                if not cand:
                    errors.append(f"{rel}: kit.js's open-time step adds no copy control to {what}")
                    continue
                if len(cand) > 1:
                    errors.append(f"{rel}: kit.js's open-time step would add {len(cand)} copy controls to {what}; one")
                got = res.block(h._plant(cand[-1], "Copy"))
                whole = got is not None and any(x is dt for x in got.iter()) and \
                    all(any(y is d for y in got.iter()) for d in dds) and \
                    [x for x in got.iter() if x.tag == "dt"] == [dt]
                if not whole and not (pairs and got in [dt] + dds):
                    errors.append(f"{rel}: the copy control kit.js adds to {what} copies "
                                  f"{('<' + got.tag + '>') if got is not None else 'nothing'}, "
                                  "not the row's label and value")
    if not seen:
        errors.append("no example page holds a facts row (dl.facts with a dt)")
    return errors


def run(root):
    return locked(root) + facts_faults(root)


if __name__ == "__main__":
    h.main(run)
