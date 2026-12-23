"""Shared helpers for the copy-icon-every-block ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. Files are read from <pr_root>; fixtures are read from
fixtures/ beside the tests, never from <pr_root>.

How the tests find things (stated in criteria.md, Reading chosen):
- The example pages: docs/examples/*-page.html. The kit: templates/page-kit/
  snippets.html, kit.js. The rule: docs/design-system.md, the K1 row.
- The stored markup does not change: kit.js adds the copy control when the
  page opens (Step, read statically the way stored-content-checks test_C8
  reads kit.js), and simulate_faults places it where the step's selectors
  point, on the parsed page.
- The copy control is the element I1's snippet uses: a <button> of class cp
  holding <use href="#i-copy">, with I1's aria-label.
- The block a control copies is found the way kit.js's copy handler finds it
  (Resolver): the nearest ancestor that a closest('...') selector named in
  the handler matches; else, when the handler reads parentElement, the
  control's parent element. A facts row may also be copied by a handler
  that reads the dt or dd's sibling.
- Content blocks of the kinds this ticket adds: follow-up rows (.fr), watch
  list rows (.wr), ledes (.lede0) of views without data-default, facts rows
  (one dt of a dl.facts with the dd that follow it), and body rows of a
  content table (table.tb that is neither .hub nor .sty).
- Navigation rows: body rows of table.tb.hub and table.tb.sty (kit.js opens
  the row as a whole) and the H2 edition rows (a.er, in .eds).
"""
import glob
import html as htmlmod
import os
import re
import sys
from html.parser import HTMLParser

DESIGN = "docs/design-system.md"
SNIPPETS = "templates/page-kit/snippets.html"
KIT_JS = "templates/page-kit/kit.js"
KIT_CSS = "templates/page-kit/kit.css"
PAGES_GLOB = "docs/examples/*-page.html"
HERE = os.path.dirname(os.path.abspath(__file__))
FIXTURES = os.path.join(HERE, "fixtures")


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
        shown = errors[:60]
        more = len(errors) - len(shown)
        print("FAIL\n- " + "\n- ".join(shown) + (f"\n- ... and {more} more" if more > 0 else ""))
        sys.exit(1)
    print("PASS")
    sys.exit(0)


def read(root, rel):
    try:
        with open(os.path.join(root, rel), encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read {rel}: {e}")


def read_abs(p):
    try:
        with open(p, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read {p}: {e}")


def pages(root):
    found = sorted(glob.glob(os.path.join(root, PAGES_GLOB)))
    if len(found) < 5:
        raise Fail(f"expected the five example pages {PAGES_GLOB}, found {len(found)}")
    return [(os.path.relpath(p, root), read_abs(p)) for p in found]


def norm(s):
    return " ".join(s.split())


# ----------------------------------------------------------------- html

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

    def has(self, cls):
        return cls in self.classes()

    def iter(self):
        yield self
        for c in self.children:
            if isinstance(c, Node):
                yield from c.iter()

    def elements(self):
        return [c for c in self.children if isinstance(c, Node)]

    def text(self, skip=None):
        out = []
        for c in self.children:
            if isinstance(c, Node):
                if c.tag in ("script", "style", "svg"):
                    continue
                if skip and skip(c):
                    continue
                out.append(" " + c.text(skip) + " ")
            else:
                out.append(c)
        return norm("".join(out))

    def ancestors(self):
        p = self.parent
        while p is not None:
            yield p
            p = p.parent

    def within(self, test):
        return any(test(a) for a in self.ancestors())

    def uses(self, icon):
        for n in self.iter():
            if n.tag == "use" and any((n.attrs.get(k) or "").endswith("#" + icon)
                                      for k in ("href", "xlink:href")):
                return True
        return False

    def label(self):
        return f"<{self.tag}{'.' + '.'.join(self.classes()) if self.classes() else ''}> '{self.text()[:50]}'"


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
        self.cur.children.append(Node(tag, {k: (v if v is not None else "") for k, v in attrs}, self.cur))

    def handle_endtag(self, tag):
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is None or n.parent is None:
            return
        self.cur = n.parent

    def handle_data(self, data):
        self.cur.children.append(data)


def parse(raw):
    b = Builder()
    b.feed(raw)
    b.close()
    return b.root


def body_of(doc):
    return next((n for n in doc.iter() if n.tag == "body"), doc)


def content_nodes(doc):
    """Every element outside script and style."""
    return [n for n in doc.iter() if n.tag != "#root"
            and n.tag not in ("script", "style") and not n.within(lambda a: a.tag in ("script", "style"))]


def style_text(raw):
    return "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", raw, re.S | re.I))


