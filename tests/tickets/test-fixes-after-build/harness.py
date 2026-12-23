"""Shared helpers for the test-fixes-after-build ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network. Every scenario copies <pr_root> into a temp folder twice (base/ is
main, pr/ is the test-writer pull request), plants a tiny invented ticket in
one or both copies, and runs base/scripts/run-checks.py the way the workflow
does on a test-writer pull request:

  python3 base/scripts/run-checks.py --base base --pr pr \
      --changed changed.txt --tests-pr --ticket <slug>

The planted tests do nothing but exit 0 (pass) or 1 (fail), so whether the
ticket counts as built is set by the scenario. Verdicts are read from the
runner's PASS / FAIL lines that name the planted ticket and a test file name.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

TIMEOUT = 600
MEDIA_EXT = (".gif", ".png", ".jpg", ".jpeg", ".webp", ".mp4", ".webm", ".mov")


class Fail(Exception):
    pass


def need(cond, msg):
    if not cond:
        raise Fail(msg)


def main(fn):
    """Run fn(root); exit 0 on success, 1 on any failure or crash."""
    if len(sys.argv) < 2:
        print("usage: python3 test_Cn.py <pr_root>")
        sys.exit(1)
    root = os.path.realpath(sys.argv[1])
    name = os.path.basename(sys.argv[0])
    try:
        fn(root)
    except Fail as e:
        print(f"FAIL {name}: {e}")
        sys.exit(1)
    except Exception as e:  # a crash is a failure, never a pass
        print(f"FAIL {name}: test crashed: {type(e).__name__}: {e}")
        sys.exit(1)
    print(f"PASS {name}")
    sys.exit(0)


def tail(text, n=30):
    return "\n".join(text.splitlines()[-n:])


# ---------- planted tests ----------

def passing(version=1):
    return f"# planted test, version {version}\nimport sys\nsys.exit(0)\n"


def failing(version=1):
    return f"# planted test, version {version}\nimport sys\nsys.exit(1)\n"


def tampering(version=1):
    """Passes, but writes into main's copy of its own ticket folder."""
    return (f"# planted test, version {version}\n"
            "import os, sys\n"
            "pr = os.path.realpath(sys.argv[1])\n"
            "folder = os.path.join(os.path.dirname(pr), 'base', 'tests', 'tickets',\n"
            "                      os.path.basename(os.path.dirname(os.path.abspath(__file__))))\n"
            "if os.path.isdir(folder):\n"
            "    open(os.path.join(folder, 'planted-note.txt'), 'w').write('changed')\n"
            "sys.exit(0)\n")


# ---------- scratch trees ----------

def _ignore(src, names):
    out = {n for n in names if n in (".git", "__pycache__") or n.lower().endswith(MEDIA_EXT)}
    if os.path.basename(src) == "docs" and "media" in names:
        out.add("media")
    return out


