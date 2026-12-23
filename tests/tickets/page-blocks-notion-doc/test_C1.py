"""C1: each of the five blocks has a Notion form and a Claude doc form,
written in the read layer guide (templates/read-layer-adapters.md), built
only from pieces already in that guide.

Read from <pr_root>: the guide's elements table, the one whose header row
names Element, Claude Doc and Notion (columns found by their titles, in any
order).

A block's rows are the table rows whose Element cell names the block (What
users actually say or What users say, Stories that built, Who owns whom,
Theme Watch, Bets reading; any case). One row may cover several blocks, or
each block may have its own.

A block's form on a layer, in one of its rows:
- the layer's cell, when that cell names no block; or, when it names
  blocks, the part of the cell from this block's name up to the next block
  name;
- a Notion cell opening "As Claude Doc", or a Claude Doc cell opening "As
  Notion", takes the other layer's form for that block, plus its own words.

Checks, for each block and each of Notion and Claude Doc, at least one of
the block's rows gives a form that:
 1. says more than "as stored": with the block's name taken out, it does
    not open with As stored, As File, Not drawn or Not built yet;
 2. names at least one piece of the guide: a name standing as the Element
    of another row of the table (its words before any "(" or ",", or their
    first two words, or its first and last word, plural allowed), the five
    blocks' rows and the generic Link and Divider rows left out; and names
    the piece the mapping gives that block: a table for Stories that built,
    a title-pair for Who owns whom (named, or as a bold part then a line
    break or <br>), an item for the other
    three (any wording that holds the word);
 3. adds no new design: no color="..." value and no #hex colour that the
    guide's other rows do not already write, on that layer; no callout or
    span tag on a layer whose other rows write none; no other tag that is
    neither a structural tag of a piece the guide holds (br, p, table, tr,
    td, th, thead, tbody, toggle, details, summary, blockquote, strong, b,
    em, i, a, hr, ol, ul, li) nor already written on that layer. Words a
    form takes from the other layer ("Same", "As Notion") are checked on
    the layer that wrote them;
 4. keeps the agreed shape: What users actually say names a quote; Bets
    reading names a callout or a one-cell table.
Inheriting: a layer's form for a block that opens (after the block's name)
with "As Claude Doc", "As Notion", "Same as Claude Doc", "Same as Notion"
or plain "Same" takes the other layer's form for that block, plus its own
words ("Same, note in italic").
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

LAYERS = ("Notion", "Claude Doc")
SHAPE = {
    "What users actually say": [("an item", r"\bitems?\b"), ("a quote", r"\bquote")],
    "Stories that built": [("a table", r"\btables?\b")],
    "Who owns whom": [("a title-pair", r"\btitle[- ]?pairs?\b|\bbold\b.*(?:line break|<br>)")],
    "Theme Watch": [("an item", r"\bitems?\b")],
    "Bets reading": [("an item", r"\bitems?\b"), ("a callout", r"callout|one-cell table")],
}
# Rows of the guide too generic to count as the piece a form is built from.
GENERIC = {"link", "divider"}
# Structural tags of pieces the guide already holds (table, title-pair, quote
# block, toggle, link and so on): allowed on both layers.
STRUCTURAL = {"br", "p", "table", "tr", "td", "th", "thead", "tbody", "toggle", "details", "summary",
              "blockquote", "strong", "b", "em", "i", "a", "hr", "ol", "ul", "li"}
INHERIT = r"^[\s:;,.\-]*(?:same\s+as|as|same)\s+(claude doc|notion)\b|^[\s:;,.\-]*same\b"


def elements_table(text):
    for head, rows in h.tables(text):
        low = [c.strip().lower() for c in head]
        if "element" in low and "notion" in low and "claude doc" in low:
            return low, rows
    raise h.Fail(f"{h.ADAPTERS}: no table whose header names Element, Claude Doc and Notion")


def named(text):
    """The five blocks a text names, with where each name starts, in order."""
    hits = []
    for name, pat in h.BLOCKS:
        for m in re.finditer(pat, text, re.I):
            hits.append((m.start(), m.end(), name))
    return sorted(hits)


def segment(cell, block):
    hits = named(cell)
    if not hits:
        return cell
    mine = [x for x in hits if x[2] == block]
    if not mine:
        return None
    parts = []
    for s, e, _ in mine:
        nxt = [x[0] for x in hits if x[0] > s and x[2] != block]
        parts.append(cell[s:min(nxt) if nxt else len(cell)])
    return " ".join(parts)


def strip_name(text, block):
    """The text with the block's name taken from its start."""
    pat = next(p for n, p in h.BLOCKS if n == block)
    m = re.match(r"\s*(?:[^\w\s]+\s*)*(?:(?:flash|monthly|profile)\s*:?\s*)?" + pat + r"(?:\s*\([^)]*\))?", text, re.I)
    return text[m.end():] if m else text


