"""Shared helpers for the run-messages-whole-reply ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. Files are only read from <pr_root>; the message check
is run from <pr_root>/scripts. How things are found is stated in
criteria.md, Reading chosen.
"""
import os
import re
import subprocess
import sys

TEMPLATE = "templates/claude-md-reply-rule.md"
OPS = "rules/operating-rules.md"
LANG = "rules/language-guidelines.md"
GUIDE = "docs/using-the-system.md"
CHECK = "scripts/check-messages.py"

BOLD_TITLE = re.compile(r"^\*\*[^*\n]+\.\*\*")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")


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


def words(s):
    """Lowercase words for loose comparison: markdown, quotes and punctuation dropped."""
    s = s.replace("\u2019", "'").replace("\u2018", "'")
    s = re.sub(r"[*_`>\\\"]", " ", s)
    s = re.sub(r"[^\w']+", " ", s.lower())
    return " ".join(s.split())


def short(out, n=600):
    out = (out or "").strip()
    return out if len(out) <= n else out[:n] + " ..."


def fenced_blocks(text):
    """Each fenced block as a list of its inner lines."""
    out = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        m = FENCE.match(lines[i])
        if not m:
            i += 1
            continue
        mark = m.group(1)
        body = []
        i += 1
        while i < len(lines):
            c = FENCE.match(lines[i])
            if c and c.group(1)[0] == mark[0] and len(c.group(1)) >= len(mark) and not lines[i].strip()[len(c.group(1)):].strip():
                break
            body.append(lines[i])
            i += 1
        out.append(body)
        i += 1
    return out


def nonblank(block):
    return [l for l in block if l.strip()]


def section(text, start, rel):
    """Lines from the heading starting `start` to the next `## ` heading."""
    lines = text.splitlines()
    s = next((i for i, l in enumerate(lines) if l.startswith(start)), None)
    if s is None:
        raise Fail(f"{rel} has no heading starting '{start}'")
    e = next((i for i in range(s + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return lines[s:e]


def paragraph(lines, opener):
    """The paragraph opening with `opener`, up to the next bold-titled line or heading, or None."""
    for i, l in enumerate(lines):
        if l.strip().startswith(opener):
            out = [l]
            for m in lines[i + 1:]:
                if BOLD_TITLE.match(m.strip()) or m.startswith("#"):
                    break
                out.append(m)
            return "\n".join(out)
    return None


def text_files(root, dirs):
    """(rel path, text) of every readable text file under the given folders."""
    for d in dirs:
        base = path(root, d)
        for dp, dn, fn in os.walk(base):
            dn[:] = [x for x in dn if not x.startswith(".") and x != "__pycache__"]
            for name in fn:
                p = os.path.join(dp, name)
                try:
                    with open(p, encoding="utf-8") as f:
                        yield os.path.relpath(p, root), f.read()
                except (OSError, UnicodeDecodeError):
                    continue


def run_check(root, args, timeout=120):
    script = path(root, CHECK)
    if not os.path.isfile(script):
        raise Fail(f"{CHECK} is missing")
    try:
        p = subprocess.run([sys.executable, "-I", "-B", script] + args, cwd=root, capture_output=True,
                           text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None, "timed out"
    return p.returncode, p.stdout + p.stderr
