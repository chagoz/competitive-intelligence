"""C2: the design system, the adapter's Claude Artifact notes and the guide's
"How do I share my page?" say Share and Export are in Claude's ••• menu next
to the page name, and none still describes the old header.

Read: docs/design-system.md, templates/read-layer-adapters.md (its Claude
Artifact notes), docs/using-the-system.md (section "How do I share my
page?").
- A sentence names Claude's menu when it holds "•••" (or "⋯", "three
  dots") and "next to the page name" (or "next to its name", "by the page
  name"); harness.names_claude_menu.
- docs/design-system.md: the F1 Header row (`| F1 |`) holds a sentence that
  names Claude's menu with Share and Export, and names copy link; the
  components table has no O4 row and no row whose Where or Rule names a
  header share button or menu; the "N components" counts in sections 1 and
  4 equal the number of component rows in section 4; the Validated details
  table (section 11) has a row whose Rule names Claude's menu with Share
  and Export.
- templates/read-layer-adapters.md: some sentence of a Claude Artifact note
  names Claude's menu with Share and Export.
- docs/using-the-system.md, "How do I share my page?": a sentence names
  Claude's menu with Share, Share coming after the "•••"; and a sentence of
  the section names Export with "•••" or Claude's menu.
- Old rule (harness.old_rule_faults), in the whole design system, every
  Claude Artifact note and the whole share section: no clause names a share
  menu, send by email, post to Slack, copy the page text, or a download or
  PDF, unless a negation (no, not, never, without, nor, removed...) stands
  within the seven words before it in its clause; a share menu, a download
  or a PDF may also be named in a clause that names Claude's own menu
  (•••, Export).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def rows(text):
    return [l for l in text.splitlines() if l.lstrip().startswith("|")]


def cells(row):
    return [c.strip() for c in row.strip().strip("|").split("|")]


def design(root):
    errors = []
    ds = h.read(root, h.DESIGN)
    f1 = [r for r in rows(ds) if re.match(r"^\|\s*F1\s*\|", r)]
    if len(f1) != 1:
        errors.append(f"{h.DESIGN}: expected one F1 Header row, found {len(f1)}")
    else:
        if not any(h.names_claude_menu(s) for s in h.sentences(f1[0])):
            errors.append(f"{h.DESIGN}: the F1 Header row does not say Share and Export are in Claude's ••• menu "
                          "next to the page name")
        if not re.search(r"\bcopy link\b", f1[0], re.I):
            errors.append(f"{h.DESIGN}: the F1 Header row no longer names copy link")
    comp = h.section_matching(ds, r"^\d+\.\s*Components\b", h.DESIGN)
    crow = [r for r in rows(comp) if re.match(r"^\|\s*[A-Z]\d+\s*\|", r)]
    for r in crow:
        c = cells(r)
        if c[0] == "O4":
            errors.append(f"{h.DESIGN}: the components table still has the O4 row: {r[:120]!r}")
        elif re.search(r"\bheader share\b|\bshare (button|menu)\b", " ".join(c[2:4]), re.I) \
                and not h.DOTS.search(" ".join(c[2:4])):
            errors.append(f"{h.DESIGN}: component {c[0]} still describes a header share button or menu")
    n = len(crow)
    for m in re.finditer(r"\b(\d+) components\b", ds):
        if int(m.group(1)) != n:
            errors.append(f"{h.DESIGN}: says '{m.group(0)}' but section 4 holds {n} component rows")
    try:
        val = h.section_matching(ds, r"^\d+\.\s*Validated details\b", h.DESIGN)
    except h.Fail as e:
        errors.append(str(e))
    else:
        if not any(h.names_claude_menu(" ".join(cells(r)[1:2])) for r in rows(val)):
            errors.append(f"{h.DESIGN}: no Validated details row says Share and Export are in Claude's ••• menu "
                          "next to the page name")
    errors += h.old_rule_faults(ds, h.DESIGN)
    return errors


def adapter(root):
    errors = []
    notes = h.claude_artifact_notes(h.read(root, h.ADAPTER))
    if not notes:
        return [f"{h.ADAPTER}: no Claude Artifact note (a paragraph opening with a bold label holding "
                "\"Claude Artifact\")"]
    if not any(h.names_claude_menu(s) for n in notes for s in h.sentences(n)):
        errors.append(f"{h.ADAPTER}: no Claude Artifact note says Share and Export are in Claude's ••• menu "
                      "next to the page name")
    for n in notes:
        errors += h.old_rule_faults(n, f"{h.ADAPTER} (Claude Artifact note)")
    return errors


def using(root):
    errors = []
    sec = h.section(h.read(root, h.USING), h.SHARE_HEADING, h.USING)
    where = f"{h.USING} \"{h.SHARE_HEADING}\""
    ok = False
    for s in h.sentences(sec):
        if h.names_claude_menu(s, need=("share",)):
            d = h.DOTS.search(s)
            if re.search(r"\bshare\b", s[d.end():], re.I):
                ok = True
    if not ok:
        errors.append(f"{where}: no sentence tells the operator to select ••• next to the page name, then Share")
    if not any(re.search(r"\bexport\b", s, re.I) and (h.DOTS.search(s) or re.search(r"\bmenu\b", s, re.I))
               for s in h.sentences(sec)):
        errors.append(f"{where}: does not say Export (download) is in Claude's ••• menu too")
    errors += h.old_rule_faults(sec, where)
    return errors


def run(root):
    return design(root) + adapter(root) + using(root)


if __name__ == "__main__":
    h.main(run)
