"""Shared helpers for the page-refresh-editions ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. Files are read from <pr_root>; every script the tests
run is <pr_root>'s own copy (or a temp copy of <pr_root>), started as
`python3 -I -B <script> ...` with that root as the working folder. Whatever a
test writes goes to a temp folder outside <pr_root>, removed after.

Fixtures are this folder's own copies (fixtures/old-pages/), never
<pr_root>'s, so a build cannot change what they judge. Every name in them is
invented (Groundline world, docs/examples/). Where each came from:
- digest-page-kit2.html: a digest page as page kit 2 built it, made at main
  34e347f. Head: <meta name="ci-page-kit" content="2">; styles and script are
  templates/page-kit/fonts.css, kit.css, kit.js and icons.html at 338e742
  (the last kit 2 commit, second parent of ee05035), plus one old style rule
  (.ci-kit2-band) and one old script line (ciKit2) the current kit does not
  have. Header: the older header with the Download PDF icon and the Share
  menu (docs/examples/groundline-digest-page.html at 99b4178), its
  Competitors link holding a real address (PROFILES_ADDRESS), Stories
  holding the placeholder [stories page address]. data-address holds
  DIGEST_ADDRESS. Home view: an older wording with a static edition row in
  data-home. Editions, in this order: the flash view of
  docs/examples/groundline-flash-page.html, the monthly view of
  groundline-monthly-page.html, the weekly view of
  groundline-digest-page.html (all at main 34e347f; its title renumbered
  #27), and week-2026-05-25, a short weekly written for this fixture: the
  edition whose stored file has been archived (outputs/ archive, more than
  six months old), kept on the page all the same.
- digest-page-no-meta.html: the same page with its ci-page-kit meta removed
  (a kit-built page from before kit versions; counts as kit 1).
- stories-page-kit2.html: docs/examples/groundline-stories-page.html at main
  34e347f, rebuilt the same way (kit 2 meta, styles and script, the old
  rule and line, the older header), data-address STORIES_ADDRESS, header
  brand and Latest edition holding DIGEST_ADDRESS, Competitors the
  placeholder [profiles page address].
- profiles-page-cobalt.html: the profiles page from before the design
  system (no meta, a .strip header, --cobalt, no <div class="page" kit
  structure), copied from tests/tickets/page-refresh/fixtures/old-page/.
- profiles-page.html: docs/examples/groundline-profiles-page.html at main
  34e347f, unchanged (a kit-built profiles page with no meta; it also holds
  a table.sty, inside profile views).
"""
import html as htmlmod
import os
import re
import shutil
import subprocess
import sys
import tempfile
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.join(HERE, "fixtures", "old-pages")
DIGEST_KIT2 = os.path.join(FIX, "digest-page-kit2.html")
DIGEST_NO_META = os.path.join(FIX, "digest-page-no-meta.html")
STORIES_KIT2 = os.path.join(FIX, "stories-page-kit2.html")
COBALT = os.path.join(FIX, "profiles-page-cobalt.html")
PROFILES = os.path.join(FIX, "profiles-page.html")

REFRESH = "scripts/refresh-page.py"
RUN_CHECKS = "scripts/run-checks.py"
VERSION = "templates/page-kit/VERSION"
UPGRADES = "templates/page-kit/upgrades.py"
SNIPPETS = "templates/page-kit/snippets.html"
KIT_CSS = "templates/page-kit/kit.css"
KIT_JS = "templates/page-kit/kit.js"
RULES = "rules/operating-rules.md"
SKILL = "skills/weekly-digest/SKILL.md"
EXAMPLE = {"digest": "docs/examples/groundline-digest-page.html",
           "stories": "docs/examples/groundline-stories-page.html"}

# The invented addresses the fixtures hold.
DIGEST_ADDRESS = "https://claude.ai/artifact/7c2e4a91-3b5d-4f60-9e18-2d4c6b8a0f37"
PROFILES_ADDRESS = "https://claude.ai/artifact/1a9d3f6e-8c24-4b7a-a5e0-6f3b2d9c4e81"
STORIES_ADDRESS = "https://claude.ai/artifact/e4b8c2d0-5f19-4a3e-8d76-9c1a0b3f5e62"