def view_of(n):
    return next((a for a in n.ancestors() if "data-view" in a.attrs), None)


# ------------------------------------------------------------- selectors

_COMPOUND = re.compile(r"^(\*|[a-zA-Z][\w-]*)?((?:[.#][\w-]+|\[[^\]]*\]|::?[\w-]+(?:\([^)]*\))?)*)$")


def _parse_compound(c):
    m = _COMPOUND.match(c)
    if not m:
        return None
    tag = m.group(1)
    rest = m.group(2) or ""
    nots = []
    for m in re.finditer(r":not\(([^)]*)\)", rest):
        nots += split_list(m.group(1))
    rest_np = re.sub(r"::?[\w-]+(?:\([^)]*\))?", "", rest)  # other pseudo classes ignored
    classes = re.findall(r"\.([\w-]+)", rest_np)
    ids = re.findall(r"#([\w-]+)", rest_np)
    attrs = []
    for a in re.findall(r"\[([^\]]*)\]", rest_np):
        m2 = re.match(r"\s*([\w:-]+)\s*(?:([~|^$*]?=)\s*['\"]?([^'\"\]]*)['\"]?)?\s*$", a)
        if m2:
            attrs.append((m2.group(1), m2.group(2), m2.group(3)))
    neg = [p for p in (_parse_compound(x) for x in nots) if p is not None]
    pos = re.findall(r":(first-child|last-child|only-child)\b", rest)
    return (None if tag in (None, "*") else tag.lower(), classes, ids, attrs, neg, pos)


def _match_compound(comp, n):
    if n is None or n.tag == "#root":
        return False
    tag, classes, ids, attrs, neg, pos = comp
    if any(_match_compound(c, n) for c in neg):
        return False
    if pos and n.parent is not None:
        sib = n.parent.elements()
        if ("first-child" in pos or "only-child" in pos) and sib[0] is not n:
            return False
        if ("last-child" in pos or "only-child" in pos) and sib[-1] is not n:
            return False
    if tag and n.tag != tag:
        return False
    if any(not n.has(c) for c in classes):
        return False
    if any(n.attrs.get("id") != i for i in ids):
        return False
    for name, op, val in attrs:
        if name not in n.attrs:
            return False
        v = n.attrs.get(name) or ""
        if op == "=" and v != val:
            return False
        if op == "~=" and val not in v.split():
            return False
        if op == "^=" and not v.startswith(val):
            return False
        if op == "$=" and not v.endswith(val):
            return False
        if op == "*=" and val not in v:
            return False
    return True


def _split_selector(sel):
    sel = re.sub(r"\(([^)]*)\)", lambda m: "(" + re.sub(r"\s+", "", m.group(1)) + ")", sel.strip())
    sel = re.sub(r"\s*>\s*", " > ", sel)
    toks = sel.split()
    parts = []  # [(combinator before, compound)]
    comb = None
    for t in toks:
        if t in (">", "+", "~"):
            comb = t
            continue
        parts.append((comb or " ", t))
        comb = None
    return parts


def matches(sel, n):
    """True when CSS selector sel (one selector, no commas) matches node n.
    Supports tag, class, id, attribute, descendant and child combinators,
    :not(...), :first-child, :last-child and :only-child; other pseudo
    classes are ignored."""
    parts = _split_selector(sel)
    if not parts:
        return False
    comps = []
    for comb, c in parts:
        pc = _parse_compound(c)
        if pc is None:
            return False
        comps.append((comb, pc))

    def m(i, node):
        comb, comp = comps[i]
        if not _match_compound(comp, node):
            return False
        if i == 0:
            return True
        if comb == ">":
            return m(i - 1, node.parent)
        if comb == " ":
            return any(m(i - 1, a) for a in node.ancestors())
        return False  # sibling combinators are not read
    return m(len(comps) - 1, n)


