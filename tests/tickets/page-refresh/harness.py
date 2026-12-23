"""Shared helpers for the page-refresh ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. Files are read from <pr_root>; every script the tests
run is <pr_root>'s own copy, started as `python3 -I -B <script> ...` with
<pr_root> as the working folder. Whatever a test writes goes to a temp
folder outside <pr_root>, removed after.

Fixtures are this folder's own copies (fixtures/), never <pr_root>'s, so a
build cannot change what they judge. Every name in them is invented
(Groundline world):
- fixtures/old-page/profiles-page-cobalt.html: a profiles page built before
  kit versions (no ci-page-kit meta, a .strip header, --cobalt), the
  Groundline example as it stood at main 4065216.
- fixtures/old-profiles/: three old-form profiles (Tier and Tier rationale
  keys, Tier values, the old section headings, a five-column Signal
  history with Grade, certainty and marks as emoji).
- fixtures/expected/: the same three profiles as migrate-profiles.py must
  leave them (only the Renamed fields table's names changed).
- fixtures/current/: the nine Groundline example profiles, copied from
  docs/examples/groundline-profiles/ at main 20694c6 (current form).
"""
import html as htmlmod
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.join(HERE, "fixtures")
OLD_PAGE = os.path.join(FIX, "old-page", "profiles-page-cobalt.html")
OLD_PROFILES = os.path.join(FIX, "old-profiles")
EXPECTED = os.path.join(FIX, "expected")
CURRENT = os.path.join(FIX, "current")

PAGE_VERSION = "scripts/page-version.py"
PAGE_KIT = "scripts/page-kit.py"
RENDER = "scripts/render-profiles.py"
MIGRATE = "scripts/migrate-profiles.py"
CHECK_DATA = "scripts/check-data.py"
RUN_CHECKS = "scripts/run-checks.py"
PARITY = "skills/weekly-digest/digest_check.py"
VERSION = "templates/page-kit/VERSION"
CONTRACT = "docs/data-contract.md"
RULES = "rules/operating-rules.md"
ADAPTERS = "templates/read-layer-adapters.md"
SAMPLE = "tests/checks/check-data/pass/sample"

# An invented Claude page address, used as --address.
ADDRESS = "https://claude.ai/public/artifacts/5b1f0c3e-2a7d-4e9b-8c61-3f2d9a7e4b10"

META = re.compile(r'(?is)<meta\b[^>]*\bname\s*=\s*["\']ci-page-kit["\'][^>]*>')
META_CONTENT = re.compile(r'(?is)\bcontent\s*=\s*["\']([^"\']*)["\']')

