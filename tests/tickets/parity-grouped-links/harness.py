"""Shared helpers for the parity-grouped-links ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. Files are read from <pr_root>; a test that plants a
change writes its page copy in a temp folder outside <pr_root> and removes it.

How the tests find things (stated in criteria.md, Reading chosen):
- The weekly example: docs/examples/groundline-weekly-digest.md (stored)
  and docs/examples/groundline-digest-page.html (drawn), its weekly view
  (an element with data-view whose data-kind is weekly or whose key starts
  with week).
- The grouped row is the first <tr> of the first table with classes tb and
  cmp after the "Other competitors" eyebrow in that view whose first cell
  holds two or more links with class cn. Each link's href ends in
  "#<profile id>".
"""
import html as htmlmod
import os
import re
import shutil
import subprocess
import sys
import tempfile

CHECK = "skills/weekly-digest/digest_check.py"
WEEKLY_MD = "docs/examples/groundline-weekly-digest.md"
WEEKLY_PAGE = "docs/examples/groundline-digest-page.html"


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


def short(out, n=500):
    out = (out or "").strip()
    return out if len(out) <= n else out[:n] + " ..."


def weekly_view(raw):
    """(view key, offset of its start tag)."""
    for m in re.finditer(r"<[a-zA-Z][^>]*\bdata-view=\"([^\"]+)\"[^>]*>", raw):
        kind = re.search(r'data-kind="([^"]*)"', m.group(0))
        if (kind and kind.group(1).lower().startswith("week")) or m.group(1).lower().startswith("week"):
            return m.group(1), m.start()
    raise Fail(f"{WEEKLY_PAGE} has no weekly view (data-kind weekly or a key starting with week)")


def links(cell):
    """[dict(span, open (the <a ...> tag), name, href, cn)] of the links in a cell."""
    out = []
    for m in re.finditer(r"(?is)(<a\b[^>]*>)(.*?)</a>", cell):
        tag = m.group(1)
        cls = re.search(r'class="([^"]*)"', tag)
        href = re.search(r'href="([^"]*)"', tag)
        out.append(dict(span=m.span(), open=tag, name=htmlmod.unescape(re.sub(r"<[^>]+>", "", m.group(2))).strip(),
                        href=htmlmod.unescape(href.group(1)) if href else "",
                        cn=bool(cls and "cn" in cls.group(1).split())))
    return out


def grouped_cell(raw):
    """(offset of the grouped row's first cell content in raw, that content, its links)."""
    _, at = weekly_view(raw)
    m = re.compile(r"(?is)<p\b[^>]*class=\"[^\"]*\beyebrow\b[^\"]*\"[^>]*>\s*Other competitors\s*</p>").search(raw, at)
    if not m:
        raise Fail(f"{WEEKLY_PAGE}: the weekly view has no 'Other competitors' eyebrow")
    t = re.compile(r"(?is)<table\b[^>]*class=\"[^\"]*\btb\b[^\"]*\bcmp\b[^\"]*\"[^>]*>.*?</table>").search(raw, m.end())
    if not t:
        raise Fail(f"{WEEKLY_PAGE}: no table.tb.cmp after the Other competitors eyebrow")
    for r in re.finditer(r"(?is)<tr\b[^>]*>.*?</tr>", raw[t.start():t.end()]):
        c = re.search(r"(?is)<td\b[^>]*>(.*?)</td>", r.group(0))
        if not c:
            continue
        ls = [l for l in links(c.group(1)) if l["cn"]]
        if len(ls) >= 2:
            return t.start() + r.start() + c.start(1), c.group(1), ls
    raise Fail(f"{WEEKLY_PAGE}: no Other competitors row whose first cell holds two or more a.cn links")


def with_cell(raw, at, old, new):
    return raw[:at] + new + raw[at + len(old):]


def anchor(href):
    return href.split("#", 1)[1] if "#" in href else ""


def set_anchor(tag, profile_id):
    return re.sub(r'(href="[^"#]*#)[^"]*"', lambda m: m.group(1) + profile_id + '"', tag, count=1)


def parity(root, rendered, view):
    check = path(root, CHECK)
    if not os.path.isfile(check):
        raise Fail(f"{CHECK} is missing")
    try:
        p = subprocess.run([sys.executable, "-I", "-B", check, "parity", path(root, WEEKLY_MD),
                            "--rendered", rendered, "--view", view],
                           cwd=root, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return False, "timed out"
    out = p.stdout + p.stderr
    return p.returncode == 0 and re.search(r"(?m)^PASS\b", out) is not None, out


class Scratch:
    """A temp folder outside <pr_root>, removed on exit."""

    def __enter__(self):
        self.dir = tempfile.mkdtemp(prefix="pgl-")
        return self

    def write(self, name, body):
        p = os.path.join(self.dir, name)
        with open(p, "w", encoding="utf-8") as f:
            f.write(body)
        return p

    def __exit__(self, *a):
        shutil.rmtree(self.dir, ignore_errors=True)


def slug(name):
    """A profile id: the name lowercased, each run of other characters one hyphen."""
    return re.sub(r"[^a-z0-9]+", "-", htmlmod.unescape(name).lower()).strip("-")