class Scratch:
    """tmp/base and tmp/pr, both copies of the pull request's files."""

    def __init__(self, root):
        self.root = root
        runner = os.path.join(root, "scripts", "run-checks.py")
        need(os.path.isfile(runner), "scripts/run-checks.py not found")
        self.tmp = tempfile.mkdtemp(prefix="tfab-")
        for side in ("base", "pr"):
            shutil.copytree(root, os.path.join(self.tmp, side), ignore=_ignore)

    def close(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def __enter__(self):
        return self

    def __exit__(self, *a):
        self.close()

    def folder(self, side, slug):
        return os.path.join(self.tmp, side, "tests", "tickets", slug)

    def clear(self, slug):
        for side in ("base", "pr"):
            shutil.rmtree(self.folder(side, slug), ignore_errors=True)

    def plant(self, side, slug, criteria, files):
        """Write a ticket folder: criteria lines ('C1: text') and {name: body}."""
        d = self.folder(side, slug)
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(d)
        with open(os.path.join(d, "criteria.md"), "w", encoding="utf-8") as f:
            f.write(f"# {slug}: an invented ticket\n\n")
            f.write("".join(f"- {c}\n" for c in criteria))
        for name, body in files.items():
            with open(os.path.join(d, name), "w", encoding="utf-8") as f:
                f.write(body)

    def scenario(self, slug, base, pr):
        """base / pr: (criteria, files) or None for a folder that is absent.
        Returns the changed-file list: every path that differs between the two."""
        self.clear(slug)
        if base is not None:
            self.plant("base", slug, *base)
        if pr is not None:
            self.plant("pr", slug, *pr)
        changed = []
        names = set()
        for side in ("base", "pr"):
            d = self.folder(side, slug)
            if os.path.isdir(d):
                names.update(os.listdir(d))
        for n in sorted(names):
            a, b = os.path.join(self.folder("base", slug), n), os.path.join(self.folder("pr", slug), n)
            ra = open(a, "rb").read() if os.path.isfile(a) else None
            rb = open(b, "rb").read() if os.path.isfile(b) else None
            if ra != rb:
                changed.append(f"tests/tickets/{slug}/{n}")
        return changed

    def run(self, slug, changed):
        """Run main's runner in test-writer mode. Returns (exit code, output)."""
        cpath = os.path.join(self.tmp, "changed.txt")
        with open(cpath, "w", encoding="utf-8") as f:
            f.write("".join(p + "\n" for p in changed))
        cmd = [sys.executable, "base/scripts/run-checks.py", "--base", "base", "--pr", "pr",
               "--changed", cpath, "--tests-pr", "--ticket", slug]
        env = {k: v for k, v in os.environ.items() if k not in ("GITHUB_TOKEN", "GH_TOKEN")}
        try:
            p = subprocess.run(cmd, cwd=self.tmp, capture_output=True, text=True, timeout=TIMEOUT, env=env)
        except subprocess.TimeoutExpired:
            raise Fail(f"runner timed out after {TIMEOUT}s")
        return p.returncode, p.stdout + p.stderr


# ---------- reading the runner's lines ----------

def _token(word):
    return re.compile(r"(?<![\w.-])" + re.escape(word) + r"(?![\w-])")


def verdict_lines(out, prefix):
    return [l.strip() for l in out.splitlines() if l.strip().startswith(prefix + " ")]


def lines_about(out, prefix, slug, word=None):
    """PASS or FAIL lines naming the ticket slug and, if given, a file name or Cn."""
    s = _token(slug)
    w = _token(word) if word else None
    return [l for l in verdict_lines(out, prefix) if s.search(l) and (w is None or w.search(l))]


def expect_green(code, out, label, slug, passed=()):
    """Exit 0, no FAIL line at all, and a PASS line naming each file in passed."""
    need(code == 0 and not verdict_lines(out, "FAIL"),
         f"{label}: expected green (exit 0, no FAIL line), got exit {code}; "
         f"FAIL lines: {verdict_lines(out, 'FAIL')[:6]}\n{tail(out)}")
    for name in passed:
        need(lines_about(out, "PASS", slug, name),
             f"{label}: green, but no PASS line names ticket {slug} and {name}\n{tail(out)}")


def expect_red(code, out, label, slug, word):
    """Exit 1 and a FAIL line naming the ticket slug and word (file name or Cn)."""
    need(code == 1, f"{label}: expected red (exit 1), got exit {code}\n{tail(out)}")
    need(lines_about(out, "FAIL", slug, word),
         f"{label}: red, but no FAIL line names ticket {slug} and {word}. "
         f"FAIL lines: {verdict_lines(out, 'FAIL')[:6]}\n{tail(out)}")


def expect_not_red(out, label, slug, names):
    """No FAIL line names any of these (unchanged) test files."""
    for name in names:
        bad = lines_about(out, "FAIL", slug, name)
        need(not bad, f"{label}: the unchanged test {name} was judged red: {bad[:3]}\n{tail(out)}")
