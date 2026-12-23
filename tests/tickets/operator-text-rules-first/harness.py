"""Shared helpers for the operator-text-rules-first ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network. Every planted entry is written to a copy of <pr_root> in a temp
folder outside <pr_root>, which is removed at the end. Every name used is
invented (Groundline world: Claimwise, Example Pay).
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

CHECK = "scripts/check-messages.py"
RUN_CHECKS = "scripts/run-checks.py"
GUIDE = "rules/language-guidelines.md"
CHANGELOG = "CHANGELOG.md"
CONTRIBUTING = "CONTRIBUTING.md"
CUTOFF_LINE = "Update headline rules apply from version:"
NEVER_LINE = "Words an update headline never uses:"
DENIAL_LINE = "Denial words an update headline never uses:"
TIMEOUT = 300
SKIP_DIRS = {".git", "media", "node_modules", "__pycache__"}
SKIP_EXT = (".gif", ".png", ".jpg", ".jpeg", ".mp4", ".mov", ".webm", ".pdf", ".zip")
VERSION = re.compile(r"\d+\.\d+\.\d+")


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


def write(root, rel, text):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def workdir():
    return tempfile.mkdtemp(prefix="operator-text-rules-first-")


def copy_root(root, dst):
    """A full copy of root at dst (no .git, no media)."""
    def ignore(d, names):
        return [n for n in names if n in SKIP_DIRS or n.lower().endswith(SKIP_EXT)]
    shutil.copytree(root, dst, ignore=ignore, symlinks=True)
    return dst


class Copies:
    """Fresh numbered copies of root inside one work folder."""

    def __init__(self, root, work):
        self.root, self.work, self.n = root, work, 0

    def fresh(self):
        self.n += 1
        return copy_root(self.root, os.path.join(self.work, f"c{self.n}"))


def env():
    e = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}
    e.update(PYTHONDONTWRITEBYTECODE="1", PYTHONNOUSERSITE="1")
    return e


def run_py(script, args, cwd):
    if not os.path.isfile(script):
        raise Fail(f"{script} does not exist")
    try:
        p = subprocess.run([sys.executable, "-I", "-B", script] + args, cwd=cwd,
                           capture_output=True, text=True, timeout=TIMEOUT, env=env(),
                           stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return None, f"timeout after {TIMEOUT}s"
    return p.returncode, p.stdout + p.stderr


def changelog_mode(copy):
    """`python3 <copy>/scripts/check-messages.py --changelog <copy>`."""
    return run_py(os.path.join(copy, CHECK), ["--changelog", copy], copy)


def fail_lines(out):
    return [l for l in out.splitlines() if "FAIL" in l]


def tail(out, n=12):
    return "\n".join((out or "").strip().splitlines()[-n:])


def has_num(line, n):
    return re.search(rf"(?<!\d){n}(?!\d)", line) is not None


def located(out, rule, line_no):
    """FAIL lines naming CHANGELOG.md, line_no and the rule id."""
    return [l for l in fail_lines(out) if CHANGELOG in l and has_num(l, line_no)
            and re.search(rf"\b{rule}\b", l)]


# ---- planted entries -----------------------------------------------------

def entry(version, headline, after=""):
    """One update line: `` `x.y.z` · 15 December. **headline** after``."""
    return f"`{version}` · 15 December. **{headline}**" + (f" {after}" if after else "")


def plant(copy, line):
    """Put line as the newest entry of the copy's CHANGELOG.md, right under
    its first `## ` heading (blank lines around it). Returns its line number,
    counted from 1."""
    lines = read(copy, CHANGELOG).split("\n")
    idx = next((i for i, l in enumerate(lines) if l.startswith("## ")), None)
    if idx is None:
        raise Fail(f"{CHANGELOG} has no '## ' heading to plant an entry under")
    lines[idx + 1:idx + 1] = ["", line]
    write(copy, CHANGELOG, "\n".join(lines))
    return idx + 3


def check_entry(copies, version, headline, after=""):
    """(exit, output, planted line number) of changelog mode on a fresh copy
    with one planted entry."""
    c = copies.fresh()
    n = plant(c, entry(version, headline, after))
    code, out = changelog_mode(c)
    return code, out, n


def expect_rule(errors, what, code, out, rule, n):
    if code != 1 or not located(out, rule, n):
        errors.append(f"{what}: expected exit 1 and a FAIL line naming {CHANGELOG}, line {n} and {rule}; "
                      f"got exit {code}:\n" + tail(out))


def expect_pass(errors, what, code, out):
    if code != 0 or fail_lines(out):
        errors.append(f"{what}: expected exit 0 and no FAIL line, got exit {code}:\n" + tail(out))


# ---- the three lines in the language guidelines ---------------------------

def guide_line(root, marker):
    """(index, lines) of the guidelines line holding marker, bold marks ignored."""
    lines = read(root, GUIDE).split("\n")
    idx = next((i for i, l in enumerate(lines) if marker in l.replace("*", "")), None)
    return idx, lines


def listed_words(root, marker):
    """The quoted words on the marker line, lower case, curly apostrophe read
    as straight; None when the line is missing."""
    idx, lines = guide_line(root, marker)
    if idx is None:
        return None
    rest = lines[idx].replace("*", "").split(marker, 1)[1]
    found = re.findall(r'"([^"]+)"|“([^”]+)”|`([^`]+)`', rest)
    words = [next(x for x in w if x) for w in found]
    if not words:
        words = [w.strip(" .'") for w in rest.split(",") if w.strip(" .'")]
    return {w.strip().replace("’", "'").lower() for w in words}


def require_words(errors, root, marker, needed):
    words = listed_words(root, marker)
    if words is None:
        errors.append(f"{GUIDE} has no line '{marker} ...'")
        return
    missing = [w for w in needed if w not in words]
    if missing:
        errors.append(f"{GUIDE}: the line '{marker}' lacks {missing}; it lists {sorted(words)}")


def set_cutoff(copy, version):
    """Set the version on the cutoff line of the copy's guidelines."""
    idx, lines = guide_line(copy, CUTOFF_LINE)
    if idx is None:
        raise Fail(f"{GUIDE} has no line '{CUTOFF_LINE} X.Y.Z'")
    line = lines[idx]
    m = VERSION.search(line, max(line.find("from version:"), 0))
    if not m:
        raise Fail(f"{GUIDE}: no version on the line {line.strip()!r}")
    lines[idx] = line[:m.start()] + version + line[m.end():]
    write(copy, GUIDE, "\n".join(lines))


def drop_line(copy, marker):
    """Remove the line holding marker from the copy's guidelines."""
    idx, lines = guide_line(copy, marker)
    if idx is None:
        raise Fail(f"{GUIDE} has no line '{marker} ...'")
    del lines[idx]
    write(copy, GUIDE, "\n".join(lines))