def split_list(sel_list):
    out, depth, cur = [], 0, ""
    for ch in sel_list:
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth -= 1
        if ch == "," and depth == 0:
            out.append(cur.strip())
            cur = ""
        else:
            cur += ch
    if cur.strip():
        out.append(cur.strip())
    return out


# ------------------------------------------------------ kit.js copy handler

def copy_handler(js):
    """The source of kit.js's copy handler: the addEventListener call whose
    callback finds the control with closest('.cp')."""
    m = re.search(r"closest\(\s*(['\"])\.cp\1\s*\)", js)
    if not m:
        raise Fail(f"{KIT_JS} has no copy handler (no closest('.cp'))")
    start = js.rfind("addEventListener(", 0, m.start())
    if start < 0:
        raise Fail(f"{KIT_JS}: the copy handler is not inside an addEventListener call")
    depth = 0
    i = start + len("addEventListener")
    while i < len(js):
        ch = js[i]
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                return js[start:i + 1]
        i += 1
    return js[start:]


class Resolver:
    """How kit.js's copy handler finds the block a control copies."""

    def __init__(self, js):
        src = copy_handler(js)
        self.selectors = []
        for m in re.finditer(r"closest\(\s*(['\"])(.*?)\1\s*\)", src):
            s = m.group(2)
            if s.strip() == ".cp":
                continue
            self.selectors += split_list(s)
        self.parent = "parentElement" in src or "parentNode" in src
        if not self.selectors and not self.parent:
            raise Fail(f"{KIT_JS}: the copy handler names neither closest('...') nor parentElement; "
                       "this test cannot tell which block a control copies")

    def block(self, cp):
        for a in cp.ancestors():
            if a.tag == "#root":
                break
            if any(matches(s, a) for s in self.selectors):
                return a
        if self.parent:
            return cp.parent
        return None


def resolver(root):
    return Resolver(read(root, KIT_JS))


# ------------------------------------------------------------ controls

def is_control(n):
    return n.has("cp")


def control_faults(n, where):
    """The copy control must be I1's element: a button of class cp holding the
    copy icon, with an aria-label and no visible text."""
    out = []
    if n.tag != "button":
        out.append(f"{where}: a copy control is a <{n.tag}>, not a <button> like I1's .cp")
    if not n.uses("i-copy"):
        out.append(f"{where}: a copy control does not hold the copy icon (#i-copy)")
    if not (n.attrs.get("aria-label") or "").strip():
        out.append(f"{where}: a copy control has no aria-label")
    if visible_text(n):
        out.append(f"{where}: a copy control shows text '{visible_text(n)[:30]}' (K1: never a text button)")
    return out


def visible_text(n):
    """Text a reader sees in n: tooltips and menus (.pop) left out."""
    return n.text(skip=lambda x: x.has("pop"))


# --------------------------------------------------------------- blocks

def is_nav_table(t):
    return t.tag == "table" and (t.has("hub") or t.has("sty"))


def body_rows(t):
    rows = []
    for tr in [x for x in t.iter() if x.tag == "tr"]:
        if nearest_table(tr) is not t:
            continue
        if not any(c.tag == "td" for c in tr.elements()):
            continue
        rows.append(tr)
    return rows


def nearest_table(n):
    return next((a for a in n.ancestors() if a.tag == "table"), None)


def facts_rows(dl):
    """[(dt, [dd...])] for each dt of a dl.facts, in order, wherever the dt
    sits (directly in the dl or in a wrapper inside it)."""
    out = []
    order = [n for n in dl.iter() if n.tag in ("dt", "dd")]
    for i, n in enumerate(order):
        if n.tag == "dt":
            dds = []
            for m in order[i + 1:]:
                if m.tag == "dt":
                    break
                dds.append(m)
            out.append((n, dds))
    return out


