"""C4: the profile Bets reading block is one item (I1) with its tags in the
meta line and What it means for us drawn as the C1 callout with its own
label.

Page: docs/examples/groundline-profiles-page.html. Its profile views are
the views without data-default; a profile view with a Bets reading is one
holding a block titled "Bets reading". Stored source of view <key>:
docs/examples/groundline-profiles/<key>.md.
Asserts:
 1. At least one profile view has a Bets reading block.
 2. In each, the block holds exactly one item (article or class "it") with
    a title (h2 to h5, or class lead), a meta line (.meta) of at least two
    parts (the tags), and inside the item a callout of class fu whose label
    (its first b, strong or class lab element) reads "What it means for us"
    and which holds text beyond its label. The callout comes after the meta
    line.
 3. The stored profile <key>.md exists, has a section headed Bets reading,
    and that section holds "What it means for us", the item's title words
    and each meta part's words.
 4. templates/competitor-profile-template.md, in its Bets reading
    paragraph, names "What it means for us" and the meta line ("meta").
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

BLOCK = "Bets reading"
LABEL = "What it means for us"


def page_part(root):
    errors = []
    raw = h.read(root, h.PROFILES_PAGE)
    doc = h.parse(raw)
    found = 0
    for v in h.views(doc):
        if "data-default" in v.attrs or not v.attrs.get("data-view"):
            continue
        key = v.attrs["data-view"]
        hit = [(t, nodes) for t, nodes in h.blocks(v) if BLOCK.lower() in t.text().lower()]
        if not hit:
            continue
        found += 1
        _, nodes = hit[0]
        items = h.items_in(nodes)
        where = f"{h.PROFILES_PAGE} view {key}"
        if len(items) != 1:
            errors.append(f"{where}: Bets reading holds {len(items)} items; it must hold exactly one")
            if not items:
                continue
        it = items[0]
        title = h.item_title(it)
        if not title:
            errors.append(f"{where}: the Bets reading item has no title")
        metas = [n for n in it.iter() if n.has("meta")]
        parts = h.meta_parts(metas[0]) if metas else []
        if len(parts) < 2:
            errors.append(f"{where}: the Bets reading item has no meta line holding its tags ({len(parts)} parts)")
        fus = [n for n in it.iter() if n.has("fu")]
        fu = None
        for f in fus:
            lab = next((x for x in f.iter() if x is not f and (x.tag in ("b", "strong") or x.has("lab"))), None)
            if lab is not None and lab.text().rstrip(".:") == LABEL:
                fu = (f, lab)
        if fu is None:
            errors.append(f"{where}: the Bets reading item has no callout (.fu) labelled '{LABEL}'"
                          + (f"; found labels {[f.text()[:30] for f in fus]}" if fus else ""))
        else:
            f, lab = fu
            if not h.words(f.text().replace(lab.text(), "", 1)):
                errors.append(f"{where}: the '{LABEL}' callout holds no text")
            if metas and f.start < metas[0].end:
                errors.append(f"{where}: the '{LABEL}' callout comes before the meta line")
        md_rel = f"{h.PROFILES_DIR}/{key}.md"
        if not os.path.isfile(h.path(root, md_rel)):
            errors.append(f"{md_rel} is missing, the stored source of view {key}")
            continue
        sec = h.md_section(h.read(root, md_rel), BLOCK)
        if sec is None:
            errors.append(f"{md_rel} has no section headed {BLOCK}")
            continue
        stored = h.words("\n".join(sec))
        if h.words(LABEL) not in stored:
            errors.append(f"{md_rel}: Bets reading does not store '{LABEL}'")
        if title and h.words(title) not in stored:
            errors.append(f"{md_rel}: Bets reading does not store the title '{title}'")
        for _, t in parts:
            if h.words(t) not in stored:
                errors.append(f"{md_rel}: Bets reading does not store the tag '{t}'")
    if not found:
        errors.append(f"{h.PROFILES_PAGE}: no profile view has a Bets reading block")
    return errors


def template_part(root):
    tpl = h.read(root, "templates/competitor-profile-template.md")
    paras = [p for p in re.split(r"\n\s*\n", tpl) if re.match(r"\*\*Bets reading", p.strip())]
    if not any(LABEL.lower() in p.lower() and re.search(r"\bmeta\b", p, re.I) for p in paras):
        return ["templates/competitor-profile-template.md: the Bets reading paragraph does not name "
                f"'{LABEL}' and the meta line"]
    return []


def run(root):
    errors = []
    try:
        errors += page_part(root)
    except h.Fail as e:
        errors.append(str(e))
    errors += template_part(root)
    return errors


if __name__ == "__main__":
    h.main(run)
