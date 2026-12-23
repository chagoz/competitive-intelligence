"""Shared helpers for the first-page-publishes ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network. Files are read from <pr_root>; fixtures are read from fixtures/
beside the tests, never from <pr_root>. Pages are opened in a headless
Chrome or Chromium (C3), writing only to a temp folder outside <pr_root>.

How the tests find things (stated in criteria.md, Reading chosen):
- Section 11 "Publishing profiles" of rules/operating-rules.md: from the
  line starting "**Publishing profiles.**" to the next line starting
  "**Mixed backends.**" (or the next heading). Its Claude Artifact part is
  the bullet starting "- Claude Artifact" plus every paragraph or bullet
  of the block that names "Claude Artifact" or "profiles page".
- The adapter note: every paragraph of templates/read-layer-adapters.md
  that starts "**Claude Artifact" (the page paragraph, profile view,
  output page and any new one), plus any paragraph naming "profiles page".
- The Share this page once message: the fenced block in
  rules/operating-rules.md whose first line holds "Share this page once".
"""
import glob
import html as htmlmod
import os
import re
import shutil
import subprocess
import sys
import tempfile
from html.parser import HTMLParser

RULES = "rules/operating-rules.md"
ADAPTERS = "templates/read-layer-adapters.md"
README = "README.md"
SHARING_DOC = "docs/using-the-system.md"
KIT_JS = "templates/page-kit/kit.js"
PROFILES_PAGE = "docs/examples/groundline-profiles-page.html"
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
        shown = errors[:40]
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


def read_fixture(name):
    with open(os.path.join(FIXTURES, name), encoding="utf-8") as f:
        return f.read()


def norm(s):
    return " ".join(s.split())


# ------------------------------------------------------------ method text

def paragraphs(text):
    """Blocks split on blank lines; a bullet list is split per bullet."""
    out = []
    for block in re.split(r"\n\s*\n", text):
        cur = []
        for line in block.splitlines():
            if re.match(r"^\s*[-*]\s+|^\s*\d+\.\s+", line) and cur:
                out.append(norm(" ".join(cur)))
                cur = []
            cur.append(line)
        if cur:
            out.append(norm(" ".join(cur)))
    return [p for p in out if p]


def sentences(par):
    """A paragraph split into sentences: after . ! ? or a colon, before a
    capital, a backtick, a bold mark or an opening bracket."""
    plain = par.replace("**", "")
    return [s.strip() for s in re.split(r"(?<=[.!?:])\s+(?=[A-Z`(\[])", plain) if s.strip()]


def publishing_profiles(root):
    """The text of section 11, Publishing profiles, in rules/operating-rules.md."""
    text = read(root, RULES)
    m = re.search(r"^\*\*Publishing profiles\.\*\*", text, re.M)
    if not m:
        raise Fail(f"{RULES} has no paragraph starting **Publishing profiles.**")
    rest = text[m.start():]
    end = re.search(r"^\*\*Mixed backends\.\*\*|^#{1,6} ", rest[1:], re.M)
    return rest[: end.start() + 1] if end else rest


def rules_claude_units(root):
    """The Claude Artifact part of Publishing profiles: its bullet and any
    paragraph of the block naming Claude Artifact or the profiles page."""
    out = []
    for p in paragraphs(publishing_profiles(root)):
        if p.startswith("|"):
            continue
        if re.match(r"^[-*]\s+Claude Artifact", p) or re.search(r"Claude Artifact|profiles page", p, re.I):
            out.append(p)
    if not out:
        raise Fail(f"{RULES} Publishing profiles has no Claude Artifact bullet")
    return out


def adapter_claude_units(root):
    out = []
    for p in paragraphs(read(root, ADAPTERS)):
        if p.startswith("|"):
            continue  # a table row is a layout cell, not method text
        if p.startswith("**Claude Artifact") or re.search(r"profiles page", p, re.I):
            out.append(p)
    if not any(p.startswith("**Claude Artifact, profile view") for p in out):
        raise Fail(f"{ADAPTERS} has no paragraph starting **Claude Artifact, profile view.**")
    return out


def find_sentence(units, *patterns):
    """The first sentence of units that matches every pattern (case ignored)."""
    for p in units:
        for s in sentences(p):
            if all(re.search(x, s, re.I) for x in patterns):
                return s
    return None


# -------------------------------------------------- Share this page once

def share_once_block(root):
    text = read(root, RULES)
    blocks = re.findall(r"^```[^\n]*\n(.*?)^```", text, re.M | re.S)
    found = [b for b in blocks if b.strip() and "Share this page once" in b.strip().splitlines()[0]]
    if not found:
        raise Fail(f"{RULES} has no fenced message block whose title is 'Share this page once'")
    if len(found) > 1:
        raise Fail(f"{RULES} has {len(found)} fenced blocks titled 'Share this page once'; expected one")
    return found[0]


