"""Shared helpers for the message-check-report ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network. The check is run as `python3 -I -B <pr_root>/scripts/check-messages.py
<capture>` with <pr_root> as the working folder. Captures are the files under
fixtures/, read in place, or written to a temp folder outside <pr_root>,
removed at the end. Every name, link and number is invented (Groundline,
Cyclometric). How a capture names its template is stated in criteria.md.
"""
import os
import re
import subprocess
import sys

CHECK = "scripts/check-messages.py"
HERE = os.path.dirname(os.path.abspath(__file__))
FIXTURES = os.path.join(HERE, "fixtures")
TIMEOUT = 120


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


def env():
    e = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}
    e.update(PYTHONDONTWRITEBYTECODE="1", PYTHONNOUSERSITE="1")
    return e


def check(root, capture):
    """(exit code, output) of the message check on one capture."""
    script = os.path.join(root, CHECK)
    if not os.path.isfile(script):
        raise Fail(f"{CHECK} is missing")
    try:
        p = subprocess.run([sys.executable, "-I", "-B", script, capture], cwd=root, capture_output=True,
                           text=True, timeout=TIMEOUT, env=env(), stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return None, f"timeout after {TIMEOUT}s"
    return p.returncode, p.stdout + p.stderr


def fixture(rel):
    p = os.path.join(FIXTURES, rel)
    if not os.path.isfile(p):
        raise Fail(f"fixture {rel} is missing")
    return p


def fixtures(folder, prefix):
    d = os.path.join(FIXTURES, folder)
    return sorted(os.path.join(folder, f) for f in os.listdir(d) if f.startswith(prefix) and f.endswith(".md"))


def fail_lines(out):
    return [l for l in out.splitlines() if "FAIL" in l and not l.strip().startswith("[ ]")]


def names_rule(lines, rules):
    return [l for l in lines if any(re.search(rf"\b{r}\b", l) for r in rules)]


def tail(out, n=12):
    return "\n".join((out or "").strip().splitlines()[-n:])


def expect_fail(root, capture, label, rules):
    """Errors unless the check exits 1 with a FAIL line naming one of rules."""
    code, out = check(root, capture)
    if code != 1:
        return [f"{label}: expected exit 1, got exit {code}:\n{tail(out)}"]
    if not names_rule(fail_lines(out), rules):
        return [f"{label}: exit 1, but no FAIL line names {' or '.join(rules)}:\n{tail(out)}"]
    return []


def expect_pass(root, capture, label):
    """Errors unless the check exits 0 with no FAIL line."""
    code, out = check(root, capture)
    if code != 0 or fail_lines(out):
        return [f"{label}: expected exit 0 and no FAIL line, got exit {code}:\n{tail(out)}"]
    return []
