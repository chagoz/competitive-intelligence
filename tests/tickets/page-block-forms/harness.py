"""Shared helpers for the page-block-forms ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. Files are read from <pr_root>; a test that plants a
change writes its copy in a temp folder outside <pr_root> and removes it.
Fixtures are read from fixtures/ beside the tests, never from <pr_root>.

How the tests find things (stated in criteria.md, Reading chosen):
- The example pages: docs/examples/groundline-flash-page.html (stored source
  docs/examples/groundline-flash-report.md), docs/examples/
  groundline-monthly-page.html (docs/examples/groundline-monthly-review.md),
  docs/examples/groundline-profiles-page.html (each profile view's stored
  source docs/examples/groundline-profiles/<view key>.md).
- A view is an element carrying data-view; the edition view of the flash or
  monthly page is its one view without data-default (when there are several,
  the one whose data-kind is flash or monthly, or whose key starts with
  flash or month).
- A block title is an element with class eyebrow or lab, or a summary, h2 or
  h3, that is not inside an item (article or class "it"), a callout (.fu), a
  table, a tooltip (.pop), the side rail, the header, a back link or the
  footer. A block is what follows its title in document order up to the next
  block title or the end of the view.
"""
import html as htmlmod
import os
import re
import shutil
import subprocess
import sys
import tempfile
from html.parser import HTMLParser

CHECK = "skills/weekly-digest/digest_check.py"
CHECK_PAGES = "scripts/check-pages.py"
FLASH_PAGE = "docs/examples/groundline-flash-page.html"
FLASH_MD = "docs/examples/groundline-flash-report.md"
MONTHLY_PAGE = "docs/examples/groundline-monthly-page.html"
MONTHLY_MD = "docs/examples/groundline-monthly-review.md"
PROFILES_PAGE = "docs/examples/groundline-profiles-page.html"
PROFILES_DIR = "docs/examples/groundline-profiles"
DESIGN = "docs/design-system.md"
HERE = os.path.dirname(os.path.abspath(__file__))
FIXTURES = os.path.join(HERE, "fixtures")

MONTHS = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\.?"
DATE_RE = re.compile(r"\b\d{1,2}\s+" + MONTHS + r"(?:\s+\d{4})?\b|\b" + MONTHS + r"\s+\d{1,2}\b|\b"
                     + MONTHS + r"\s+\d{4}\b|\b\d{4}-\d{2}-\d{2}\b|\b\d{1,2}/\d{1,2}/\d{2,4}\b", re.I)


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


def path(root, rel):
    return os.path.join(root, rel)


def read(root, rel):
    try:
        with open(path(root, rel), encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read {rel}: {e}")


def read_abs(p):
    try:
        with open(p, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read {p}: {e}")


def norm(s):
    return " ".join(s.split())


def words(s):
    """Lowercase words for loose comparison: markdown marks, quotes and
    punctuation dropped, curly quotes straightened."""
    s = htmlmod.unescape(s)
    s = s.replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"[*_`>\\\"]", " ", s)
    s = re.sub(r"[^\w'&]+", " ", s.lower())
    return norm(s)


def short(out, n=600):
    out = (out or "").strip()
    return out if len(out) <= n else out[:n] + " ..."


# ----------------------------------------------------- html with offsets

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param",
        "source", "track", "wbr"}


class Node:
    def __init__(self, tag, attrs, parent, start):
        self.tag = tag
        self.attrs = attrs
        self.parent = parent
        self.start = start
        self.end = None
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

    def own_text(self):
        return norm(" ".join(c for c in self.children if isinstance(c, str)))

    def ancestors(self):
        p = self.parent
        while p is not None:
            yield p
            p = p.parent

    def within(self, test):
        return any(test(a) for a in self.ancestors())

    def uses(self, icon):
        for n in self.iter():
            if n.tag == "use" and any(n.attrs.get(k, "").endswith("#" + icon)
                                      for k in ("href", "xlink:href")):
                return True
        return False