# The old names of docs/data-contract.md, Renamed fields, as check-data.py could print them.
OLD_NAMES = [
    (r"(?i)\bAt a glance\b", "At a glance"),
    (r"(?i)\bChangelog since last scan\b", "Changelog since last scan"),
    (r"(?i)\bLatest moves?\b", "Latest move"),
    (r"(?i)\bWhat.s actually true\b", "What's actually true"),
    (r"\bGrade\b", "Grade"),
    (r"(?i)\btiers?\b", "Tier"),
]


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
    """(exit code, stdout+stderr, seconds). Exit None when it timed out."""
    t0 = time.monotonic()
    try:
        p = subprocess.run([sys.executable, "-I", "-B"] + args, cwd=root, capture_output=True,
                           text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None, f"timed out after {timeout}s", time.monotonic() - t0
    return p.returncode, (p.stdout + p.stderr), time.monotonic() - t0


# ------------------------------------------------------------ kit version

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


def set_meta(page, value):
    """The page with its ci-page-kit meta's content set to value."""
    return META.sub(lambda m: META_CONTENT.sub('content="%s"' % value, m.group(0)), page, count=1)


def page_version(root, page):
    """(exit code, output, verdict) where verdict is ('CURRENT'|'OLD', n or 'unknown') or None."""
    need_script(root, PAGE_VERSION)
    code, out, _ = run_script(root, [path(root, PAGE_VERSION), page], timeout=60)
    m = re.search(r"(?m)^(CURRENT|OLD) (\d+|unknown)\b", out or "")
    return code, out, ((m.group(1), m.group(2)) if m else None)


def build_page(root, scratch, body, name="built.html"):
    """A page freshly built by <pr_root>'s page-kit.py from body."""
    need_script(root, PAGE_KIT)
    b = scratch.write("body-" + name, body)
    out = os.path.join(scratch.dir, name)
    code, txt, _ = run_script(root, [path(root, PAGE_KIT), "page", b, out, "--title", "Competitors"], timeout=60)
    if code != 0 or not os.path.isfile(out):
        raise Fail(f"page-kit.py page failed (exit {code}): {short(txt)}")
    return out


# ------------------------------------------------------------ profiles

def copy_profiles(src, dst, names=None):
    os.makedirs(dst, exist_ok=True)
    for n in sorted(os.listdir(src)):
        if n.endswith(".md") and (names is None or n in names):
            shutil.copy(os.path.join(src, n), os.path.join(dst, n))
    return dst


def snapshot(folder):
    """{file name: bytes} of every file in folder."""
    out = {}
    for n in sorted(os.listdir(folder)):
        p = os.path.join(folder, n)
        if os.path.isfile(p):
            with open(p, "rb") as f:
                out[n] = f.read()
    return out


def migrate(root, folder, write_flag):
    need_script(root, MIGRATE)
    args = [path(root, MIGRATE), folder] + (["--write"] if write_flag else [])
    code, out, _ = run_script(root, args, timeout=120)
    return code, out


def render(root, folder, out_page, address=ADDRESS, timeout=300):
    need_script(root, RENDER)
    code, out, secs = run_script(root, [path(root, RENDER), folder, out_page, "--address", address], timeout=timeout)
    return code, out, secs


def parity(root, md, page, view):
    """(passed, output): digest_check.py parity <md> --rendered <page> --view <view>, exit 0 with a PASS line."""
    need_script(root, PARITY)
    code, out, _ = run_script(root, [path(root, PARITY), "parity", md, "--rendered", page, "--view", view], timeout=120)
    return code == 0 and re.search(r"(?m)^PASS\b", out or "") is not None, out


def data_folder(root, scratch, profiles_src, name="data"):
    """An invented data folder: <pr_root>'s check-data pass sample, its profiles/ replaced by profiles_src's files."""
    sample = path(root, SAMPLE)
    if not os.path.isdir(sample):
        raise Fail(f"{SAMPLE} is missing")
    d = os.path.join(scratch.dir, name)
    shutil.copytree(sample, d)
    shutil.rmtree(os.path.join(d, "profiles"), ignore_errors=True)
    copy_profiles(profiles_src, os.path.join(d, "profiles"))
    return d


def check_data(root, folder):
    need_script(root, CHECK_DATA)
    code, out, _ = run_script(root, [path(root, CHECK_DATA), folder, "--contract", path(root, CONTRACT)], timeout=120)
    return code, out


def old_name_lines(out):
    """Lines of check-data output that name an old name, with the name found."""
    hits = []
    for line in (out or "").splitlines():
        if line.startswith("Data folder:"):
            continue
        for rx, name in OLD_NAMES:
            if re.search(rx, line):
                hits.append((name, line.strip()))
                break
    return hits


# ------------------------------------------------------------ page text

def visible(page):
    """The page's text with scripts, styles, comments and tags removed."""
    x = re.sub(r"(?is)<(script|style)\b.*?</\1>|<!--.*?-->", " ", page)
    x = re.sub(r"(?s)<[^>]+>", " ", x)
    return norm(htmlmod.unescape(x))


def section_of(text, number):
    """The text of '## <number>. ...' up to the next level 2 heading."""
    m = re.search(r"(?ms)^## %d\.[^\n]*\n(.*?)(?=^## |\Z)" % number, text)
    return m.group(1) if m else None


def blocks(text):
    """Paragraphs: runs of non-blank lines."""
    return [b for b in re.split(r"\n\s*\n", text) if b.strip()]


def rules_block(text, script):
    """The paragraphs that name script."""
    return [b for b in blocks(text) if script in b]


class Scratch:
    """A temp folder outside <pr_root>, removed on exit."""

    def __enter__(self):
        self.dir = tempfile.mkdtemp(prefix="page-refresh-")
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