def content_blocks(doc, ledes_in_default=False):
    """[(kind, element or (dt, dds))] of the kinds this ticket adds."""
    out = []
    nodes = content_nodes(doc)
    for n in nodes:
        if n.within(lambda a: a.has("pop")):
            continue
        if n.has("fr"):
            out.append(("follow-up row (.fr)", n))
        elif n.has("wr"):
            out.append(("watch list row (.wr)", n))
        elif n.has("lede0"):
            v = view_of(n)
            if ledes_in_default or v is None or "data-default" not in v.attrs:
                out.append(("lede (.lede0)", n))
        elif n.tag == "dl" and n.has("facts"):
            for dt, dds in facts_rows(n):
                out.append(("facts row (dl.facts)", (dt, dds, n)))
        elif n.tag == "table" and n.has("tb") and not is_nav_table(n):
            for tr in body_rows(n):
                out.append((f"row of table.{'.'.join(n.classes())}", tr))
    return out


def nav_rows(doc):
    out = []
    for n in content_nodes(doc):
        if n.tag == "table" and n.has("tb") and is_nav_table(n):
            for tr in body_rows(n):
                out.append((f"row of table.{'.'.join(n.classes())}", tr))
        elif n.has("er") or n.has("eds"):
            out.append((f"edition row (.{'er' if n.has('er') else 'eds'})", n))
    return out


def describe(kind, b):
    if isinstance(b, tuple):
        dt, dds, _ = b
        return f"{kind} '{dt.text()[:30]}: {' '.join(d.text() for d in dds)[:40]}'"
    return f"{kind} '{b.text()[:60]}'"


def block_nodes(b):
    """The elements of a block: a facts row is its dt and its dd."""
    if isinstance(b, tuple):
        dt, dds, _ = b
        return [x for n in [dt] + dds for x in n.iter()]
    return list(b.iter())


def stored_faults(doc, where):
    """Stored markup unchanged: no block of the kinds this ticket adds holds
    a stored copy control (kit.js adds it when the page opens)."""
    out = []
    for kind, b in content_blocks(doc):
        if any(is_control(n) for n in block_nodes(b)):
            out.append(f"{where}: {describe(kind, b)} holds a stored copy control (.cp); the stored markup "
                       "stays unchanged and the page's script adds the control when the page opens")
    return out


# ------------------------------------------------- kit.js, read statically
# The approach of stored-content-checks test_C8: kit.js is split into its
# top-level statements (strings, regular expressions and comments read as
# such). Code "runs at open" when it is not inside an addEventListener
# callback for an event other than DOMContentLoaded, load, pageshow or
# readystatechange; a top-level function runs at open when open code calls it.

OPEN_EVENTS = {"domcontentloaded", "load", "pageshow", "readystatechange"}
INSERT = r"\.(?:append|appendChild|prepend|insertAdjacentHTML|insertAdjacentElement|insertBefore|before|after)\s*\(|\.innerHTML\s*\+="


def scan(js):
    """Blank comments; return (code, masked, literals). masked also blanks
    string and regex bodies. literals: (start, end, kind 'str'|'re', value)."""
    code, masked, lits = list(js), list(js), []
    i, n, last = 0, len(js), ""
    while i < n:
        c = js[i]
        if js.startswith("//", i):
            j = js.find("\n", i)
            j = n if j < 0 else j
            for k in range(i, j):
                code[k] = masked[k] = " "
            i = j
            continue
        if js.startswith("/*", i):
            j = js.find("*/", i + 2)
            j = n if j < 0 else j + 2
            for k in range(i, j):
                if js[k] != "\n":
                    code[k] = masked[k] = " "
            i = j
            continue
        if c in "'\"`":
            j, val = i + 1, []
            while j < n and js[j] != c:
                if js[j] == "\\" and j + 1 < n:
                    val.append(js[j + 1])
                    j += 2
                    continue
                val.append(js[j])
                j += 1
            for k in range(i + 1, min(j, n)):
                masked[k] = " "
            lits.append((i, j + 1, "str", "".join(val)))
            i, last = j + 1, "a"
            continue
        if c == "/" and (last == "" or last in "(,=:[!&|?{};+-*%<>~^" or re.search(r"\b(return|typeof)\s*$", js[:i])):
            j, cls = i + 1, False
            while j < n and js[j] != "\n":
                if js[j] == "\\":
                    j += 2
                    continue
                if js[j] == "[":
                    cls = True
                elif js[j] == "]":
                    cls = False
                elif js[j] == "/" and not cls:
                    break
                j += 1
            m = re.match(r"[a-z]*", js[j + 1:])
            flags = m.group(0)
            for k in range(i + 1, j):
                masked[k] = " "
            lits.append((i, j + 1 + len(flags), "re", (js[i + 1:j], flags)))
            i, last = j + 1 + len(flags), "a"
            continue
        if not c.isspace():
            last = c
        i += 1
    return "".join(code), "".join(masked), lits


