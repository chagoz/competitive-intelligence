"""Shared helpers for the claude-page-parity ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. Files are read from <pr_root>; a test that plants a
change writes its copy in a temp folder outside <pr_root> and removes it.

How the tests find things (stated in criteria.md):
- The parity check is run as the brief names it:
  python3 -I -B <pr_root>/skills/weekly-digest/digest_check.py parity
  <stored source> --rendered <page> --view <view key>, from <pr_root>.
  Exit 0 and a PASS line is a pass; anything else is a fail.
- A view is the element carrying data-view="<key>". The home view is the one
  carrying data-default. Profile views are the other views of the profiles
  page.
- Elements are located in the page's stored HTML with html.parser, keeping
  each element's start and end offsets, so a planted change cuts or edits
  the exact markup of that element and nothing else.
"""
import datetime
import hashlib
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from html.parser import HTMLParser

CHECK = "skills/weekly-digest/digest_check.py"
DIGEST_PAGE = "docs/examples/groundline-digest-page.html"
PROFILES_PAGE = "docs/examples/groundline-profiles-page.html"
STORIES_PAGE = "docs/examples/groundline-stories-page.html"
DIGEST = "docs/examples/groundline-weekly-digest.md"
PROFILES_DIR = "docs/examples/groundline-profiles"
EDITION_VIEW = "week-2026-11-30"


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


# ------------------------------------------------------------ parity check

def parity(root, source, rendered, view):
    """Run the parity check. Returns (passed, output). `source` and
    `rendered` are absolute paths."""
    check = path(root, CHECK)
    if not os.path.isfile(check):
        raise Fail(f"{CHECK} is missing")
    try:
        p = subprocess.run([sys.executable, "-I", "-B", check, "parity", source,
                            "--rendered", rendered, "--view", view],
                           cwd=root, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return False, "timed out"
    out = (p.stdout + p.stderr).strip()
    ok = p.returncode == 0 and re.search(r"(?m)^PASS\b", p.stdout) is not None
    return ok, out


def short(out, n=600):
    out = out.strip()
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

    def iter(self):
        yield self
        for c in self.children:
            if isinstance(c, Node):
                yield from c.iter()

    def text(self):
        out = []
        for c in self.children:
            if isinstance(c, Node):
                if c.tag not in ("script", "style", "svg"):
                    out.append(" " + c.text() + " ")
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

    def _close(self, n, end):
        n.end = end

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


def views(doc):
    return [n for n in doc.iter() if n.tag != "#root" and "data-view" in n.attrs]


def view(doc, key, page):
    vs = [n for n in views(doc) if n.attrs.get("data-view") == key]
    if not vs:
        raise Fail(f"{page} has no view data-view=\"{key}\"")
    return vs[0]


def profile_keys(doc):
    return [n.attrs["data-view"] for n in views(doc)
            if "data-default" not in n.attrs and n.attrs.get("data-view")]


def inside(n, v):
    return any(a is v for a in n.ancestors())


def cut(raw, n):
    return raw[:n.start] + raw[n.end:]


# ----------------------------------------------------- planting changes

class Scratch:
    """A temp folder outside <pr_root>, removed on exit."""

    def __enter__(self):
        self.dir = tempfile.mkdtemp(prefix="cpp-")
        return self

    def write(self, name, text):
        p = os.path.join(self.dir, name)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
        return p

    def __exit__(self, *a):
        shutil.rmtree(self.dir, ignore_errors=True)


# ----------------------------------------------------- visible text

class Visible(HTMLParser):
    SKIP = {"script", "style", "svg"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.depth = 0
        self.out = []

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.depth += 1
        self.out.append(" ")

    def handle_startendtag(self, tag, attrs):
        self.out.append(" ")

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.depth:
            self.depth -= 1
        self.out.append(" ")

    def handle_data(self, data):
        if not self.depth:
            self.out.append(data)


VERSION = re.compile(r"\bv?\d+\.\d+\.\d+\b")


def visible_text(raw):
    """The page's stored visible text: script, style and svg content and
    comments dropped, every tag a word break, entities decoded, whitespace
    collapsed, every plugin version (N.N.N, with or without v) read as vX.
    Hidden views are kept."""
    p = Visible()
    p.feed(raw)
    p.close()
    t = norm(html.unescape("".join(p.out)))
    return VERSION.sub("vX", t)


def fingerprint(raw):
    return hashlib.sha256(visible_text(raw).encode("utf-8")).hexdigest()


# ----------------------------------------------------- profile points (C4, C8)


MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]


def stored_points(text):
    """The points of a stored profile: every `### title` block, with the
    section (`## ` heading, emoji and marks dropped) it sits in and its
    `- Key: value` parts. Returns a list of dicts with keys section, title,
    parts (dict)."""
    points, section, cur = [], None, None
    for line in text.splitlines():
        if line.startswith("## "):
            section = norm(re.sub(r"^[^A-Za-z0-9]+", "", line[3:]))
            cur = None
        elif line.startswith("### "):
            cur = {"section": section, "title": norm(line[4:]), "parts": {}}
            points.append(cur)
        elif cur is not None:
            m = re.match(r"^- ([A-Za-z/ -]+):\s*(.*)$", line)
            if m:
                cur["parts"][m.group(1).strip()] = m.group(2).strip()
    return points


def dated_points(text):
    """Stored points that hold a `- Dated: YYYY-MM-DD` part, with the date,
    whether their source is a link, their origin and their first source's
    name (link text, or the plain text up to the first comma or semicolon)."""
    out = []
    for p in stored_points(text):
        d = p["parts"].get("Dated", "")
        m = re.match(r"^(\d{4})-(\d{2})-(\d{2})$", d)
        if not m:
            continue
        src = p["parts"].get("Sources", "")
        names = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", src)
        first = norm(re.split(r"[,;]", names)[0]) if names else ""
        p.update(date=datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3))),
                 linked="](" in src, origin=p["parts"].get("Origin", ""), source=first)
        out.append(p)
    return out


