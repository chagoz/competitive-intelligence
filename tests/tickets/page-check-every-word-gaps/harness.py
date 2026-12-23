"""Shared helpers for the page-check-every-word-gaps ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser.

The tests read their pages and stored sources from fixtures/ beside the
tests (this folder's own copies of the example pages, invented Groundline
data), never from <pr_root>, so a build cannot change what they judge.
They run <pr_root>'s parity check on copies written to a temp folder
outside <pr_root>, which is removed afterwards.

A planted change is an exact text replacement inside one view of a copy of
a page: the old text must occur inside the element carrying
data-view="<key>", and the occurrence picked (the first by default) is
replaced there only. If the old text is not found the test fails, so a test
never passes on a page it could not plant.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from html.parser import HTMLParser

CHECK = "skills/weekly-digest/digest_check.py"
HERE = os.path.dirname(os.path.abspath(__file__))
FIXTURES = os.path.join(HERE, "fixtures")

# The fixture pairs: (stored source, page, view key).
DIGEST = ("weekly-digest.md", "digest-page.html", "week-2026-11-30")
FLASH = ("flash-report.md", "flash-page.html",
         "flash-2026-12-09-who-checks-claims-before-a-designer-publishes")
MONTHLY = ("monthly-review.md", "monthly-page.html", "month-2026-11")
INKHAUS = ("profile-inkhaus.md", "profiles-page.html", "inkhaus")
SORREL = ("profile-sorrel.md", "profiles-page.html", "sorrel")
# For C4: the two profile views whose story name carries data-full.
BRANDSURE = ("profile-brandsure.md", "profiles-page.html", "brandsure")
CLAIMWISE = ("profile-claimwise.md", "profiles-page.html", "claimwise")
PAIRS = {"digest": DIGEST, "flash": FLASH, "monthly": MONTHLY, "inkhaus": INKHAUS, "sorrel": SORREL,
         "brandsure": BRANDSURE, "claimwise": CLAIMWISE}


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


def read_abs(p):
    try:
        with open(p, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read {p}: {e}")


def fixture(name):
    return read_abs(os.path.join(FIXTURES, name))


def short(out, n=300):
    out = " ".join((out or "").split())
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

    def iter(self):
        yield self
        for c in self.children:
            if isinstance(c, Node):
                yield from c.iter()


class Builder(HTMLParser):
    def __init__(self, raw):
        super().__init__(convert_charrefs=True)
        self.raw = raw
        self.lines = [0] + [m.end() for m in re.finditer("\n", raw)]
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


def view_span(raw, key):
    """(start, end) offsets of the element carrying data-view="key"."""
    for n in parse(raw).iter():
        if n.attrs.get("data-view") == key:
            return n.start, n.end
    raise Fail(f"no view {key} on the page")


def plant(raw, key, old, new, nth=0):
    """Replace the nth occurrence of old inside view key with new."""
    s, e = view_span(raw, key)
    at = s
    for _ in range(nth + 1):
        at = raw.find(old, at, e)
        if at < 0:
            raise Fail(f"cannot plant: '{old[:70]}' not found (occurrence {nth + 1}) in view {key}")
        at_found = at
        at += len(old)
    return raw[:at_found] + new + raw[at_found + len(old):]


def count_in_view(raw, key, text):
    s, e = view_span(raw, key)
    return raw.count(text, s, e)


# ------------------------------------------------------------ the check

def run_parity(root, source_path, page_path, view):
    check = os.path.join(root, CHECK)
    if not os.path.isfile(check):
        raise Fail(f"{CHECK} is missing")
    try:
        p = subprocess.run([sys.executable, "-I", "-B", check, "parity", source_path, "--rendered",
                            page_path, "--view", view], cwd=root, capture_output=True, text=True,
                           timeout=120)
    except subprocess.TimeoutExpired:
        return False, "timed out"
    out = p.stdout + p.stderr
    ok = p.returncode == 0 and re.search(r"(?m)^PASS\b", out) is not None
    return ok, out


class Scratch:
    """A temp folder outside <pr_root>, removed on exit."""

    def __enter__(self):
        self.dir = tempfile.mkdtemp(prefix="pcewg-")
        return self

    def write(self, name, text):
        p = os.path.join(self.dir, name)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
        return p

    def __exit__(self, *a):
        shutil.rmtree(self.dir, ignore_errors=True)


def judge(root, cases):
    """cases: [(label, pair name, [(old, new, nth)])]. For each pair used,
    the unmodified copy must pass; each planted copy must fail. Every case
    is run and reported, even when a baseline fails."""
    errors = []
    used = []
    for _, pair, _ in cases:
        if pair not in used:
            used.append(pair)
    with Scratch() as sc:
        src_paths = {}
        pages = {}
        for pair in used:
            src, page, view = PAIRS[pair]
            src_paths[pair] = sc.write(pair + "-" + src, fixture(src))
            pages[pair] = fixture(page)
            ok, out = run_parity(root, src_paths[pair], sc.write(pair + "-base-" + page, pages[pair]), view)
            if not ok:
                errors.append(f"baseline: the unmodified {page} view {view} does not pass parity against {src}: {short(out)}")
        for i, (label, pair, edits) in enumerate(cases):
            src, page, view = PAIRS[pair]
            try:
                raw = pages[pair]
                for old, new, nth in edits:
                    raw = plant(raw, view, old, new, nth)
            except Fail as e:
                errors.append(f"({label}) {e}")
                continue
            p = sc.write(f"case{i}-{page}", raw)
            ok, out = run_parity(root, src_paths[pair], p, view)
            if ok:
                errors.append(f"({label}) on {page} view {view}: the planted change passes parity; it must fail")
    return errors


def edit(old, new, nth=0):
    return (old, new, nth)


def judge_faithful(root, cases):
    """cases: [(label, pair name, [(old, new, nth)])]. Each planted copy is
    a faithful form of the page kit and must pass parity."""
    errors = []
    with Scratch() as sc:
        for i, (label, pair, edits) in enumerate(cases):
            src, page, view = PAIRS[pair]
            try:
                raw = fixture(page)
                for old, new, nth in edits:
                    raw = plant(raw, view, old, new, nth)
            except Fail as e:
                errors.append(f"({label}) {e}")
                continue
            sp = sc.write(f"faithful{i}-{src}", fixture(src))
            ok, out = run_parity(root, sp, sc.write(f"faithful{i}-{page}", raw), view)
            if not ok:
                errors.append(f"({label}) on {page} view {view}: a faithful kit form does not pass parity; it must pass: {short(out)}")
    return errors
