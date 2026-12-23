"""C4: the K1 rule names the block kinds that carry the copy icon and says
the page's script adds it when the page opens.

Asserts:
 1. docs/design-system.md, the K1 row of the Controls table, names each
    kind that carries the control, by its id or its name: I1 (item), C1
    (What's for us, or callout), I6 (follow-up), I7 (watch list), T2
    (lede), L6 (facts), L2 (quiet competitors, or compact rows), L4
    (competitors in a story) and L5 (claims table).
 2. The K1 row says, in one sentence (or table cell), that the page's
    script adds the control when the page opens: the sentence holds
    "script" (or "kit.js") and a form of "open" (open, opens, opening,
    opened) or "load".
 3. The I1 and C1 snippets in templates/page-kit/snippets.html keep their
    stored control: each item and each .cpb callout holds a .cp that
    templates/page-kit/kit.js's copy handler finds as that block.
The I6, I7, T2, L6, L2, L4 and L5 snippets need not carry the control
(kit.js adds it at open); this test neither asks for it nor forbids it.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

KINDS = [
    ("I1", ["item"]),
    ("C1", ["What's for us", "callout"]),
    ("I6", ["follow-up"]),
    ("I7", ["watch list"]),
    ("T2", ["lede"]),
    ("L6", ["facts"]),
    ("L2", ["quiet competitors", "compact row"]),
    ("L4", ["competitors in a story"]),
    ("L5", ["claims table", "claims"]),
]
SCRIPT = re.compile(r"(?i)\bscript\b|kit\.js|kit․js")
OPENS = re.compile(r"(?i)\b(open|opens|opening|opened|load|loads)\b")


def run(root):
    errors = []
    row = h.k1_row(h.read(root, h.DESIGN))
    for cid, names in KINDS:
        if not h.mentions(row, cid, names):
            errors.append(f"{h.DESIGN}: the K1 row does not name {cid} ({names[0]}) among the blocks that carry the copy icon")
    if not any(SCRIPT.search(s) and OPENS.search(s) for s in h.sentences(row)):
        errors.append(f"{h.DESIGN}: the K1 row does not say, in one sentence, that the page's script adds the "
                      "copy icon when the page opens")
    snip = h.read(root, h.SNIPPETS)
    res = h.resolver(root)
    for cid in ("I1", "C1"):
        inner = h.snippet(snip, cid)
        if inner is None:
            errors.append(f"{h.SNIPPETS} has no {cid} snippet")
            continue
        doc = h.parse(inner)
        for b in [n for n in h.content_nodes(doc) if n.tag == "article" or n.has("it") or n.has("cpb")]:
            got = [c for c in b.elements() if h.is_control(c) and res.block(c) is b]
            if len(got) != 1:
                errors.append(f"{h.SNIPPETS}: a block of the {cid} snippet no longer carries one copy control that copies it")
    return errors


if __name__ == "__main__":
    h.main(run)