# What only the old page's own style and script hold.
OLD_MARKS = ["ci-kit2-band", "ciKit2"]
VIEW_ATTRS = ("data-kind", "data-published", "data-by", "data-version")
HEADER_LINKS = ("brand", "Latest edition", "Competitors", "Stories")

META = re.compile(r'(?is)<meta\b[^>]*\bname\s*=\s*["\']ci-page-kit["\'][^>]*>')
META_CONTENT = re.compile(r'(?is)\bcontent\s*=\s*["\']([^"\']*)["\']')

NO_MESSAGE = re.compile(
    r"(?i)\bno (?:operator )?message\b|\bno message to the operator\b|\bwithout (?:a |any )?(?:message|telling|asking)\b"
    r"|\bnever (?:tells|asks|messages)\b|\bdoes not (?:tell|ask|message)\b|\bnothing is (?:said|sent) to the operator\b"
    r"|\bsilently\b")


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


def read_file(p):
    try:
        with open(p, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read {p}: {e}")


def read(root, rel):
    try:
        with open(path(root, rel), encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read {rel}: {e}")


def write(p, body):
    with open(p, "w", encoding="utf-8") as f:
        f.write(body)
    return p


def norm(s):
    return " ".join(s.split())


def short(out, n=900):
    out = (out or "").strip()
    return out if len(out) <= n else out[:n] + " ..."


def need_script(root, rel):
    if not os.path.isfile(path(root, rel)):
        raise Fail(f"{rel} is missing")


def run_script(root, args, timeout=300):
    """(exit code, stdout+stderr). Exit None when it timed out."""
    try:
        p = subprocess.run([sys.executable, "-I", "-B"] + args, cwd=root, capture_output=True,
                           text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None, f"timed out after {timeout}s"
    return p.returncode, (p.stdout + p.stderr)


def kit_version(root):
    """The whole number in templates/page-kit/VERSION."""
    if not os.path.isfile(path(root, VERSION)):
        raise Fail(f"{VERSION} is missing")
    v = read(root, VERSION).strip()
    if not re.fullmatch(r"\d+", v):
        raise Fail(f"{VERSION} holds {v!r}, not one whole number")
    return int(v)


def meta_version(page):
    """The content of <meta name="ci-page-kit"> in the head, or None."""
    head = re.split(r"(?i)</head>", page, maxsplit=1)[0]
    m = META.search(head)
    if not m:
        return None
    c = META_CONTENT.search(m.group(0))
    return c.group(1).strip() if c else ""


def first_line(out, word):
    """The first output line that starts with word, or None."""
    for line in (out or "").splitlines():
        if line.startswith(word):
            return line
    return None


# ------------------------------------------------------------ refresh-page.py

def refresh(root, src, out, timeout=300):
    """(exit code, output) of <root>'s refresh-page.py <src> <out>, run from <root>."""
    need_script(root, REFRESH)
    return run_script(root, [path(root, REFRESH), src, out], timeout=timeout)


def kept_errors(label, src_before, src, out, code, txt):
    """A refusal: exit 1, a KEPT line with a reason, no out.html, the old page untouched."""
    errs = []
    line = first_line(txt, "KEPT")
    if code != 1:
        errs.append(f"refresh-page.py on {label} exits {code}, not 1: {short(txt, 300)}")
    if not line or not re.match(r"KEPT\W+\w", line):
        errs.append(f"refresh-page.py on {label} prints no line starting KEPT with a reason: {short(txt, 300)}")
    if os.path.exists(out):
        errs.append(f"refresh-page.py on {label} wrote {os.path.basename(out)}; a kept page writes nothing")
    with open(src, "rb") as f:
        if f.read() != src_before:
            errs.append(f"refresh-page.py on {label} changed the old page itself")
    return errs


# ------------------------------------------------------------ HTML tree

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
BLOCK = {"address", "article", "aside", "blockquote", "br", "dd", "details", "div", "dl", "dt", "fieldset",
         "figcaption", "figure", "footer", "form", "h1", "h2", "h3", "h4", "h5", "h6", "header", "hr", "li",
         "main", "nav", "ol", "p", "pre", "section", "summary", "table", "tbody", "td", "tfoot", "th", "thead",
         "tr", "ul", "button", "caption"}


class Node:
    def __init__(self, tag, attrs, parent):
        self.tag = tag
        self.attrs = [(k, "" if v is None else v) for k, v in attrs]
        self.parent = parent
        self.children = []

    def get(self, name, default=None):
        for k, v in self.attrs:
            if k == name:
                return v
        return default

    def has(self, name):
        return any(k == name for k, _ in self.attrs)

    def classes(self):
        return (self.get("class") or "").split()

    def walk(self):
        yield self
        for c in self.children:
            if isinstance(c, Node):
                yield from c.walk()

    def ancestors(self):
        p = self.parent
        while p is not None:
            yield p
            p = p.parent


class _Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#root", [], None)
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.stack[-1])
        self.stack[-1].children.append(n)
        if tag not in VOID:
            self.stack.append(n)

    def handle_startendtag(self, tag, attrs):
        n = Node(tag, attrs, self.stack[-1])
        self.stack[-1].children.append(n)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def tree(page):
    p = _Tree()
    p.feed(page)
    p.close()
    return p.root


def text_of(node):
    """The visible words of an element: scripts and styles left out, block edges as spaces."""
    parts = []

    def go(n):
        for c in n.children:
            if isinstance(c, str):
                parts.append(c)
            elif c.tag in ("script", "style", "template"):
                continue
            else:
                if c.tag in BLOCK:
                    parts.append(" ")
                go(c)
                if c.tag in BLOCK:
                    parts.append(" ")
    go(node)
    return norm("".join(parts))


def shape(node, drop_link_href=True):
    """The element's markup as tokens: tags with sorted attributes, and words; <a> hrefs left out."""
    out = []

    def go(n):
        for c in n.children:
            if isinstance(c, str):
                t = norm(c)
                if t:
                    out.append(t)
            else:
                attrs = sorted((k, norm(v)) for k, v in c.attrs if not (drop_link_href and c.tag == "a" and k == "href"))
                out.append(("<" + c.tag, tuple(attrs)))
                go(c)
                out.append("</" + c.tag)
    out.append(("<" + node.tag, tuple(sorted((k, norm(v)) for k, v in node.attrs))))
    go(node)
    out.append("</" + node.tag)
    return out


def first_diff(a, b):
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            return f"at token {i}: {x!r} vs {y!r}"
    return f"one is longer ({len(a)} vs {len(b)} tokens)"


def views(root_node):
    """Every element with a data-view, in document order."""
    return [n for n in root_node.walk() if n.has("data-view")]


def find(root_node, tag, cls=None, **attrs):
    for n in root_node.walk():
        if n.tag != tag:
            continue
        if cls and cls not in n.classes():
            continue
        if any(n.get(k.replace("_", "-")) != v for k, v in attrs.items()):
            continue
        return n
    return None


def data_address(root_node):
    for n in root_node.walk():
        if n.has("data-address"):
            return n.get("data-address")
    return None


def header_links(hdr):
    """{brand|link text: href} of the links in a header."""
    out = {}
    for n in hdr.walk():
        if n.tag != "a":
            continue
        key = "brand" if "brand" in n.classes() else text_of(n)
        out.setdefault(key, n.get("href"))
    return out


def styles_and_scripts(page):
    st = "\n".join(re.findall(r"(?is)<style\b[^>]*>(.*?)</style>", page))
    sc = "\n".join(re.findall(r"(?is)<script\b[^>]*>(.*?)</script>", page))
    return st, sc


def is_real(href):
    return bool(href) and href.startswith("http")


def is_placeholder(href):
    return bool(href) and href.startswith("[") and href.rstrip().endswith("]")


# ------------------------------------------------------------ the refreshed page

def refreshed_errors(root, kind, old_path, new_path):
    """Everything the contract says of a page refresh-page.py wrote from old_path. kind: digest or stories."""
    errs = []
    old, new = read_file(old_path), read_file(new_path)
    n = kit_version(root)
    label = os.path.basename(old_path)

    mv = meta_version(new)
    if mv != str(n):
        errs.append(f"{label} refreshed: the head's ci-page-kit meta is {mv!r}, not the current VERSION {n}")

    st, sc = styles_and_scripts(new)
    if norm(read(root, KIT_CSS)) not in norm(st):
        errs.append(f"{label} refreshed: its styles do not hold the current {KIT_CSS}")
    if norm(read(root, KIT_JS)) not in norm(sc):
        errs.append(f"{label} refreshed: its script does not hold the current {KIT_JS}")
    for mark in OLD_MARKS:
        if mark in new:
            errs.append(f"{label} refreshed: the old page's own style or script ({mark}) is still on it")

    to, tn = tree(old), tree(new)
    ao, an = data_address(to), data_address(tn)
    if an != ao:
        errs.append(f"{label} refreshed: data-address is {an!r}, not the old page's {ao!r}")

    def kept(t):
        return [v for v in views(t) if not (kind == "digest" and v.get("data-view") == "home")]

    vo, vn = kept(to), kept(tn)
    ko = [(v.get("data-view"),) + tuple(v.get(a) for a in VIEW_ATTRS) for v in vo]
    kn = [(v.get("data-view"),) + tuple(v.get(a) for a in VIEW_ATTRS) for v in vn]
    if ko != kn:
        errs.append(f"{label} refreshed: the views (key, {', '.join(VIEW_ATTRS)}) are {kn}, not the old page's {ko} "
                    "in the same order")
    newby = {v.get("data-view"): v for v in vn}
    for v in vo:
        key = v.get("data-view")
        w = newby.get(key)
        if w is None:
            continue
        a, b = text_of(v), text_of(w)
        if a != b:
            i = next((i for i in range(min(len(a), len(b))) if a[i] != b[i]), min(len(a), len(b)))
            errs.append(f"{label} refreshed: view {key} does not read word for word as before; first difference "
                        f"at character {i}: old {a[max(0, i - 40):i + 40]!r}, new {b[max(0, i - 40):i + 40]!r}")

    ex = tree(read(root, EXAMPLE[kind]))
    if kind == "digest":
        homes = [v for v in views(tn) if v.get("data-view") == "home"]
        exhome = [v for v in views(ex) if v.get("data-view") == "home"]
        if len(homes) != 1:
            errs.append(f"{label} refreshed: {len(homes)} home views, not one")
        elif exhome and shape(homes[0], False) != shape(exhome[0], False):
            errs.append(f"{label} refreshed: the home view is not the current one of {EXAMPLE[kind]} "
                        f"({first_diff(shape(homes[0], False), shape(exhome[0], False))})")
        eds = find(tn, "div", id="editions")
        if eds is None:
            errs.append(f"{label} refreshed: no <div id=\"editions\">")
        else:
            outside = [v.get("data-view") for v in vn if eds not in list(v.ancestors())]
            if outside:
                errs.append(f"{label} refreshed: editions outside <div id=\"editions\">: {outside}")

    ho, hn, hx = find(to, "div", "hdr"), find(tn, "div", "hdr"), find(ex, "div", "hdr")
    if hn is None:
        errs.append(f"{label} refreshed: no header (div.hdr)")
    elif hx is None:
        errs.append(f"{EXAMPLE[kind]} has no header (div.hdr) to compare with")
    else:
        if shape(hn) != shape(hx):
            errs.append(f"{label} refreshed: the header is not the current kit's {kind} header of {EXAMPLE[kind]} "
                        f"({first_diff(shape(hn), shape(hx))})")
        lo, ln = header_links(ho) if ho is not None else {}, header_links(hn)
        for key in HEADER_LINKS:
            was = lo.get(key)
            if is_real(was) or is_placeholder(was):
                if ln.get(key) != was:
                    errs.append(f"{label} refreshed: header link {key!r} holds {ln.get(key)!r}, not the old page's {was!r}")
    return errs


def current_errors(root, label, page_path, scratch_dir):
    """refresh-page.py on a current page: exit 0, a CURRENT line, nothing written."""
    errs = []
    out = os.path.join(scratch_dir, "again-" + os.path.basename(page_path))
    code, txt = refresh(root, page_path, out)
    if code != 0 or not first_line(txt, "CURRENT"):
        errs.append(f"refresh-page.py on {label} exits {code} with no line starting CURRENT: {short(txt, 300)}")
    if os.path.exists(out):
        errs.append(f"refresh-page.py on {label} wrote a page; a current page writes nothing")
    return errs


def refresh_old(root, kind, src, scratch_dir, label):
    """Run refresh-page.py on a copy of an old fixture; check REFRESHED and the page. (errors, out path or None)."""
    work = os.path.join(scratch_dir, os.path.basename(src))
    shutil.copy(src, work)
    out = os.path.join(scratch_dir, "new-" + os.path.basename(src))
    code, txt = refresh(root, work, out)
    if code != 0 or not first_line(txt, "REFRESHED"):
        return [f"refresh-page.py on {label} exits {code} with no line starting REFRESHED: {short(txt, 400)}"], None
    if not os.path.isfile(out):
        return [f"refresh-page.py on {label} says REFRESHED but wrote no page"], None
    return refreshed_errors(root, kind, src, out), out


# ------------------------------------------------------------ rules text

def section_of(text, number):
    """The text of '## <number>. ...' up to the next level 2 heading."""
    m = re.search(r"(?ms)^## %d\.[^\n]*\n(.*?)(?=^## |\Z)" % number, text)
    return m.group(1) if m else None


def blocks(text):
    """Paragraphs: runs of non-blank lines."""
    return [b for b in re.split(r"\n\s*\n", text) if b.strip()]


def rule_errors(where, text, wants):
    """One paragraph naming refresh-page.py that matches every (name, regex) of wants."""
    paras = [b for b in blocks(text) if "refresh-page.py" in b]
    if not paras:
        return [f"{where} does not name refresh-page.py"]
    best = None
    for p in paras:
        missing = [name for name, rx in wants if not re.search(rx, p)]
        if best is None or len(missing) < len(best):
            best = missing
    if best:
        return [f"{where}: no paragraph naming refresh-page.py also says " + ", ".join(best)]
    return []


def rules_texts(root):
    """[(label, text)] for operating-rules.md section 11 and the weekly-digest SKILL.md."""
    s11 = section_of(read(root, RULES), 11)
    if s11 is None:
        raise Fail(f"{RULES} has no section 11")
    return [(f"{RULES} section 11", s11), (SKILL, read(root, SKILL))]


# ------------------------------------------------------------ temp folders

class Scratch:
    """A temp folder outside <pr_root>, removed on exit."""

    def __enter__(self):
        self.dir = tempfile.mkdtemp(prefix="page-refresh-editions-")
        return self

    def write(self, name, body):
        p = os.path.join(self.dir, name)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        return write(p, body)

    def __exit__(self, *a):
        shutil.rmtree(self.dir, ignore_errors=True)


def copy_repo(root, dst):
    """A copy of <pr_root> without .git and cache files."""
    shutil.copytree(root, dst, symlinks=True,
                    ignore=shutil.ignore_patterns(".git", "__pycache__", "*.pyc"))
    return dst


def add_upgrade(copy, version, body, func_name):
    """Append a step to the copy's upgrades.py: body defines func_name (or func_name is None); entry at version."""
    up = os.path.join(copy, UPGRADES)
    if not os.path.isfile(up):
        raise Fail(f"{UPGRADES} is missing")
    with open(up, "a", encoding="utf-8") as f:
        f.write("\n\n# Planted by tests/tickets/page-refresh-editions, on a temp copy only.\n")
        if body:
            f.write(body.rstrip() + "\n")
        f.write("UPGRADES[%d] = (%r, %s)\n" % (version, "planted step for a test", func_name or "None"))


def raise_version(copy, version):
    write(os.path.join(copy, VERSION), f"{version}\n")
