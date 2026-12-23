"""Shared helpers for the output-page-run-data ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. Every file is read from <pr_root>; nothing is written.

How the tests find things (stated in criteria.md):
- The adapter note: in templates/read-layer-adapters.md, the paragraph that
  opens with a bold label holding "Claude Artifact" and "output page", up to
  the next paragraph that opens with a bold label, or the next heading.
  Its table and bullets are part of it.
- The §11 block: in rules/operating-rules.md, the paragraph that opens with a
  bold label holding "Adding an edition" and "Claude", up to the next
  paragraph that opens with a bold label, or the next heading. Its steps,
  its correction paragraph and its message are part of it.
- The example page: docs/examples/groundline-digest-page.html, read with
  html.parser into a small tree (comments dropped, entities decoded).
- A view: an element carrying data-view, data-kind, or the class token
  "view". The home is the view carrying data-default, or whose data-view or
  id is "home", "hub" or "v-hub". Edition views are the other views, the
  outermost only (a view inside another view is not counted again).
"""
import json
import os
import re
import sys
from html.parser import HTMLParser

ADAPTER = "templates/read-layer-adapters.md"
RULES = "rules/operating-rules.md"
PAGE = "docs/examples/groundline-digest-page.html"
DIGEST = "docs/examples/groundline-weekly-digest.md"
KIT_JS = "templates/page-kit/kit.js"
KIT_DIR = "templates/page-kit"
PLUGIN = ".claude-plugin/plugin.json"


class Fail(Exception):
    pass


def main(fn):
    if len(sys.argv) != 2:
        print("usage: python3 test_Cn.py <pr_root>")
        sys.exit(1)
    root = os.path.realpath(sys.argv[1])
    try:
        errors = fn(root) or []
    except Fail as e:
        errors = [str(e)]
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        sys.exit(1)
    print("PASS")
    sys.exit(0)


def read(root, relpath):
    path = os.path.join(root, relpath)
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read {relpath}: {e}")


def norm(s):
    return " ".join(s.split())


def plugin_version(root):
    try:
        v = json.loads(read(root, PLUGIN)).get("version")
    except ValueError as e:
        raise Fail(f"{PLUGIN} is not valid JSON: {e}")
    if not v:
        raise Fail(f"{PLUGIN} has no version")
    return v


# ------------------------------------------------------------ markdown blocks

LABEL = re.compile(r"^\*\*([^*]+?)\*\*")
HEADING = re.compile(r"^#{1,6}\s")


def block(text, must, name):
    """Lines from the paragraph opening with a bold label holding every word
    in `must` (case-insensitive), up to the next bold-label paragraph or
    heading."""
    lines = text.splitlines()
    start = None
    for i, l in enumerate(lines):
        m = LABEL.match(l)
        if m and all(w.lower() in m.group(1).lower() for w in must):
            start = i
            break
    if start is None:
        raise Fail(f"cannot find {name}: no paragraph opens with a bold label holding " + " and ".join(repr(w) for w in must))
    out = [lines[start]]
    in_code = False
    for l in lines[start + 1:]:
        if l.strip().startswith("```"):
            in_code = not in_code
        if not in_code and (HEADING.match(l) or re.match(r"^\*\*[^*]+[.:]\*\*", l)):
            break
        out.append(l)
    return "\n".join(out)


def adapter_note(root):
    return block(read(root, ADAPTER), ["Claude Artifact", "output page"],
                 f"the Claude Artifact output page note in {ADAPTER}")


def rules_block(root):
    return block(read(root, RULES), ["Adding an edition", "Claude"],
                 f"'Adding an edition on a Claude Artifact' in {RULES}")


CODE = re.compile(r"`([^`\n]+)`")


def code_spans(text):
    return CODE.findall(text)


def sentences(text):
    """Split into sentences, keeping code spans whole (a period inside a code
    span, as in index.html, does not end a sentence). List items and table
    rows are split apart too."""
    spans = []

    def keep(m):
        spans.append(m.group(0))
        return f"\x00{len(spans) - 1}\x00"

    t = CODE.sub(keep, text)
    parts = []
    for line in t.splitlines():
        parts += re.split(r"(?<=[.!?])\s+(?=[A-Z0-9\x00\[`(\"'*])", line)
    out = []
    for p in parts:
        p = re.sub(r"\x00(\d+)\x00", lambda m: spans[int(m.group(1))], p).strip()
        if p:
            out.append(p)
    return out


