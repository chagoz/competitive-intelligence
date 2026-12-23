"""Shared helpers for the data-never-edited-to-pass ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. The page check is run from <pr_root>; the stored
profile and its page are this folder's fixtures (invented, Groundline
world). A test that plants a change writes its page copy in a temp folder
outside <pr_root> and removes it. The stored profile is never changed.

How the tests find things (stated in criteria.md, Reading chosen):
- The profile: fixtures/profile-brandsure.md, an old-form profile whose
  Reality check holds one source line that joins two tagged sources with
  " · " (backtick chips, markdown links).
- Its page: fixtures/profile-page.html, a Claude page with a home view and
  a profile view keyed by the competitor id (brandsure), not drawn by the
  page kit (no <section class="sec"> in the view), so the check's older
  comparison applies. The page draws the source line faithfully: chips as
  plain words, links as anchors with the link text, " · " kept.
- The drawn source line is the <p> of that view that holds "bounded
  absence".
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

CHECK = "skills/weekly-digest/digest_check.py"
HERE = os.path.dirname(os.path.abspath(__file__))
PROFILE = os.path.join(HERE, "fixtures", "profile-brandsure.md")
PAGE = os.path.join(HERE, "fixtures", "profile-page.html")
VIEW = "brandsure"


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


def read_file(p):
    try:
        with open(p, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read {p}: {e}")


def read(root, rel):
    return read_file(os.path.join(root, rel))


def short(out, n=600):
    out = (out or "").strip()
    return out if len(out) <= n else out[:n] + " ..."


def source_line(profile):
    """The stored source line: the one body line holding 'bounded absence'."""
    ls = [l for l in profile.splitlines() if "bounded absence" in l]
    if len(ls) != 1:
        raise Fail(f"fixture profile: expected one source line with 'bounded absence', found {len(ls)}")
    l = ls[0]
    if l.count(" · ") != 1 or len(re.findall(r"`(?:Self-declared|Independent)`", l)) != 2 or len(re.findall(r"\]\(https?://", l)) != 2:
        raise Fail("fixture profile: the source line is not two tagged sources with links joined by ' · ': " + l)
    return l


def drawn_line(page):
    """(start, end) of the drawn source line's <p> in the page."""
    m = re.search(r"(?s)<p>(?:(?!</p>).)*bounded absence(?:(?!</p>).)*</p>", page)
    if not m:
        raise Fail("fixture page: no <p> holding 'bounded absence'")
    return m.span()


def replace_in_line(page, old, new):
    a, b = drawn_line(page)
    line = page[a:b]
    if line.count(old) < 1:
        raise Fail(f"fixture page: the drawn source line has no '{old}'")
    return page[:a] + line.replace(old, new, 1) + page[b:]


def parity(root, profile, rendered, view=VIEW):
    check = os.path.join(root, CHECK)
    if not os.path.isfile(check):
        raise Fail(f"{CHECK} is missing")
    try:
        p = subprocess.run([sys.executable, "-I", "-B", check, "parity", profile,
                            "--rendered", rendered, "--view", view],
                           cwd=root, capture_output=True, text=True, timeout=120)
    except subprocess.TimeoutExpired:
        return False, "timed out"
    out = p.stdout + p.stderr
    return p.returncode == 0 and re.search(r"(?m)^PASS\b", out) is not None, out


class Scratch:
    """A temp folder outside <pr_root>, removed on exit."""

    def __enter__(self):
        self.dir = tempfile.mkdtemp(prefix="dne-")
        return self

    def write(self, name, body):
        p = os.path.join(self.dir, name)
        with open(p, "w", encoding="utf-8") as f:
            f.write(body)
        return p

    def __exit__(self, *a):
        shutil.rmtree(self.dir, ignore_errors=True)