def statements(masked):
    out, depth, start = [], 0, 0
    for i, c in enumerate(masked):
        if c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
        elif depth == 0 and c in ";\n":
            if masked[start:i].strip():
                out.append((start, i))
            start = i + 1
    if masked[start:].strip():
        out.append((start, len(masked)))
    return out


def close_paren(masked, i):
    depth = 0
    for j in range(i, len(masked)):
        if masked[j] == "(":
            depth += 1
        elif masked[j] == ")":
            depth -= 1
            if depth == 0:
                return j
    return len(masked)


def closed_spans(masked, lits, s, e):
    spans = []
    for m in re.finditer(r"addEventListener\s*\(", masked[s:e]):
        p = s + m.end() - 1
        ev = next((v for a, b, k, v in lits if k == "str" and a > p), "")
        if str(ev).lower() not in OPEN_EVENTS:
            spans.append((p, close_paren(masked, p)))
    return spans


def defined_name(masked, s, e):
    t = masked[s:e].lstrip()
    m = re.match(r"function\s+([\w$]+)", t)
    if m:
        return m.group(1)
    m = re.match(r"(?:const|let|var)\s+([\w$]+)\s*=\s*(?:function\b|\([^)]*\)\s*=>|[\w$]+\s*=>)", t)
    return m.group(1) if m else None


def open_regions(js):
    """(code, masked, lits, [(s, e, closed spans)]) for each top-level statement;
    a statement that never runs at open has itself as its closed span."""
    code, masked, lits = scan(js)
    info = []
    for s, e in statements(masked):
        info.append((s, e, closed_spans(masked, lits, s, e), defined_name(masked, s, e)))

    def outside(p, closed):
        return not any(a <= p <= b for a, b in closed)

    out = []
    for s, e, closed, name in info:
        runs = name is None
        if not runs:
            for s2, e2, closed2, name2 in info:
                if name2 is None and (s2, e2) != (s, e):
                    for m in re.finditer(r"(?<![\w$.])" + re.escape(name) + r"\s*\(", masked[s2:e2]):
                        if outside(s2 + m.start(), closed2):
                            runs = True
                    for m in re.finditer(r"addEventListener\s*\(\s*['\"](\w+)['\"]\s*,\s*" + re.escape(name) + r"\b",
                                         code[s2:e2]):
                        if m.group(1).lower() in OPEN_EVENTS and outside(s2 + m.start(), closed2):
                            runs = True
        out.append((s, e, closed if runs else [(s, e)]))
    return code, masked, lits, out


def _is_selector_list(v):
    if not v.strip() or "<" in v or not re.search(r"[.\[]", v):
        return False
    for part in split_list(v):
        ps = _split_selector(part)
        if not ps or any(_parse_compound(c) is None for _, c in ps):
            return False
    return True


def _ends_in_cp(sel):
    ps = _split_selector(sel)
    return bool(ps) and re.fullmatch(r"(?:\*|[a-z]+)?\.cp(?::[\w-]+(?:\([^)]*\))?)*", ps[-1][1]) is not None