def github_slug(heading):
    s = heading.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def anchors(root, rel):
    """The GitHub anchors of the headings of <rel>, and its <a name|id> anchors."""
    text = read(root, rel)
    out = set()
    fence = False
    for line in text.splitlines():
        if re.match(r"^\s*```", line):
            fence = not fence
            continue
        m = None if fence else re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
        if m:
            out.add(github_slug(re.sub(r"[*_`]", "", m.group(1))))
    for m in re.finditer(r"<a\s+(?:name|id)=\"([^\"]+)\"", text):
        out.add(m.group(1))
    return out


def readme_anchors(root):
    return anchors(root, README)


# ----------------------------------------------------------- the browser

def _browser():
    names = ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome")
    for n in names:
        p = shutil.which(n)
        if p:
            return p
    roots = [os.environ.get("PLAYWRIGHT_BROWSERS_PATH") or "", "/opt/pw-browsers", "/ms-playwright"]
    try:
        import pwd
        roots.append(os.path.join(pwd.getpwuid(os.getuid()).pw_dir, ".cache", "ms-playwright"))
    except (ImportError, KeyError):
        pass
    for r in roots:
        if not r:
            continue
        for pat in ("chromium-*/chrome-linux*/chrome", "chromium_headless_shell-*/chrome-linux*/headless_shell"):
            hits = sorted(glob.glob(os.path.join(r, pat)))
            if hits:
                return hits[-1]
    return None


def render(page_html):
    """Open page_html in a headless browser, let its scripts run, and return
    the DOM as it stands after the page opened."""
    exe = _browser()
    tmp = tempfile.mkdtemp(prefix="fpp-")
    try:
        path = os.path.join(tmp, "page.html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(page_html)
        url = "file://" + path
        if exe:
            cmd = [exe, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-first-run",
                   "--no-default-browser-check", "--disable-background-networking",
                   "--disable-component-update", "--disable-extensions", "--disable-sync",
                   "--user-data-dir=" + os.path.join(tmp, "profile"),
                   "--virtual-time-budget=3000", "--dump-dom", url]
            try:
                p = subprocess.run(cmd, capture_output=True, text=True, timeout=120,
                                   env=dict(os.environ, HOME=tmp))
            except subprocess.TimeoutExpired:
                raise Fail("the headless browser timed out opening the page")
            if p.returncode == 0 and "<" in p.stdout:
                return p.stdout
            raise Fail(f"the headless browser could not open the page (exit {p.returncode}): {p.stderr[-300:]}")
        node = shutil.which("node")
        if node:
            js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
                  "const p=await b.newPage();await p.goto(process.argv[1]);await p.waitForTimeout(1500);"
                  "process.stdout.write(await p.evaluate(()=>document.documentElement.outerHTML));"
                  "await b.close()})().catch(e=>{console.error(String(e));process.exit(2)})")
            p = subprocess.run([node, "-e", js, url], capture_output=True, text=True, timeout=180)
            if p.returncode == 0 and "<" in p.stdout:
                return p.stdout
        raise Fail("no headless Chrome or Chromium found to open the page (PATH, PLAYWRIGHT_BROWSERS_PATH, "
                   "or node with playwright)")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


class Page(HTMLParser):
    """The links of a page and its text outside scripts and styles.
    links: [(href, classes, text)] of every <a> holding an href."""

    def __init__(self, raw):
        super().__init__(convert_charrefs=True)
        self.links = []
        self.text_parts = []
        self._open = []  # stack of [href, classes, [text]] for open <a href>
        self._skip = 0
        self.ids = set()
        self.views = set()
        self.feed(raw)
        self.close()
        self.text = norm(" ".join(self.text_parts))

    def handle_starttag(self, tag, attrs):
        a = dict((k, v or "") for k, v in attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if "data-view" in a:
            self.views.add(a["data-view"])
        if tag in ("script", "style"):
            self._skip += 1
        if tag == "a" and "href" in a:
            self._open.append([a["href"], a.get("class", "").split(), []])
        elif tag == "a":
            self._open.append(None)

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self._skip:
            self._skip -= 1
        if tag == "a" and self._open:
            x = self._open.pop()
            if x is not None:
                self.links.append((x[0], x[1], norm(" ".join(x[2]))))

    def handle_data(self, data):
        if self._skip:
            return
        self.text_parts.append(data)
        for x in self._open:
            if x is not None:
                x[2].append(data)


def hash_links(page, view):
    """The links of a page whose address is '#<view>'."""
    return [l for l in page.links if l[0] == "#" + view]