class Builder(HTMLParser):
    def __init__(self, raw):
        super().__init__(convert_charrefs=True)
        self.raw = raw
        self.lines = [0]
        for m in re.finditer("\n", raw):
            self.lines.append(m.end())
        self.root = Node("#root", {}, None, 0)
        self.root.end = len(raw)
        self.cur = self.root

    def off(self):
        line, col = self.getpos()
        return self.lines[line - 1] + col

    def handle_starttag(self, tag, attrs):
        start = self.off()
        text = self.get_starttag_text() or ""
        n = Node(tag, {k: (v if v is not None else "") for k, v in attrs}, self.cur, start)
        self.cur.children.append(n)
        if tag in VOID:
            n.end = start + len(text)
        else:
            self.cur = n

    def handle_startendtag(self, tag, attrs):
        start = self.off()
        text = self.get_starttag_text() or ""
        n = Node(tag, {k: (v if v is not None else "") for k, v in attrs}, self.cur, start)
        n.end = start + len(text)
        self.cur.children.append(n)

    def handle_endtag(self, tag):
        start = self.off()
        end = self.raw.find(">", start) + 1 or len(self.raw)
        n = self.cur
        while n is not None and n.tag != tag:
            n = n.parent
        if n is None or n.parent is None:
            return
        m = self.cur
        while m is not n:
            if m.end is None:
                m.end = start
            m = m.parent
        n.end = end
        self.cur = n.parent

    def handle_data(self, data):
        self.cur.children.append(data)


def parse(raw):
    b = Builder(raw)
    b.feed(raw)
    b.close()
    for n in b.root.iter():
        if n.end is None:
            n.end = len(raw)
    return b.root


def cut(raw, n):
    return raw[:n.start] + raw[n.end:]


def is_item(n):
    return n.tag == "article" or n.has("it")


# ------------------------------------------------------------------ views

def views(doc):
    return [n for n in doc.iter() if n.tag != "#root" and "data-view" in n.attrs]


def edition_view(doc, page, kind):
    """The one edition view of a flash or monthly example page."""
    cand = [n for n in views(doc) if "data-default" not in n.attrs and n.attrs.get("data-view")]
    cand = [n for n in cand if not any("data-view" in a.attrs for a in n.ancestors())]
    if len(cand) > 1:
        pref = ("flash",) if kind == "flash" else ("month",)
        k = [n for n in cand if (n.attrs.get("data-kind") or "").lower().startswith(pref)
             or n.attrs["data-view"].lower().startswith(pref)]
        cand = k or cand
    if not cand:
        raise Fail(f"{page} has no edition view (an element with data-view and without data-default)")
    return cand[0]


# ----------------------------------------------------------------- blocks

def _excluded_for_titles(n):
    return (is_item(n) or n.has("fu") or n.tag == "table" or n.has("pop") or n.has("rail")
            or n.has("hdr") or n.has("back") or n.tag == "footer" or n.has("card"))


def is_title(n):
    if not (n.has("eyebrow") or n.has("lab") or n.tag in ("summary", "h2", "h3")):
        return False
    return not n.within(_excluded_for_titles)


def blocks(v):
    """[(title node, [nodes after the title, in document order, up to the next title])]"""
    order = [n for n in v.iter() if n is not v]
    out = []
    cur = None
    for n in order:
        if is_title(n):
            cur = (n, [])
            out.append(cur)
            continue
        if cur is not None and n.start >= cur[0].end:
            cur[1].append(n)
    return out


def block(v, phrase, page):
    """The first block whose title text holds phrase (any case)."""
    for t, nodes in blocks(v):
        if phrase.lower() in t.text().lower():
            return t, nodes
    raise Fail(f"{page}: no block titled '{phrase}' (an eyebrow, label or summary holding it)")


def items_in(nodes):
    ids = {id(n) for n in nodes}
    return [n for n in nodes if is_item(n) and not any(id(a) in ids and is_item(a) for a in n.ancestors())]


def item_title(it):
    for n in it.iter():
        if n is it:
            continue
        if n.tag in ("h2", "h3", "h4", "h5") or n.has("lead"):
            return n.text()
    return ""


# ------------------------------------------------------------- meta lines

LEVEL = r"(?:High|Moderate|Low|Medium)"
SCORED = re.compile(r"^(High|Moderate|Low) threat ([1-5])$")