class Step:
    """kit.js's open-time step that adds the copy control: one top-level
    statement that runs at open and, outside event callbacks, holds the
    control's markup (class cp and the #i-copy icon) and inserts it. Strings
    of top-level constants it names count as its own.
    - targets: selectors passed to querySelectorAll or querySelector (or a
      constant passed to them) that do not end in .cp; the control goes
      into each element they match.
    - guards: closest(...) and matches(...) tests in the step. A test read
      as skipping (inside if(...) followed by return or continue, or kept
      under a !) excludes an element it matches (closest: the element or an
      ancestor); otherwise it is a requirement the element must meet.
    - dup_guard: the step looks for a .cp the element already has."""

    def __init__(self, js):
        self.found = False
        self.why = "no top-level statement that runs at open holds the control's markup (class cp, #i-copy) and inserts it"
        code, masked, lits, regions = open_regions(js)
        consts = {}
        for s, e in statements(masked):
            m = re.match(r"\s*(?:const|let|var)\s+([\w$]+)\s*=\s*['\"`]", masked[s:e])
            if m:
                consts[m.group(1)] = [l for l in lits if s <= l[0] < e]
        for s, e, closed in regions:
            if closed == [(s, e)]:
                continue
            inside = lambda p, closed=closed: not any(a <= p <= b for a, b in closed)
            own = [l for l in lits if s <= l[0] < e and inside(l[0])]
            extra = []
            for name, ls in consts.items():
                if re.search(r"(?<![\w$.])" + re.escape(name) + r"(?![\w$])", masked[s:e]) and not (ls and s <= ls[0][0] < e):
                    extra += ls
            strs = [v for a, b, k, v in own + extra if k == "str"]
            joined = "".join(strs)
            opencode = "".join(ch if inside(s + i) else " " for i, ch in enumerate(code[s:e]))
            makes_cp = re.search(r"class\s*=\s*['\"]?cp\b", joined) or (
                re.search(r"className\s*=|classList\.add\s*\(|setAttribute\s*\(\s*['\"]class", opencode) and "cp" in strs)
            if not (makes_cp and "i-copy" in joined):
                continue
            if not re.search(INSERT, opencode):
                self.why = "a step holds the control's markup but inserts nothing when the page opens"
                continue
            self.found = True
            self.code, self.opencode, self.strs, self.joined = code[s:e], opencode, strs, joined
            self.targets, self.guards, self.dup_guard = [], [], False
            for a, b, k, v in own + extra:
                if k != "str" or not _is_selector_list(v):
                    continue
                before = masked[max(0, a - 60):a] if (a, b, k, v) in own else ""
                sels = split_list(v)
                if any(_ends_in_cp(x) for x in sels):
                    self.dup_guard = True
                    sels = [x for x in sels if not _ends_in_cp(x)]
                if not sels:
                    continue
                if re.search(r"\.(closest|matches)\s*\(\s*$", before):
                    self.guards.append((sels, re.search(r"closest\s*\(\s*$", before) is not None,
                                        self._skips(masked, a, b)))
                elif re.search(r"querySelector(?:All)?\s*\(\s*$", before) or (a, b, k, v) in extra or \
                        re.search(r"[\w$]+\s*=\s*$", before):
                    self.targets += sels
            if not self.targets:
                self.found = False
                self.why = "a step inserts the control at open but names no selector of the blocks it adds it to"
                continue
            return

    @staticmethod
    def _skips(masked, a, b):
        k = masked.rfind(".", 0, a)
        recv = k
        while recv > 0 and (masked[recv - 1].isalnum() or masked[recv - 1] in "_$.()"):
            recv -= 1
        if recv > 0 and masked[recv - 1] == "!":
            return True
        end = close_paren(masked, masked.rfind("(", 0, a + 1))
        after = masked[end + 1:end + 120]
        return re.match(r"[^;{}]*?\)\s*(?:return|continue)\b", after) is not None

    def selects(self, n):
        if not any(matches(t, n) for t in self.targets):
            return False
        for sels, is_closest, skip in self.guards:
            scope = [n] + (list(n.ancestors()) if is_closest else [])
            hit = any(matches(x, a) for x in sels for a in scope if a.tag != "#root")
            if skip and hit:
                return False
            if not skip and not hit:
                return False
        return True

    def aria_label(self):
        m = re.search(r"aria-label\s*=\s*['\"]([^'\"]*)", self.joined)
        if m:
            return m.group(1)
        m = re.search(r"setAttribute\s*\(\s*['\"]aria-label['\"]\s*,\s*['\"]([^'\"]*)", self.code)
        if m:
            return m.group(1)
        m = re.search(r"ariaLabel\s*=\s*['\"]([^'\"]*)", self.code)
        return m.group(1) if m else None