def form(row, col, block, other_col, depth=0):
    """(the whole form, the words this layer wrote itself), or None."""
    cell = row[col] if col < len(row) else ""
    # The whole cell opens with an inherit ("As Claude Doc" before any block name).
    m = re.match(INHERIT, cell, re.I)
    if m and depth == 0:
        base = form(row, other_col, block, col, depth + 1)
        rest = segment(cell[m.end():], block)
        if base is None and rest is None:
            return None
        return ((base[0] if base else "") + " " + (rest or "")).strip(), (rest or "")
    seg = segment(cell, block)
    if seg is None:
        return None
    # This block's part opens with an inherit ("Same, note in italic").
    after = strip_name(seg, block)
    m = re.match(INHERIT, after, re.I)
    if m and depth == 0:
        base = form(row, other_col, block, col, depth + 1)
        own = after[m.end():]
        return ((base[0] if base else "") + " " + own).strip(), own
    return seg, seg


def piece_names(rows, ecol):
    names = set()
    for r in rows:
        el = r[ecol] if ecol < len(r) else ""
        if named(el):
            continue
        base = re.split(r"\s*[(,]", el.strip(), maxsplit=1)[0].strip().strip("*`").lower()
        if not base or base in GENERIC:
            continue
        names.add(base)
        w = base.split()
        if len(w) > 2:
            names.add(" ".join(w[:2]))
            names.add(w[0] + " " + w[-1])
    return names


def run(root):
    text = h.read(root, h.ADAPTERS)
    head, rows = elements_table(text)
    ecol = head.index("element")
    cols = {"Notion": head.index("notion"), "Claude Doc": head.index("claude doc")}
    others = [r for r in rows if not named(r[ecol] if ecol < len(r) else "")]
    pieces = piece_names(rows, ecol)
    known = {}
    for layer, c in cols.items():
        cells = " ".join(r[c] for r in others if c < len(r))
        known[layer] = {
            "tags": {t.lower() for t in re.findall(r"<\s*/?\s*([A-Za-z][\w-]*)", cells)},
            "colors": {v.lower() for v in re.findall(r'color\s*=\s*"([^"]*)"', cells)},
            "hex": {x.lower() for x in re.findall(r"#[0-9a-fA-F]{6}\b", cells)},
        }

    errors = []
    for block, _ in h.BLOCKS:
        brows = [r for r in rows if any(n == block for _, _, n in named(r[ecol] if ecol < len(r) else ""))]
        if not brows:
            errors.append(f"{block}: no row of the elements table names it")
            continue
        for layer in LAYERS:
            col, other = cols[layer], cols["Claude Doc" if layer == "Notion" else "Notion"]
            why = []
            ok = False
            for r in brows:
                got = form(r, col, block, other)
                if got is None:
                    why.append("its row's cell names other blocks, not this one")
                    continue
                f, own = " ".join(got[0].split()), got[1]
                rest = re.sub(next(p for n, p in h.BLOCKS if n == block), " ", f, flags=re.I)
                rest = re.sub(r"^[\s:;,.\-]*(?:as\s+)?", "", rest, flags=re.I)
                if not rest or re.match(r"(?i)(stored|file\b|not drawn|not built)", rest):
                    why.append(f"'{f[:60]}' gives no form of its own (as stored)")
                    continue
                low = f.lower()
                if not any(re.search(r"(?<![\w-])" + re.escape(p) + r"s?(?![\w-])", low) for p in pieces):
                    why.append(f"'{f[:60]}' names no piece the guide already has")
                    continue
                tags = {t.lower() for t in re.findall(r"<\s*/?\s*([A-Za-z][\w-]*)", own)}
                colors = {v.lower() for v in re.findall(r'color\s*=\s*"([^"]*)"', own)}
                hx = {x.lower() for x in re.findall(r"#[0-9a-fA-F]{6}\b", own)}
                new = sorted((tags - known[layer]["tags"] - STRUCTURAL) | (colors - known[layer]["colors"])
                             | (hx - known[layer]["hex"]))
                if new:
                    why.append(f"'{f[:60]}' adds design no other row of the guide uses on {layer}: {', '.join(new)}")
                    continue
                miss = [label for label, p in SHAPE.get(block, []) if not re.search(p, f, re.I)]
                if miss:
                    why.append(f"'{f[:60]}' does not name {' or '.join(miss)}")
                    continue
                ok = True
                break
            if not ok:
                errors.append(f"{block} on {layer}: no form in the guide ({'; '.join(why) or 'no row'})")
    return errors


if __name__ == "__main__":
    h.main(run)
