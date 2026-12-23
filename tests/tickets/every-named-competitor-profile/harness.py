"""Shared helpers for the every-named-competitor-profile ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network. Files are read from <pr_root>; test_C1.py builds its data folders
in a temp folder outside <pr_root> and removes it. Every company name used
is invented.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

SKILL = "skills/weekly-digest/SKILL.md"
SETUP = "skills/competitor-profile-setup/SKILL.md"
TEMPLATE = "templates/competitor-profile-template.md"
CHECK_DATA = "scripts/check-data.py"
TIMEOUT = 120


class Fail(Exception):
    pass


def main(fn):
    """Run fn(root, scratch) and exit 0 on no errors, 1 otherwise."""
    if len(sys.argv) != 2:
        print("usage: python3 test_Cn.py <pr_root>")
        sys.exit(1)
    root = os.path.realpath(sys.argv[1])
    scratch = tempfile.mkdtemp(prefix="enp-")
    try:
        errors = fn(root, scratch) or []
    except Fail as e:
        errors = [str(e)]
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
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


def section(text, start, end):
    """Lines from the first line matching start up to (not including) the first
    later line matching end. None when start is not found."""
    lines = text.splitlines()
    i = next((k for k, l in enumerate(lines) if re.match(start, l)), None)
    if i is None:
        return None
    out = [lines[i]]
    for l in lines[i + 1:]:
        if re.match(end, l):
            break
        out.append(l)
    return "\n".join(out)


def bold_paragraph(text, title):
    """The paragraph that opens with the bold title (a line starting with it),
    up to the next bold-titled paragraph (a line starting with **), heading or
    rule (---). Blank lines inside are kept, so an italic example line set on
    its own below the paragraph belongs to it. None when not found."""
    lines = text.splitlines()
    i = next((k for k, l in enumerate(lines) if l.strip().startswith(title)), None)
    if i is None:
        return None
    out = [lines[i]]
    for l in lines[i + 1:]:
        s = l.strip()
        if s.startswith("**") or s.startswith("#") or s == "---":
            break
        out.append(l)
    return "\n".join(out).strip()


ITALIC = re.compile(r"^(\*[^*\s].*[^*\s]\*|_[^_\s].*[^_\s]_)$")


def italic_lines(text):
    """Lines that are one italic line as a whole (*...* or _..._, not bold)."""
    return [l.strip() for l in text.splitlines() if ITALIC.match(l.strip())]


def run(cmd, cwd):
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=TIMEOUT,
                           stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return None, "timed out"
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def short(out, n=900):
    out = (out or "").strip()
    return out if len(out) <= n else out[:n] + " ..."