def step(root):
    return Step(read(root, KIT_JS))


def handler_pairs_facts(js):
    """The copy handler copies a facts row's label and value from a control
    in the dt or the dd: it reads the sibling (previousElementSibling or
    nextElementSibling) and names dt, dd or facts."""
    src = copy_handler(js)
    return bool(re.search(r"(?:previous|next)ElementSibling|(?:previous|next)Sibling", src)
                and re.search(r"['\"][^'\"]*\b(?:dt|dd|facts)\b[^'\"]*['\"]", src))


def i1_label(root):
    inner = snippet(read(root, SNIPPETS), "I1")
    if inner is None:
        raise Fail(f"{SNIPPETS} has no I1 snippet")
    ctrl = next((n for n in content_nodes(parse(inner)) if is_control(n)), None)
    if ctrl is None:
        raise Fail(f"{SNIPPETS}: the I1 snippet holds no copy control")
    return ctrl.attrs.get("aria-label") or ""


def step_control_faults(st, label, where):
    """The control the step adds is I1's: a button of class cp with #i-copy and
    I1's aria-label, no visible text."""
    out = []
    if not (re.search(r"<button\b[^>]*class\s*=\s*['\"]?cp\b", st.joined)
            or re.search(r"createElement\s*\(\s*['\"]button['\"]", st.code)):
        out.append(f"{where}: the control the open-time step adds is not a <button> like I1's .cp")
    al = st.aria_label()
    if not al or not al.strip():
        if not ((label and label in st.strs) and re.search(r"aria-label|ariaLabel", st.joined + st.code)):
            out.append(f"{where}: the control the open-time step adds has no aria-label")
    elif label and al != label:
        out.append(f"{where}: the control the open-time step adds has aria-label '{al}', not I1's '{label}'")
    for m in re.finditer(r"<button\b[^>]*>(.*?)</button>", st.joined, re.S):
        if norm(re.sub(r"<svg.*?</svg>|<[^>]*>", " ", m.group(1), flags=re.S)):
            out.append(f"{where}: the control the open-time step adds shows text (K1: never a text button)")
    return out


def _plant(host, label):
    c = Node("button", {"class": "cp", "aria-label": label}, host)
    svg = Node("svg", {}, c)
    svg.children.append(Node("use", {"href": "#i-copy"}, svg))
    c.children.append(svg)
    host.children.append(c)
    return c


