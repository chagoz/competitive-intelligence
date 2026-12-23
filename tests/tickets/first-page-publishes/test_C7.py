"""C7: every part of a profile, old form included, is drawn with its named
component: Where we win and Do not fight here as their callouts, claims and
evidence as the kit table, section titles as grey caps without emoji.

On 15 Dec a run drew a profile still in the old form with h2 headings holding
their emoji ("🧭 At a glance"), Where we win and Do not fight here as
<div class="pa"><p class="pi">🏆</p>..., and the claims and evidence tables
as tables of its own. The method names C2 and C3 for the callouts, but its
Claude Artifact column draws a section heading as a bare <h2>, says nothing
of the emoji, and maps no claims or evidence table, old or new, to the kit
table.

Where the method is read: the Claude Artifact column of every row of the
Elements by read layer table in templates/read-layer-adapters.md, each of
its sentences read with the row's element name before it; every other
paragraph of that file; and every paragraph and table row of
docs/design-system.md. A sentence ends as in criteria.md (Reading chosen).

Asserts, each in one sentence (case ignored):
 1. Where we win is drawn as a component named by its id (C<n>), and that id
    is Where we win in docs/design-system.md.
 2. Do not fight here likewise, its id being Do not fight here.
 3. An old-form claims table (old form, old-form, older form, or old claims
    or old tables) is drawn as the claims table: L5 or its class clm.
 4. An evidence table is drawn as the claims table: L5 or clm.
 5. A section title or heading is drawn as the eyebrow, with no emoji (a
    negation: no, not, never, without, drop, dropped, drops, removed,
    stripped).
 6. An old-form heading (old form and heading or section title, or an
    example such as At a glance) is drawn as the eyebrow or loses its emoji.
 7. Every component id the sentences of 1 to 6 name (C2, L5, T1 and the
    like) is a row of docs/design-system.md section 4.
Parts 1, 2 and 7 hold on main; they are a guard folded into C7.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

DESIGN = "docs/design-system.md"
OLD = r"\bold[- ]form\b|\bolder form\b|\bold (claims|evidence|tables?|headings?|profiles?)\b"
KIT_TABLE = r"\bL5\b|\bclm\b"
ID = r"\b([FTICLOKH]\d{1,2})\b"
NEG = r"\b(no|not|never|without|drops?|dropped|removed?|strip(ped|s)?)\b"


def adapter_sentences(root):
    text = h.read(root, h.ADAPTERS)
    out = []
    cols = None
    for line in text.splitlines():
        if not line.startswith("|"):
            cols = None if not line.strip() else cols
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cols is None:
            cols = cells
            continue
        if set("".join(cells)) <= set("-: "):
            continue
        if "Claude Artifact" in cols and len(cells) == len(cols):
            cell = cells[cols.index("Claude Artifact")]
            out += [f"{cells[0]}: {s}" for s in h.sentences(h.norm(cell))]
    for p in h.paragraphs(text):
        if not p.startswith("|"):
            out += h.sentences(p)
    return out


def design_sentences(root):
    out = []
    for p in h.paragraphs(h.read(root, DESIGN)):
        out += h.sentences(p)
    return out


def components(root):
    """Section 4 of docs/design-system.md: component id -> component name."""
    text = h.read(root, DESIGN)
    m = re.search(r"^## 4\..*?(?=^## 5\.|\Z)", text, re.M | re.S)
    out = {}
    for line in (m.group(0) if m else "").splitlines():
        r = re.match(r"^\|\s*([A-Z]\d{1,2})\s*\|\s*([^|]+?)\s*\|", line)
        if r:
            out[r.group(1)] = r.group(2)
    return out


def find(sents, *patterns):
    for s in sents:
        if all(re.search(p, s, re.I) for p in patterns):
            return s
    return None


def test(root):
    errors = []
    comp = components(root)
    if not comp:
        raise h.Fail(f"{DESIGN} has no component table in section 4")
    sents = adapter_sentences(root) + design_sentences(root)
    named = []

    for label, words in (("Where we win", r"where we win"), ("Do not fight here", r"do not fight here")):
        hit = None
        for s in sents:
            if re.search(words, s, re.I):
                ids = [i for i in re.findall(ID, s) if re.search(words, comp.get(i, ""), re.I)]
                if ids:
                    hit = (s, ids)
                    break
        if not hit:
            errors.append(f"no sentence draws {label} as the component of that name in {DESIGN} (its id, as C2 or C3)")
        else:
            named.append(hit[0])

    checks = [
        ((r"\bclaims?\b", r"\btables?\b", KIT_TABLE, OLD),
         "an old-form claims table is drawn as the kit's claims table (L5, class clm)"),
        ((r"\bevidence\b", r"\btables?\b", KIT_TABLE),
         "an evidence table is drawn as the kit's claims table (L5, class clm)"),
        ((r"\b(section (titles?|headings?)|headings?)\b", r"\beyebrows?\b", r"\bemoji", NEG),
         "a section title is drawn as the eyebrow (grey caps), with no emoji"),
        ((OLD, r"\b(headings?|section titles?)\b|at a glance", r"\beyebrows?\b|\bemoji"),
         "an old-form section heading (such as 🧭 At a glance) is drawn the same way, as the eyebrow with no emoji"),
    ]
    for pats, what in checks:
        s = find(sents, *pats)
        if not s:
            errors.append(f"no sentence of {h.ADAPTERS} (Claude Artifact) or {DESIGN} says {what}")
        else:
            named.append(s)

    for s in named:
        for i in re.findall(ID, s):
            if i not in comp:
                errors.append(f"'{i}' is named for a profile part but is not a component of {DESIGN} section 4: {s[:120]}")
    return errors


if __name__ == "__main__":
    h.main(test)