def meta_parts(meta):
    """The parts of a meta line: its direct child elements' texts (tooltips
    left out) and its own non-separator text, in order."""
    parts = []
    for c in meta.children:
        if isinstance(c, Node):
            if c.tag in ("script", "style"):
                continue
            t = c.text(skip=lambda x: x.has("pop"))
            if c.has("ti") and not t:
                t = "Talk" if c.uses("i-talk") else "Implement"
            if t:
                parts.append((c, t))
        else:
            for piece in re.split(r"[·|]", c):
                if piece.strip():
                    parts.append((None, norm(piece)))
    return parts


def part_kind(node, t):
    if (node is not None and node.has("ti")) or t in ("Talk", "Implement"):
        return 0
    if re.match(LEVEL + r"\b", t):
        return 1
    return 2


# --------------------------------------------------------- the five rules

def _count_context(n):
    return n.has("rk") or n.has("risk") or n.has("key") or (n.tag == "small" and n.within(lambda a: a.has("pop")))


def _chrome(n):
    return n.has("hdr") or n.has("nav") or n.has("rail") or n.has("back") or n.tag == "footer" or n.has("key")


def rule_faults(raw, name):
    """This test's own reading of R1 to R4 on one page. Returns fault lines."""
    doc = parse(raw)
    body = next((n for n in doc.iter() if n.tag == "body"), doc)
    faults = []
    # R1: a table's title is never a bold label.
    for t in [n for n in body.iter() if n.tag == "table"]:
        cur = t
        prev = None
        while cur is not None and cur.parent is not None:
            sibs = cur.parent.elements()
            i = next(k for k, s in enumerate(sibs) if s is cur)
            j = i - 1
            while j >= 0 and (sibs[j].has("sub") or sibs[j].tag in ("script", "style")):
                j -= 1
            if j >= 0:
                prev = sibs[j]
                break
            if cur.parent.has("sec") or is_item(cur.parent) or cur.parent.tag in ("section", "details", "body"):
                break
            cur = cur.parent
        if prev is not None and prev.has("lab"):
            faults.append(f"R1 {name}: the table after '{prev.text()[:60]}' has a bold label (p.lab) as its title, not an eyebrow")
    # R2: a column title, label or section title that lists stories carries the story icon.
    for n in body.iter():
        if not (n.tag in ("th", "summary") or n.has("eyebrow") or n.has("lab")):
            continue
        if n.within(lambda a: _chrome(a) or a.has("pop")) or _chrome(n):
            continue
        txt = re.sub(r"^[^\w]+", "", n.text())
        if re.match(r"(?i)stor(y|ies)\b", txt) and not n.uses("i-story"):
            faults.append(f"R2 {name}: '{n.text()[:60]}' lists stories but carries no story icon (#i-story)")
    # R3: a competitor or story name standing alone is .cn.
    for t in [n for n in body.iter() if n.tag == "table"]:
        ths = [x for x in t.iter() if x.tag == "th"]
        first_th = ths[0].text() if ths else ""
        if not (t.has("cmp") or t.has("sty") or t.has("cis2") or t.has("hub")
                or re.match(r"(?i)(competitor|story|company)\b", re.sub(r"^[^\w]+", "", first_th))):
            continue
        for tr in [x for x in t.iter() if x.tag == "tr"]:
            tds = [c for c in tr.elements() if c.tag == "td"]
            if not tds or any(c.tag == "th" for c in tr.elements()):
                continue
            first = tds[0]
            if not any(x.has("cn") for x in first.iter()):
                faults.append(f"R3 {name}: the name '{first.text()[:40]}' in the first cell of a {' '.join(t.classes())} row is not .cn")
    for w in [n for n in body.iter() if n.has("wr")]:
        els = w.elements()
        if els and not any(x.has("cn") for x in els[0].iter()):
            faults.append(f"R3 {name}: the watch list name '{els[0].text()[:40]}' is not .cn")
    # R4: meta line order.
    for m in [n for n in body.iter() if n.has("meta")]:
        if m.within(lambda a: a.has("pop")):
            continue
        kinds = [(part_kind(node, t), t) for node, t in meta_parts(m)]
        for (k1, t1), (k2, t2) in zip(kinds, kinds[1:]):
            if k2 < k1:
                faults.append(f"R4 {name}: meta line '{' | '.join(t for _, t in kinds)[:80]}' puts '{t2}' after '{t1}'")
                break
    # R4: levels written "<Level> threat <n>", never bare, never mixed.
    chunks = []

    def walk(n):
        for c in n.children:
            if isinstance(c, Node):
                if c.tag in ("script", "style", "svg", "head", "title") or _count_context(c):
                    chunks.append(" | ")
                    continue
                walk(c)
            else:
                chunks.append(" " + c + " ")
    walk(body)
    flat = norm("".join(chunks))
    for m in re.finditer(r"\b" + LEVEL + r"\s+threat\b(?!\s*[1-5]\b)", flat):
        faults.append(f"R4 {name}: unscored level '{flat[max(0, m.start() - 30):m.end() + 10]}'")
    for m in re.finditer(r"\b" + LEVEL + r"\s+[1-5](?:/5)?\b", flat):
        faults.append(f"R4 {name}: level not written as '<Level> threat <n>': '{flat[max(0, m.start() - 30):m.end() + 5]}'")
    for m in re.finditer(r"\bMedium\s+threat\b", flat):
        faults.append(f"R4 {name}: 'Medium' is never a level")
    for n in body.iter():
        if n.tag in ("td", "span", "b", "strong", "p", "li") and not n.within(_count_context) and not _count_context(n):
            if re.fullmatch(LEVEL, n.text()):
                faults.append(f"R4 {name}: bare level '{n.text()}' with no 'threat <n>'")
    return faults