def units(text):
    """Paragraphs, plus each line on its own (table rows, list items)."""
    paras = [p for p in re.split(r"\n\s*\n", text) if p.strip()]
    out = list(paras)
    for p in paras:
        out += [l for l in p.splitlines() if l.strip()]
    return out


NEG = re.compile(r"\b(no|not|never|nothing|none|without|untouched|unchanged)\b|n't\b", re.I)


# ----------------------------------------------------------------- html tree

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param",
        "source", "track", "wbr"}


class Node:
    def __init__(self, tag, attrs, parent):
        self.tag = tag
        self.attrs = attrs
        self.parent = parent
        self.children = []

    def classes(self):
        return (self.attrs.get("class") or "").split()

    def iter(self):
        yield self
        for c in self.children:
            if isinstance(c, Node):
                yield from c.iter()

    def text(self, skip=("script", "style"), sep=" "):
        """Text of the node. Child elements are joined with `sep`, so two
        blocks never run their words together; norm() collapses the spaces."""
        out = []
        for c in self.children:
            if isinstance(c, Node):
                if c.tag not in skip:
                    out.append(sep + c.text(skip, sep) + sep)
            else:
                out.append(c)
        return "".join(out)

    def ancestors(self):
        p = self.parent
        while p is not None:
            yield p
            p = p.parent


class Builder(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", {}, None)
        self.cur = self.root

    def handle_starttag(self, tag, attrs):
        n = Node(tag, {k: (v if v is not None else "") for k, v in attrs}, self.cur)
        self.cur.children.append(n)
        if tag not in VOID:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        n = Node(tag, {k: (v if v is not None else "") for k, v in attrs}, self.cur)
        self.cur.children.append(n)

    def handle_endtag(self, tag):
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is not None and n.parent is not None:
            self.cur = n.parent

    def handle_data(self, data):
        self.cur.children.append(data)


def parse(html):
    b = Builder()
    b.feed(html)
    b.close()
    return b.root


def page(root):
    raw = read(root, PAGE)
    return raw, parse(raw)


HOME_KEYS = {"home", "hub", "v-hub"}


def is_view(n):
    return "data-view" in n.attrs or "data-kind" in n.attrs or "view" in n.classes()


def is_home(n):
    return ("data-default" in n.attrs or (n.attrs.get("data-view") or "").lower() in HOME_KEYS
            or (n.attrs.get("id") or "").lower() in HOME_KEYS)


def views(doc):
    return [n for n in doc.iter() if n.tag != "#root" and is_view(n)]


def home_views(doc):
    return [n for n in views(doc) if is_home(n)]


def edition_views(doc):
    cands = [n for n in views(doc) if not is_home(n)]
    s = set(map(id, cands))
    return [n for n in cands if not any(id(a) in s for a in n.ancestors())]


def scripts(doc):
    return "\n".join(n.text(skip=(), sep="") for n in doc.iter() if n.tag == "script")


def page_text(n):
    return norm(n.text())


# --------------------------------------------------------------- stored digest

def digest_title(root):
    """The stored digest's title: the `# ` line holding 'Competitive
    Intelligence Digest', else the last `# ` line."""
    text = read(root, DIGEST)
    tops = [l for l in text.splitlines() if re.match(r"^#\s+", l)]
    if not tops:
        raise Fail(f"{DIGEST} has no '# ' title line")
    pick = next((l for l in tops if "Competitive Intelligence Digest" in l), tops[-1])
    return clean_md(re.sub(r"^#\s+", "", pick))


EMOJI = re.compile("[\U0001F000-\U0001FAFF☀-➿⬀-⯿️‍]")


def clean_md(s):
    s = EMOJI.sub("", s)
    s = s.replace("**", "").replace("`", "")
    s = re.sub(r"(?<![A-Za-z0-9])[*_]|[*_](?![A-Za-z0-9])", "", s)
    s = s.strip().rstrip("\\").strip()
    return norm(s)


def is_grey(line):
    s = line.strip().rstrip("\\").strip()
    return bool(re.fullmatch(r"\*(?!\*)[^*].*[^*]\*|_(?!_).+_", s))


def section(text, word):
    """Lines under the `## ` heading whose text holds `word` (lower case), to
    the next level 1 or 2 heading."""
    lines = text.splitlines()
    out, on = [], False
    for l in lines:
        m = re.match(r"^(#{1,6})\s+(.*)$", l)
        if m and len(m.group(1)) <= 2:
            if on:
                break
            on = len(m.group(1)) == 2 and word in m.group(2).lower()
            continue
        if on:
            out.append(l)
    return out
