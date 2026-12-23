"""Shared helpers for the gap-lines-grouped ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. Files are read from <pr_root>; a test that plants a
change writes its copy in a temp folder outside <pr_root> and removes it.

How the tests find things (stated in criteria.md, Reading chosen):
- A gap line opens with one of five words: Not scanned, Stopped early,
  Could not be read, Not confirmed, Missing. Its single form is
  "<Word>: <what>" and its grouped form "<Word>, <reason>: <A>, <B>." with
  at least two names, comma separated, one final period.
- The monthly example: docs/examples/groundline-monthly-review.md (stored)
  and docs/examples/groundline-monthly-page.html (drawn), its edition view
  (the outermost element with data-view and without data-default; when
  there are several, the one whose data-kind or key starts with month).
- The stored Theme Watch table is the first markdown table whose first
  column title holds "Theme". Its gap lines are the grey italic lines
  (`*...*`, a closing backslash allowed) right under it: blank lines
  skipped, up to the first line that is neither blank nor grey.
- The drawn Theme Watch block is the block whose title holds "Theme Watch"
  (a block title is an eyebrow, a label (lab), a summary, h2 or h3 outside
  items, callouts, tables, tooltips and page chrome; a block runs to the
  next title). Its drawn gap lines are its grey lines (p.gl, outside items)
  that use the alert icon (#i-alert).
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
MONTHLY_PAGE = "docs/examples/groundline-monthly-page.html"
MONTHLY_MD = "docs/examples/groundline-monthly-review.md"
WEEKLY_MD = "docs/examples/groundline-weekly-digest.md"
DESIGN = "docs/design-system.md"
STRUCTURE = "templates/digest-template-structure.md"
LANGUAGE = "rules/language-guidelines.md"
MONTHLY_TPL = "templates/monthly-review-template.md"

GAPW = r"(?:Not scanned|Stopped early|Could not be read|Not confirmed|Missing)"
# A grouped gap line, whole: word, reason, then two or more names and one final period.
GROUPED = re.compile(r"^(" + GAPW + r"), ([^:]+?): ([^:]+?)\.$")
# A grouped gap line written as an example inside a rule text (names may be placeholders).
GROUPED_EXAMPLE = re.compile(GAPW + r", [^:\n|]{3,}?: [^,:\n|]+(?:, [^,:\n|]+)+\.")
SINGLE = re.compile(r"^(" + GAPW + r"): (.+)$")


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


# ------------------------------------------------------------ gap lines

def clean(s):
    """A stored or drawn line's text: markdown marks, a closing backslash and
    a leading icon or symbol dropped, spaces folded."""
    s = htmlmod.unescape(s).strip()
    s = re.sub(r"\\$", "", s).strip()
    s = s.strip("*_").strip()
    s = re.sub(r"^[^\w]+", "", s)
    return norm(s)


def gap(s):
    """Read one gap line: dict(word, reason, names, grouped) or None.
    Grouped: "<Word>, <reason>: <A>, <B>." with two or more names.
    Single: "<Word>: <what>"; for a single line the reason is what follows
    its first ", " (so "Not scanned: Pricing, no web search this run." has
    names [Pricing] and reason "no web search this run")."""
    s = clean(s)
    m = GROUPED.match(s)
    if m:
        names = [n.strip() for n in m.group(3).split(",")]
        if len(names) >= 2 and all(names):
            return dict(word=m.group(1), reason=m.group(2).strip(), names=names, grouped=True, text=s)
    m = SINGLE.match(s)
    if m:
        rest = m.group(2).rstrip(".")
        name, _, reason = rest.partition(", ")
        return dict(word=m.group(1), reason=reason.strip(), names=[name.strip()], grouped=False, text=s)
    return None


def grey_md(line):
    s = line.strip()
    return re.fullmatch(r"\*[^*].*[^*]\*\\?|\*[^*]\*\\?", s) is not None


def md_tables(lines):
    """Tables in lines: [(header cells, [row cells], index of the last table line)]."""
    out = []
    cur = None
    for i, l in enumerate(lines):
        s = l.strip()
        if s.startswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if cur is None:
                cur = [cells, [], i]
                out.append(cur)
            elif all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                cur[2] = i
                continue
            else:
                cur[1].append(cells)
                cur[2] = i
        else:
            cur = None
    return [tuple(t) for t in out]


def stored_theme_watch(root):
    """(header, rows, gap lines under the table as [(raw line, gap dict or None)])."""
    md = read(root, MONTHLY_MD)
    lines = md.splitlines()
    tables = [t for t in md_tables(lines) if t[0] and "theme" in t[0][0].lower()]
    if not tables:
        raise Fail(f"{MONTHLY_MD} holds no Theme Watch table (first column title holding Theme)")
    head, rows, last = tables[0]
    under = []
    for l in lines[last + 1:]:
        if not l.strip():
            continue
        if not grey_md(l):
            break
        under.append(l.strip())
    gaps = [(l, gap(l)) for l in under if re.match(r"^\W*" + GAPW + r"\b", clean(l))]
    return head, rows, gaps


def row_is_gap(r):
    return any(re.match(r"^\W*" + GAPW + r"\b", re.sub(r"[*_`]", "", c).strip()) for c in r[1:])


def drawn_theme_watch(raw):
    """(edition view key, block nodes, drawn gap lines [(node, text)]) on the monthly page."""
    doc = parse(raw)
    v = edition_view(doc, MONTHLY_PAGE, "monthly")
    _, nodes = block(v, "Theme Watch", MONTHLY_PAGE)
    gls = [n for n in nodes if n.has("gl") and not any(is_item(a) for a in n.ancestors())]
    alerts = [(n, clean(n.text())) for n in gls if n.uses("i-alert")]
    return v.attrs["data-view"], nodes, alerts


# ------------------------------------------------------------ the scripts

def run_script(root, args, timeout=120):
    try:
        p = subprocess.run([sys.executable, "-I", "-B"] + args, cwd=root, capture_output=True,
                           text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None, "timed out"
    return p.returncode, (p.stdout + p.stderr)


def check_ok(code, out):
    return code == 0 and re.search(r"(?m)^PASS\b", out or "") is not None


def payload(root, md_path):
    check = path(root, CHECK)
    if not os.path.isfile(check):
        raise Fail(f"{CHECK} is missing")
    code, out = run_script(root, [check, "payload", md_path])
    return check_ok(code, out), out


def parity(root, source, rendered, view):
    check = path(root, CHECK)
    if not os.path.isfile(check):
        raise Fail(f"{CHECK} is missing")
    code, out = run_script(root, [check, "parity", source, "--rendered", rendered, "--view", view])
    return check_ok(code, out), out


class Scratch:
    """A temp folder outside <pr_root>, removed on exit."""

    def __enter__(self):
        self.dir = tempfile.mkdtemp(prefix="glg-")
        return self

    def write(self, name, text):
        p = os.path.join(self.dir, name)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
        return p

    def __exit__(self, *a):
        shutil.rmtree(self.dir, ignore_errors=True)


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


