"""Shared helpers for the page-blocks-notion-doc ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. Files are read from <pr_root>; fixtures are read from
fixtures/ beside the tests, never from <pr_root>, so a build cannot change
what they judge. A test that plants a change writes its copies in a temp
folder outside <pr_root> and removes it.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

CHECK = "skills/weekly-digest/digest_check.py"
ADAPTERS = "templates/read-layer-adapters.md"
HERE = os.path.dirname(os.path.abspath(__file__))
FIXTURES = os.path.join(HERE, "fixtures")

# The five blocks, each found by its name in any case (What users say with or
# without "actually").
BLOCKS = [
    ("What users actually say", r"what users (?:actually )?say"),
    ("Stories that built", r"stories that built"),
    ("Who owns whom", r"who owns whom"),
    ("Theme Watch", r"theme watch"),
    ("Bets reading", r"bets reading"),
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


def read(root, rel):
    try:
        with open(os.path.join(root, rel), encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read {rel}: {e}")


def fixture(name):
    try:
        with open(os.path.join(FIXTURES, name), encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read fixture {name}: {e}")


def short(out, n=600):
    out = " / ".join(l.strip() for l in (out or "").strip().splitlines() if l.strip())
    return out if len(out) <= n else out[:n] + " ..."


# ------------------------------------------------------ markdown tables

def split_row(line):
    """The cells of a markdown table row; a | inside backticks or escaped
    as \\| does not split."""
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|") and not s.endswith("\\|"):
        s = s[:-1]
    cells, cur, code = [], "", False
    i = 0
    while i < len(s):
        c = s[i]
        if c == "\\" and i + 1 < len(s) and s[i + 1] == "|":
            cur += "|"
            i += 2
            continue
        if c == "`":
            code = not code
        if c == "|" and not code:
            cells.append(cur.strip())
            cur = ""
        else:
            cur += c
        i += 1
    cells.append(cur.strip())
    return cells


def tables(text):
    """Every markdown table: (header cells, [row cells])."""
    out = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        if (lines[i].strip().startswith("|") and i + 1 < len(lines)
                and re.fullmatch(r"\s*\|?[\s|:-]+\|?\s*", lines[i + 1]) and "-" in lines[i + 1]):
            head = split_row(lines[i])
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                rows.append(split_row(lines[j]))
                j += 1
            out.append((head, rows))
            i = j
        else:
            i += 1
    return out


# ------------------------------------------------------------ the check

def run_parity(root, stored, rendered, extra=(), timeout=180):
    """Runs the parity check as the skills name it, from <pr_root>. A pass
    is exit 0 with a PASS line; a fail is exit 1 with a FAIL line (a crash
    is neither)."""
    check = os.path.join(root, CHECK)
    if not os.path.isfile(check):
        raise Fail(f"{CHECK} is missing")
    try:
        p = subprocess.run([sys.executable, "-I", "-B", check, "parity", stored, "--rendered", rendered] + list(extra),
                           cwd=root, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return "error", "timed out"
    out = p.stdout + p.stderr
    if p.returncode == 0 and re.search(r"(?m)^PASS\b", p.stdout):
        return "pass", out
    if p.returncode == 1 and re.search(r"(?m)^FAIL\b", p.stdout):
        return "fail", out
    return "error", out


class Scratch:
    """A temp folder outside <pr_root>, removed on exit."""

    def __init__(self, root):
        self.root = root

    def __enter__(self):
        self.dir = tempfile.mkdtemp(prefix="page-blocks-notion-doc-")
        if os.path.realpath(self.dir).startswith(self.root + os.sep):
            raise Fail("the temp folder is inside <pr_root>")
        return self

    def write(self, name, text):
        p = os.path.join(self.dir, name)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
        return p

    def __exit__(self, *exc):
        shutil.rmtree(self.dir, ignore_errors=True)
        return False
