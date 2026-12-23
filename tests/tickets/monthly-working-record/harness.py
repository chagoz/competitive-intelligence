"""Shared helpers for the monthly-working-record ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network. Files are read from <pr_root>; fixture pages are read from fixtures/
beside the tests, never from <pr_root>, so a build cannot change what they
judge. The check runs on a copy of each fixture in a temp folder outside
<pr_root>, removed after. Every name in the fixtures is invented (Groundline
world).
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

TEMPLATE = "templates/monthly-review-template.md"
SKILL = "skills/monthly-reality-check/SKILL.md"
CHECK = "skills/monthly-reality-check/monthly_check.py"
HERE = os.path.dirname(os.path.abspath(__file__))
FIXTURES = os.path.join(HERE, "fixtures")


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


def norm(s):
    """Lower case, whitespace folded, bold, italic and code marks removed."""
    return " ".join(s.replace("**", "").replace("*", "").replace("`", "").split()).lower()


def section(text, start):
    """The text from the line matching start up to the next '## ' heading."""
    lines = text.splitlines()
    i = next((k for k, l in enumerate(lines) if re.match(start, l)), None)
    if i is None:
        return ""
    out = [lines[i]]
    for l in lines[i + 1:]:
        if l.startswith("## "):
            break
        out.append(l)
    return "\n".join(out)


def paragraphs(text):
    """Blank-line separated blocks, each normalised."""
    return [norm(p) for p in re.split(r"\n\s*\n", text) if p.strip()]


def fixture(name):
    with open(os.path.join(FIXTURES, name), encoding="utf-8") as f:
        return f.read()


def run_check(root, fixture_name=None, text=None):
    """(exit code, output) of monthly_check.py on a temp copy of a fixture page
    (or of the given page text), with no flags."""
    script = os.path.join(root, CHECK)
    if not os.path.isfile(script):
        raise Fail(f"no {CHECK}")
    if text is None:
        text = fixture(fixture_name)
    tmp = tempfile.mkdtemp(prefix="mwr-")
    try:
        page = os.path.join(tmp, "page.md")
        with open(page, "w", encoding="utf-8") as f:
            f.write(text)
        try:
            p = subprocess.run([sys.executable, "-I", "-B", script, page],
                               capture_output=True, text=True, timeout=30, cwd=tmp)
        except subprocess.TimeoutExpired:
            return None, "timeout"
        return p.returncode, (p.stdout + p.stderr).strip()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def expect(root, name, passes, why, text=None):
    """Errors unless the check passes (or fails) the fixture page, or the given
    page text, labelled name."""
    code, out = run_check(root, name if text is None else None, text)
    if code is None:
        return [f"{CHECK} timed out on {name}"]
    if passes and code != 0:
        return [f"{CHECK} fails {name} ({why}), it should pass: {out[:400]}"]
    if not passes and code == 0:
        return [f"{CHECK} passes {name} ({why}), it should fail"]
    return []


def variant(name, old, new):
    """The fixture page with one passage replaced; the passage must be there."""
    t = fixture(name)
    if old not in t:
        raise Fail(f"test error: {old[:40]!r} not in fixture {name}")
    return t.replace(old, new)


def section_7(root):
    tpl = read(root, TEMPLATE)
    s = section(tpl, r"^## Section 7\b")
    if not s:
        raise Fail(f"{TEMPLATE}: no '## Section 7' heading")
    return s


def working_record(text):
    """A stored review's Working record: from its title line (Working record,
    [month], marks ignored) up to the next divider or H2, or the end."""
    lines = text.splitlines()
    i = next((k for k, l in enumerate(lines)
              if re.match(r"^(?:#+\s*)?(?:<[^>]+>\s*)?[*_]*\s*working record\b", l.strip().lower())), None)
    if i is None:
        return ""
    out = []
    for l in lines[i:]:
        if out and (l.strip() == "---" or l.startswith("## ")):
            break
        out.append(l)
    return "\n".join(out)


NEW = ["Not kept this month", "Dates to read with care", "What this month did not read"]
OLD = ["Candidates not selected", "Date traps found", "Coverage gaps"]
# Method-only words seen in a real run; a small, tolerant list.
METHOD = [r"\bfor:", r"\bagainst:", r"\btopic[- ]pass", r"\bidentity look-?\s?back", r"\bstanding evidence"]