def date_pattern(d):
    """A regex for date d in any reasonable reader form: 25 Nov 2026,
    25 November 2026, Nov 25, 2026, November 25 2026, 2026-11-25,
    25/11/2026, 25.11.2026 (day with or without a leading zero)."""
    day = rf"0?{d.day}"
    full = MONTHS[d.month - 1]
    mon = rf"(?:{full}|{full[:3]}\.?|{full[:4]}\.?)"
    y = str(d.year)
    forms = [rf"{day}\s+{mon},?\s+{y}", rf"{mon}\s+{day},?\s+{y}",
             rf"{y}-{d.month:02d}-{d.day:02d}", rf"{day}[/.]0?{d.month}[/.]{y}"]
    return r"(?<![\w-])(?:" + "|".join(forms) + r")(?![\w-])"


def shows_date(text, d):
    """True if text shows date d other than as a Read date."""
    pat = date_pattern(d)
    t = re.sub(r"(?i)\bRead:?\s+" + pat, " ", text)
    return re.search(r"(?i)" + pat, t) is not None


def point_on_page(v, p, page):
    """Locate a stored point in a profile view, by the text it holds.
    Section: the <section> or class "sec" element inside the view whose text
    starts with the stored section name. Point: the innermost element in it
    holding the point's title, its origin and its first source name. Source
    line: the innermost element inside the point holding the origin and the
    first source name. Returns (point, source_line). Raises Fail if not
    found."""
    secs = [n for n in v.iter() if n is not v and (n.tag == "section" or "sec" in n.classes())
            and n.text().startswith(p["section"])]
    if not secs:
        raise Fail(f"{page}: section {p['section']!r} not found in view {v.attrs.get('data-view')}")
    sec = min(secs, key=lambda n: n.end - n.start)
    words = [w for w in (p["origin"], p["source"]) if w]
    cands = [n for n in sec.iter() if p["title"] in n.text() and all(w in n.text() for w in words)]
    if not cands:
        raise Fail(f"{page}: point {p['title']!r} (with {words}) not found in section {p['section']!r} "
                   f"of view {v.attrs.get('data-view')}")
    pt = min(cands, key=lambda n: n.end - n.start)
    if not words:
        return pt, pt
    lines = [n for n in pt.iter() if all(w in n.text() for w in words)]
    line = min(lines, key=lambda n: n.end - n.start)
    return pt, line
