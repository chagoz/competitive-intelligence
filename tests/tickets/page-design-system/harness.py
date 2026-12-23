"""Shared helpers for the page-design-system ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. Every file is read from <pr_root>; nothing is written.

How the tests find things (stated in criteria.md):
- The shared style: every .css file named in a line of
  templates/read-layer-adapters.md that mentions "Claude", either as a path
  to a .css file or as a path to a folder holding .css files (searched
  recursively). Paths are repo-relative and may be in backticks or links.
  Files under docs/examples/ never count as the shared style.
- The pages: every .html file under docs/, except files inside the shared
  style's folders. Kinds: a digest or edition page (file name holds
  "digest", "edition", "weekly", "flash" or "monthly"), a profiles page
  ("profile") and a stories page ("stor"); one of each is required.
"""
import json
import os
import re
import sys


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


def read(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read {path}: {e}")


def rel(root, path):
    return os.path.relpath(path, root).replace(os.sep, "/")


def strip_comments(css):
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def norm_css(css):
    """Comments out, whitespace collapsed and dropped around punctuation, so
    a minified copy and a pretty copy compare equal."""
    css = strip_comments(css)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};:,>+~()])\s*", r"\1", css)
    css = css.replace(";}", "}")
    return css.strip()


# ---------------------------------------------------------------- shared style

PATH_TOKEN = re.compile(r"[A-Za-z0-9_.\-]+(?:/[A-Za-z0-9_.\-]+)+/?|[A-Za-z0-9_\-]+\.css")


def shared_style(root):
    """Return (css_files, folders). Raises Fail when none is found."""
    adapters = os.path.join(root, "templates", "read-layer-adapters.md")
    text = read(adapters)
    files, folders = set(), set()
    for line in text.splitlines():
        if "Claude" not in line:
            continue
        for tok in PATH_TOKEN.findall(line):
            tok = re.sub(r"^\./", "", tok).rstrip("./")
            p = os.path.realpath(os.path.join(root, tok))
            if not p.startswith(root + os.sep):
                continue
            r = rel(root, p)
            if r.startswith("docs/examples/") or r.startswith(".git/"):
                continue
            if os.path.isfile(p) and p.endswith(".css"):
                files.add(p)
                folders.add(os.path.dirname(p))
            elif os.path.isdir(p) and r not in (".", "docs", "templates", "scripts", "skills"):
                found = []
                for d, _, fs in os.walk(p):
                    found += [os.path.join(d, f) for f in fs if f.endswith(".css")]
                if found:
                    files.update(found)
                    folders.add(p)
    if not files:
        raise Fail("no shared style found: no line of templates/read-layer-adapters.md that mentions "
                   "Claude names a .css file, or a folder holding .css files, that exists in the repo")
    return sorted(files), sorted(folders)


def shared_css_text(root):
    files, _ = shared_style(root)
    return {f: read(f) for f in files}


# ----------------------------------------------------------------------- pages

KINDS = {
    "digest or edition": ("digest", "edition", "weekly", "flash", "monthly"),
    "profiles": ("profile",),
    "stories": ("stor",),
}


def pages(root, folders=None, errors=None):
    """Every .html under docs/ outside the shared style folders. When a kind
    is missing: added to errors if a list is given, else raises Fail."""
    if folders is None:
        try:
            _, folders = shared_style(root)
        except Fail:
            folders = []
    out = []
    for d, _, fs in os.walk(os.path.join(root, "docs")):
        for f in fs:
            if not f.lower().endswith(".html"):
                continue
            p = os.path.realpath(os.path.join(d, f))
            if any(p.startswith(x + os.sep) for x in folders):
                continue
            out.append(p)
    out.sort()
    missing = []
    for kind, keys in KINDS.items():
        if not any(any(k in os.path.basename(p).lower() for k in keys) for p in out):
            missing.append(kind)
    if missing:
        msg = ("docs/ has no example page for: " + ", ".join(missing)
               + " (found: " + (", ".join(rel(root, p) for p in out) or "none") + ")")
        if errors is not None:
            errors.append(msg)
            return out
        raise Fail("docs/ has no example page for: " + ", ".join(missing)
                   + " (found: " + (", ".join(rel(root, p) for p in out) or "none") + ")")
    return out


STYLE_RE = re.compile(r"<style\b[^>]*>(.*?)</style\s*>", re.S | re.I)
LINK_RE = re.compile(r"<link\b[^>]*>", re.I)


def page_styles(root, page, html):
    """Return (inline_css_list, linked_local_css_paths)."""
    inline = STYLE_RE.findall(html)
    linked = []
    for tag in LINK_RE.findall(html):
        if not re.search(r"rel\s*=\s*['\"]?stylesheet", tag, re.I):
            continue
        m = re.search(r"href\s*=\s*['\"]([^'\"]+)['\"]", tag, re.I)
        if not m or re.match(r"[a-z]+:", m.group(1), re.I) or m.group(1).startswith("//"):
            continue
        p = os.path.realpath(os.path.join(os.path.dirname(page), m.group(1).split("#")[0].split("?")[0]))
        if os.path.isfile(p):
            linked.append(p)
    return inline, linked


def effective_css(root, page, html):
    inline, linked = page_styles(root, page, html)
    return "\n".join(inline + [read(p) for p in linked])


def plugin_version(root):
    path = os.path.join(root, ".claude-plugin", "plugin.json")
    try:
        v = json.loads(read(path)).get("version")
    except ValueError as e:
        raise Fail(f"{path} is not valid JSON: {e}")
    if not v:
        raise Fail(f"{path} has no version")
    return v
