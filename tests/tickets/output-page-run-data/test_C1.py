"""C1: the adapter's Claude Artifact output page note and operating-rules §11
describe the structure the example page really has.

Read: the adapter note and the §11 block (see harness.py), and
docs/examples/groundline-digest-page.html.
- Hooks: in every code span of the two texts (spans that look like a path,
  holding "/" or ".md", are skipped), each `id="..."` value, each class
  token of `class="..."`, each `data-...` attribute name, and each code span
  that is a CSS selector (`.view`, `#editions`, `[data-kind]`,
  `div.view[data-kind]`). Every hook must exist on the example page: an id
  as an element's id, a class as a class token, a data attribute as an
  attribute name. A value with a placeholder in square brackets, as
  `id="v-[view key]"`, matches when some id on the page fits it. A `#`
  selector naming a view key (week-, flash-, month-) is an address, not a
  hook, and a file name such as `index.html` is not a selector. The two texts together must name at least one hook.
- Insertion point: the sentences of either text that say where the new
  edition goes (they hold "insert", or "add", "put" or "place" with
  "after" or "before"). Their code spans that hold markup (`<`, `id=`,
  `class=`, `data-`) are the anchors. At least one anchor with no
  placeholder must be found exactly once on the page: an HTML comment or
  other text by its literal text (spaces collapsed), a start tag such as
  `<div id="editions">` as an element with that tag and those attributes
  and values.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

ATTR = re.compile(r"""([a-zA-Z][\w:-]*)\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s>"']+))""")
SELECTOR = re.compile(r"^[a-z0-9]*(?:[#.][A-Za-z_][\w-]*|\[data-[\w-]+(?:[~|^$*]?=[^\]]*)?\])+$")
FILE = re.compile(r"^[\w.-]+\.(html?|md|json|py|js|css|txt|sh)$", re.I)
VIEW_KEY = re.compile(r"^(week|flash|month)-", re.I)


def pattern(value):
    """A value with [placeholders] as a regex."""
    parts = re.split(r"\[[^\]]*\]", value)
    return re.compile("^" + ".+".join(re.escape(p) for p in parts) + "$")


def hooks(texts):
    ids, classes, datas = set(), set(), set()
    for t in texts:
        for span in h.code_spans(t):
            if "/" in span.replace("</", "").replace("/>", "") or ".md" in span or FILE.search(span.strip()):
                continue
            for m in ATTR.finditer(span):
                name, val = m.group(1).lower(), next(v for v in m.groups()[1:] if v is not None)
                if name == "id":
                    ids.add(val)
                elif name == "class":
                    classes.update(c for c in val.split() if not c.startswith("["))
                if name.startswith("data-"):
                    datas.add(name)
            for m in re.finditer(r"(?<![\w/.\-])(data-[a-z][a-z0-9-]*)", span):
                datas.add(m.group(1).lower())
            s = span.strip()
            if SELECTOR.match(s):
                for m in re.finditer(r"#([A-Za-z_][\w-]*)", s):
                    if not VIEW_KEY.match(m.group(1)):
                        ids.add(m.group(1))
                for m in re.finditer(r"\.([A-Za-z_][\w-]*)", s):
                    classes.add(m.group(1))
    return ids, classes, datas


INSERT = re.compile(r"\binsert\w*|\b(add|adds|added|put|puts|place|places|placed)\b.*\b(after|before)\b", re.I)
MARKUP = re.compile(r"<|\bid=|\bclass=|\bdata-")


def find_anchor(anchor, raw, doc):
    """How many times the anchor is on the page."""
    a = anchor.strip()
    m = re.fullmatch(r"<([a-zA-Z][\w-]*)((?:\s+[^<>]*?)?)\s*/?>", a)
    if m and not a.startswith("<!--"):
        tag = m.group(1).lower()
        want = {k.lower(): next(v for v in vs if v is not None)
                for k, *vs in ATTR.findall(m.group(2))}
        bare = [w.lower() for w in re.sub(ATTR, "", m.group(2)).split()]
        n = 0
        for e in doc.iter():
            if e.tag != tag:
                continue
            if all(e.attrs.get(k) == v for k, v in want.items()) and all(b in e.attrs for b in bare):
                n += 1
        return n
    return h.norm(raw).count(h.norm(a))


def run(root):
    note = h.adapter_note(root)
    block = h.rules_block(root)
    raw, doc = h.page(root)
    errors = []

    page_ids = {e.attrs.get("id") for e in doc.iter() if e.attrs.get("id")}
    page_classes = {c for e in doc.iter() for c in e.classes()}
    page_datas = {k.lower() for e in doc.iter() for k in e.attrs if k.lower().startswith("data-")}

    ids, classes, datas = hooks([note, block])
    if not (ids or classes or datas):
        errors.append("the adapter note and §11 name no element hook (id, class or data attribute) for a run to find")
    for i in sorted(ids):
        if "[" in i:
            p = pattern(i)
            if not any(p.match(x) for x in page_ids):
                errors.append(f'id="{i}" is named in the adapter note or §11, but no id on {h.PAGE} fits it')
        elif i not in page_ids:
            errors.append(f'id="{i}" is named in the adapter note or §11, but {h.PAGE} has no element with that id')
    for c in sorted(classes):
        if c not in page_classes:
            errors.append(f'class "{c}" is named in the adapter note or §11, but no element on {h.PAGE} has it')
    for d in sorted(datas):
        if d not in page_datas:
            errors.append(f"{d} is named in the adapter note or §11, but no element on {h.PAGE} carries it")

    anchors = []
    for s in h.sentences(note) + h.sentences(block):
        if INSERT.search(s):
            anchors += [a for a in h.code_spans(s) if MARKUP.search(a)]
    literal = [a for a in anchors if not re.search(r"\[[^\]]*\]", a)]
    if not anchors:
        errors.append("neither the adapter note nor §11 names, in code, where a new edition is inserted")
    elif not literal:
        errors.append("the insertion point is named only with placeholders: " + ", ".join(anchors[:4]))
    else:
        counts = {a: find_anchor(a, raw, doc) for a in literal}
        if not any(n == 1 for n in counts.values()):
            errors.append("no insertion point named in the adapter note or §11 is found exactly once on "
                          f"{h.PAGE}: " + "; ".join(f"{a} found {n} time(s)" for a, n in counts.items()))
    return errors


if __name__ == "__main__":
    h.main(run)
