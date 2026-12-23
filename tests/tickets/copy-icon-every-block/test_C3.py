"""C3: no button shows the word Copy (K1: never a text button), and every
copy control has an aria-label.

Read on every docs/examples/*-page.html and on
templates/page-kit/snippets.html, outside script and style. Visible text is
an element's text with tooltips and menus (.pop) left out; an aria-label is
not visible text.
Asserts:
 1. No <button>, no element with role="button" and no element with
    data-act shows the word "Copy" (any case) as visible text.
 2. Every copy control (.cp) is I1's element: a <button> holding
    <use href="#i-copy">, with a non-empty aria-label and no visible text.
 3. templates/page-kit/kit.js writes no <button> whose text holds "Copy".
 4. The K1 snippet in snippets.html shows the control itself: it holds at
    least one copy control (.cp), and each passes 2. (On main it holds only
    span.cpdemo, a span with no aria-label: a page built from that snippet
    would carry a copy control that is not a button and has no label.)
 5. The controls kit.js adds when the page opens have an aria-label too:
    every class="cp" markup in kit.js's strings carries a non-empty
    aria-label, and the open-time step's control (harness.Step, as in
    test_C1), when kit.js has one, is a button with #i-copy, I1's
    aria-label and no visible text. (Whether the step exists is C1's.)
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

COPY = re.compile(r"(?i)\bcopy\b")


def judge(raw, where):
    errors = []
    doc = h.parse(raw)
    for n in h.content_nodes(doc):
        if n.within(lambda a: a.has("pop")) or n.has("pop"):
            continue
        if n.tag == "button" or (n.attrs.get("role") or "") == "button" or "data-act" in n.attrs:
            t = h.visible_text(n)
            if COPY.search(t):
                errors.append(f"{where}: {n.label()} is a button showing the word Copy (K1: never a text button)")
        if h.is_control(n):
            errors += h.control_faults(n, where)
    return errors


def run(root):
    errors = []
    for rel, raw in h.pages(root):
        errors += judge(raw, rel)
    snip = h.read(root, h.SNIPPETS)
    errors += judge(snip, h.SNIPPETS)
    js = h.read(root, h.KIT_JS)
    for m in re.finditer(r"<button\b[^>]*>(.*?)</button>", js, re.S):
        if COPY.search(re.sub(r"<[^>]*>", " ", m.group(1))):
            errors.append(f"{h.KIT_JS} writes a button showing the word Copy")
    code, masked, lits = h.scan(js)
    for a, b, k, v in lits:
        if k != "str":
            continue
        for m in re.finditer(r"<(\w+)\b[^>]*\bclass\s*=\s*['\"]?cp\b[^>]*>?", v):
            tag = m.group(0)
            al = re.search(r"aria-label\s*=\s*['\"]([^'\"]*)", tag)
            tail = re.search(r"aria-label\s*=\s*['\"]$", tag) or tag.rstrip().endswith("aria-label=")
            if not (al and al.group(1).strip()) and not tail:
                errors.append(f"{h.KIT_JS} writes a copy control (class cp) with no aria-label: {tag[:80]}")
    st = h.Step(js)
    if st.found:
        errors += h.step_control_faults(st, h.i1_label(root), h.KIT_JS)
    k1 = h.snippet(snip, "K1")
    if k1 is None:
        errors.append(f"{h.SNIPPETS} has no K1 snippet")
    else:
        ctrls = [n for n in h.content_nodes(h.parse(k1)) if h.is_control(n)]
        if not ctrls:
            errors.append(f"{h.SNIPPETS}: the K1 snippet holds no copy control (.cp): it shows a demo span, "
                          "not I1's button with its aria-label")
        for c in ctrls:
            errors += h.control_faults(c, f"{h.SNIPPETS} K1 snippet")
    return errors


if __name__ == "__main__":
    h.main(run)