def simulate_faults(raw, st, res, js, where, label="Copy"):
    """Each content block gets exactly one control from the step, whose block
    as the copy handler finds it is that block (a facts row: its dt and dd),
    and the page's styles show it on hover and focus."""
    doc = parse(raw)
    css = style_text(raw)
    faults = []
    blocks = content_blocks(doc)
    plan = []
    for kind, b in blocks:
        if isinstance(b, tuple):
            dt, dds, _ = b
            cand = [x for x in [dt] + dds if st.selects(x)]
        else:
            cand = [x for x in b.iter() if st.selects(x)]
        if not cand:
            faults.append(f"{where}: kit.js's open-time step adds no copy control to {describe(kind, b)}")
            continue
        if len(cand) > 1:
            faults.append(f"{where}: kit.js's open-time step would add {len(cand)} copy controls to {describe(kind, b)}; one")
        host = b if (not isinstance(b, tuple) and b in cand) else cand[-1]
        plan.append((kind, b, host))
    pairs = handler_pairs_facts(js)
    seen = set()
    for kind, b, host in plan:
        c = _plant(host, label)
        got = res.block(c)
        if isinstance(b, tuple):
            dt, dds, _ = b
            whole = got is not None and any(x is dt for x in got.iter()) and \
                all(any(y is d for y in got.iter()) for d in dds) and \
                [x for x in got.iter() if x.tag == "dt"] == [dt]
            if not whole and not (pairs and got in [dt] + dds):
                faults.append(f"{where}: the copy control kit.js adds to {describe(kind, b)} copies "
                              f"{('<' + got.tag + '>') if got is not None else 'nothing'}, not the row's label and value "
                              "(the copy handler reads neither a block holding the dt and dd nor the sibling)")
        elif got is not b:
            faults.append(f"{where}: the copy control kit.js adds to {describe(kind, b)} copies "
                          f"{('<' + got.tag + '>') if got is not None else 'nothing'}, not its {kind.split(' (')[0]}")
        key = kind.split(" '")[0]
        if key in seen:
            continue
        seen.add(key)
        chain = [host] + [a for a in host.ancestors()]
        stop = (b[0] if isinstance(b, tuple) else b)
        scope = []
        for a in chain:
            scope.append(a)
            if a is stop or (isinstance(b, tuple) and a.tag in ("dt", "dd")):
                break
        for state in (("hover",), ("focus-within", "focus")):
            if not any(shown_on(css, s, a, facts=isinstance(b, tuple)) for s in state for a in scope):
                faults.append(f"{where}: no style shows the copy control of a {kind} on {state[0].split('-')[0]} "
                              f"(a rule '<block>:{state[0]} ... .cp' with opacity 1)")
    return faults


def nav_faults(raw, st, where):
    doc = parse(raw)
    out = []
    for n in content_nodes(doc):
        if is_control(n):
            for kind, r in nav_rows(doc):
                if any(x is n for x in r.iter()):
                    out.append(f"{where}: navigation {kind} '{r.text()[:50]}' holds a stored copy control")
    for kind, r in nav_rows(doc):
        if any(st.selects(x) for x in r.iter()):
            out.append(f"{where}: kit.js's open-time step adds a copy control to the navigation {kind} '{r.text()[:50]}'")
    return out


# ------------------------------------------------------------------ css

def css_rules(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    return [(sel, decl) for sel, decl in re.findall(r"([^{}]+)\{([^{}]*)\}", css)]


SHOWS = re.compile(r"opacity\s*:\s*1\b|visibility\s*:\s*visible|display\s*:\s*(?:grid|block|flex|inline)")


def shown_on(css, state, block, facts=False):
    """True when a rule of css shows a .cp of block on state: a selector holding
    .cp whose part before :state matches block (for a facts row, also a part
    naming .facts)."""
    for sels, decl in css_rules(css):
        if not SHOWS.search(decl):
            continue
        for s in split_list(sels):
            if ".cp" not in s:
                continue
            for m in re.finditer(r":" + state + r"\b", s):
                pre = s[:m.start()]
                pre = re.sub(r"::?[\w-]+(?:\([^)]*\))?$", "", pre).strip()
                if pre and (matches(pre, block) or (facts and ".facts" in pre)):
                    return True
    return False


# ------------------------------------------------------------- snippets

def snippet(raw, cid):
    m = re.search(r'<section data-component="' + re.escape(cid) + r'">(.*?)</section>', raw, re.S)
    return m.group(1) if m else None


# --------------------------------------------------------- design-system

def k1_row(md):
    for line in md.splitlines():
        if re.match(r"\|\s*K1\s*\|", line):
            return line
    raise Fail(f"{DESIGN} has no K1 row")


def sentences(text):
    text = re.sub(r"`[^`]*`", lambda m: m.group(0).replace(".", "․"), text)
    return [s.strip() for s in re.split(r"(?<=[.;!?])\s+|\|", text) if s.strip()]


def mentions(text, cid, names):
    if re.search(r"\b" + re.escape(cid) + r"\b", text):
        return True
    low = text.lower()
    return any(nm.lower() in low for nm in names)


def fixture(name):
    return read_abs(os.path.join(FIXTURES, name))


def page_script(raw):
    return "\n".join(re.findall(r"<script[^>]*>(.*?)</script>", raw, re.S | re.I))
