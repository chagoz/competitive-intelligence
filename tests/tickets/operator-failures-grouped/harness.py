"""Shared helpers for the operator-failures-grouped ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. Files are read from <pr_root>; a test that writes a
capture writes it in a temp folder outside <pr_root> and removes it.

How the tests find things (stated in criteria.md, Reading chosen):
- An operator failure line opens with a failure label: Not read, Not
  reached, Not scanned, Could not be read, Stopped early, Not confirmed,
  Missing or Failed. Its grouped form mirrors the reader's grouped gap line:
  "<Label>, <reason>: <A>, <B>[, <C>...]." with two or more names. Its
  single form is "<Label>: <source>, <reason>." (the reason is what follows
  the first ", ").
- In a message template (a fenced code block), a line listing failures is
  grouped when the reason sits between the label and the colon:
  "Not read, [reason]: [sources sharing it]." Placeholders are allowed.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

LANGUAGE = "rules/language-guidelines.md"
PROFILE = "skills/competitor-profile-setup/SKILL.md"
BLOCKS = "templates/operator-message-blocks.md"
WEEKLY = "skills/weekly-digest/SKILL.md"
CHECK = "scripts/check-messages.py"
SELFTEST = "tests/checks/check-messages"

LABEL = r"(?:Not read|Not reached|Not scanned|Could not be read|Stopped early|Not confirmed|Missing|Failed)"
# A grouped failure line written as an example inside a rule text (names may be placeholders).
GROUPED_EXAMPLE = re.compile(LABEL + r", [^:\n|]{3,}?: [^,:\n|]+(?:, [^,:\n|]+)+\.")
# A template line listing failures whose reason sits before the colon.
GROUPED_TEMPLATE = re.compile(r"^\W*" + LABEL + r", [^:]{3,}: \S")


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


def short(out, n=600):
    out = (out or "").strip()
    return out if len(out) <= n else out[:n] + " ..."


def fences(text):
    """[(index of the opening fence line, [lines inside])] for every ``` block."""
    out, cur, start = [], None, None
    for i, l in enumerate(text.splitlines()):
        if l.strip().startswith("```"):
            if cur is None:
                cur, start = [], i
            else:
                out.append((start, cur))
                cur = None
            continue
        if cur is not None:
            cur.append(l)
    return out


def run_script(root, args, timeout=120):
    try:
        p = subprocess.run([sys.executable, "-I", "-B"] + args, cwd=root, capture_output=True,
                           text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None, "timed out"
    return p.returncode, (p.stdout + p.stderr)


def check_messages(root, capture):
    check = path(root, CHECK)
    if not os.path.isfile(check):
        raise Fail(f"{CHECK} is missing")
    return run_script(root, [check, capture])


class Scratch:
    """A temp folder outside <pr_root>, removed on exit."""

    def __enter__(self):
        self.dir = tempfile.mkdtemp(prefix="ofg-")
        return self

    def write(self, name, text):
        p = os.path.join(self.dir, name)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
        return p

    def __exit__(self, *a):
        shutil.rmtree(self.dir, ignore_errors=True)