# ------------------------------------------------------------ the scripts

def run_script(root, args, timeout=120):
    try:
        p = subprocess.run([sys.executable, "-I", "-B"] + args, cwd=root, capture_output=True,
                           text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None, "timed out"
    return p.returncode, (p.stdout + p.stderr)


def parity(root, source, rendered, view):
    check = path(root, CHECK)
    if not os.path.isfile(check):
        raise Fail(f"{CHECK} is missing")
    code, out = run_script(root, [check, "parity", source, "--rendered", rendered, "--view", view])
    ok = code == 0 and re.search(r"(?m)^PASS\b", out or "") is not None
    return ok, out


def check_pages(root, pages):
    script = path(root, CHECK_PAGES)
    if not os.path.isfile(script):
        raise Fail(f"{CHECK_PAGES} is missing")
    return run_script(root, [script] + list(pages))


class Scratch:
    """A temp folder outside <pr_root>, removed on exit."""

    def __enter__(self):
        self.dir = tempfile.mkdtemp(prefix="pbf-")
        return self

    def write(self, name, text):
        p = os.path.join(self.dir, name)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
        return p

    def __exit__(self, *a):
        shutil.rmtree(self.dir, ignore_errors=True)


# --------------------------------------------------------- stored markdown

def md_section(text, phrase):
    """The lines of the first markdown section (a ## heading, or a bold
    line standing alone) whose title holds phrase, up to the next heading
    of level 1 or 2, or the next bold line standing alone that is a title
    of the same kind."""
    lines = text.splitlines()
    start = None
    kind = None
    for i, l in enumerate(lines):
        s = l.strip()
        if re.match(r"#{1,4}\s", s) and phrase.lower() in s.lower():
            start, kind = i, "h"
            break
        if re.fullmatch(r"\*\*[^*]+\*\*\\?", s) and phrase.lower() in s.lower():
            start, kind = i, "b"
            break
    if start is None:
        return None
    out = []
    for l in lines[start + 1:]:
        s = l.strip()
        if re.match(r"#{1,2}\s", s) or (kind == "b" and re.match(r"#{1,4}\s", s)) or s == "---":
            break
        out.append(l)
    return out


def md_tables(lines):
    """Tables in lines: [(header cells, [row cells])]."""
    out = []
    cur = None
    for l in lines:
        s = l.strip()
        if s.startswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if cur is None:
                cur = (cells, [])
                out.append(cur)
            elif all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                continue
            else:
                cur[1].append(cells)
        else:
            cur = None
    return out
