"""Shared helpers for the checks-on-every-pr ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network. The runner and merge gate are exercised from temp copies of the
repo, so a test never trusts what the build says about itself.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

SCRIPTS = ["check-refs", "check-templates", "check-words", "check-data", "check-messages"]
# Generous on purpose: one runner call runs every check and every self-test
# case. A runner that takes longer than this on a 1 MB tree is treated as red.
TIMEOUT = 600


class Fail(Exception):
    pass


def main(fn):
    """Run fn(root); exit 0 on success, 1 on any assertion failure."""
    if len(sys.argv) < 2:
        print("usage: python3 test_Cn.py <repo_root>")
        sys.exit(1)
    root = os.path.realpath(sys.argv[1])
    name = os.path.basename(sys.argv[0])
    try:
        fn(root)
    except Fail as e:
        print(f"FAIL {name}: {e}")
        sys.exit(1)
    except Exception as e:  # any crash is a failure, never a pass
        print(f"FAIL {name}: test crashed: {type(e).__name__}: {e}")
        sys.exit(1)
    print(f"PASS {name}")
    sys.exit(0)


def need(cond, msg):
    if not cond:
        raise Fail(msg)


def tail(text, n=25):
    lines = text.splitlines()
    return "\n".join(lines[-n:])


# ---------- workflow text (no YAML library: careful line parsing) ----------

WORKFLOW = ".github/workflows/checks.yml"


def strip_comment(line):
    out, q = [], None
    for i, ch in enumerate(line):
        if q:
            if ch == q:
                q = None
        elif ch in "'\"":
            q = ch
        elif ch == "#" and (i == 0 or line[i - 1] in " \t"):
            break
        out.append(ch)
    return "".join(out).rstrip()


def workflow_lines(root):
    path = os.path.join(root, WORKFLOW)
    need(os.path.isfile(path), f"{WORKFLOW} not found")
    with open(path, encoding="utf-8") as f:
        raw = f.read().splitlines()
    return [strip_comment(l) for l in raw]


def indent(line):
    return len(line) - len(line.lstrip(" "))


def block(lines, start):
    """Lines under lines[start] that are indented deeper than it."""
    base = indent(lines[start])
    out = []
    for l in lines[start + 1:]:
        if not l.strip():
            continue
        if indent(l) <= base:
            break
        out.append(l)
    return out


def find_key(lines, key, top_level=False):
    rx = re.compile(r"^(\s*)(['\"]?)" + re.escape(key) + r"\2\s*:(.*)$")
    hits = []
    for i, l in enumerate(lines):
        m = rx.match(l)
        if m and (not top_level or m.group(1) == ""):
            hits.append(i)
    return hits


def jobs(lines):
    """[(job_id, [(line_index, line), ...])] for every job under top-level jobs:,
    whatever the indentation."""
    top = find_key(lines, "jobs", True)
    need(top, "workflow has no top-level jobs:")
    start = top[0]
    rows = []
    for i in range(start + 1, len(lines)):
        l = lines[i]
        if not l.strip():
            continue
        if indent(l) == 0:
            break
        rows.append(i)
    need(rows, "jobs: is empty")
    ji = min(indent(lines[i]) for i in rows)
    out, cur = [], None
    for i in rows:
        l = lines[i]
        if indent(l) == ji:
            m = re.match(r"^\s*(['\"]?)([\w-]+)\1\s*:\s*$", l)
            need(m, f"cannot read job line: {l.strip()}")
            cur = (m.group(2), [])
            out.append(cur)
        elif cur:
            cur[1].append((i, l))
    return out


def job_key(lines, job, key):
    """Index of a key directly under a job (its first-level keys), or None."""
    body = job[1]
    if not body:
        return None
    ki = min(indent(l) for _, l in body)
    for i, l in body:
        if indent(l) == ki and re.match(r"^\s*(['\"]?)" + re.escape(key) + r"\1\s*:", l):
            return i
    return None


def job_name(lines, job):
    i = job_key(lines, job, "name")
    if i is None:
        return None
    return lines[i].split(":", 1)[1].strip().strip("'\"")


def triggers(lines):
    """Return {event: [lines of its config]} from the top-level on: key."""
    idx = find_key(lines, "on", True) or find_key(lines, "true", True)
    need(idx, "workflow has no top-level 'on:' key")
    i = idx[0]
    head = lines[i].split(":", 1)[1].strip()
    need(not head, f"'on:' must be a mapping with branch filters, found inline '{head}'")
    body = block(lines, i)
    need(body, "'on:' is empty")
    ev_indent = indent(body[0])
    events, cur = {}, None
    for l in body:
        if indent(l) == ev_indent:
            m = re.match(r"^\s*(['\"]?)([\w-]+)\1\s*:(.*)$", l)
            need(m, f"cannot read trigger line: {l.strip()}")
            cur = m.group(2)
            events[cur] = [m.group(3).strip()] if m.group(3).strip() else []
        elif cur:
            events[cur].append(l.strip())
    return events


def branches_of(conf):
    text = "\n".join(conf)
    m = re.search(r"branches\s*:\s*\[([^\]]*)\]", text)
    if m:
        return [b.strip().strip("'\"") for b in m.group(1).split(",") if b.strip()]
    out, inb = [], False
    for l in conf:
        if re.match(r"^branches\s*:\s*$", l):
            inb = True
            continue
        if inb:
            if l.startswith("- "):
                out.append(l[2:].strip().strip("'\""))
            else:
                inb = False
    m = re.search(r"branches\s*:\s*([\w/.-]+)\s*$", text, re.M)
    if m and not out:
        out = [m.group(1).strip("'\"")]
    return out


def steps(lines):
    """Split every job's steps into text chunks (one string per step)."""
    out, cur = [], None
    in_steps, steps_indent, dash = False, None, None
    for l in lines:
        if not l.strip():
            if cur is not None:
                cur.append(l)
            continue
        if re.match(r"^\s*steps\s*:\s*$", l):
            if cur is not None:
                out.append("\n".join(cur))
            cur, in_steps, steps_indent, dash = None, True, indent(l), None
            continue
        if not in_steps:
            continue
        if indent(l) < steps_indent or (indent(l) == steps_indent and not l.lstrip().startswith("- ")):
            if cur is not None:
                out.append("\n".join(cur))
            cur, in_steps = None, False
            continue
        if l.lstrip().startswith("- ") and (dash is None or indent(l) == dash):
            dash = indent(l)
            if cur is not None:
                out.append("\n".join(cur))
            cur = [l]
        elif cur is not None:
            cur.append(l)
    if cur is not None:
        out.append("\n".join(cur))
    return out


def step_field(step, key):
    m = re.search(r"^\s*(?:- )?" + re.escape(key) + r"\s*:\s*(.*)$", step, re.M)
    return m.group(1).strip().strip("'\"") if m else None


def run_text(step):
    """The shell text of a run: step (inline or block scalar)."""
    lines = step.splitlines()
    for i, l in enumerate(lines):
        m = re.match(r"^(\s*)(?:- )?run\s*:\s*(.*)$", l)
        if m:
            first = m.group(2).strip()
            if first and first[0] not in "|>":
                return first
            base = indent(l)
            body = []
            for x in lines[i + 1:]:
                if x.strip() and indent(x) <= base:
                    break
                body.append(x)
            return "\n".join(body)
    return ""


# ---------- temp trees and the runner ----------

MEDIA_EXT = (".gif", ".png", ".jpg", ".jpeg", ".webp", ".mp4", ".webm", ".mov")


def IGNORE(src, names):
    """Skip .git, caches and media in temp copies: no check reads them, and
    they are most of the repo's bytes (docs/media alone is ~18 MB)."""
    out = {n for n in names if n in (".git", "__pycache__") or n.lower().endswith(MEDIA_EXT)}
    if os.path.basename(src) == "docs" and "media" in names:
        out.add("media")
    return out


def make_tree(root):
    """tmp/base and tmp/pr, both copies of root. Returns tmp path."""
    tmp = tempfile.mkdtemp(prefix="ticket-test-")
    shutil.copytree(root, os.path.join(tmp, "base"), ignore=IGNORE)
    shutil.copytree(root, os.path.join(tmp, "pr"), ignore=IGNORE)
    return tmp


def cleanup(tmp):
    shutil.rmtree(tmp, ignore_errors=True)


def run_checks(tmp, *extra, changed=None):
    """Run base's runner exactly as the workflow does. Returns (code, output)."""
    runner = os.path.join(tmp, "base", "scripts", "run-checks.py")
    need(os.path.isfile(runner), "scripts/run-checks.py not found")
    cmd = [sys.executable, "base/scripts/run-checks.py", "--base", "base", "--pr", "pr"]
    if changed is not None:
        cpath = os.path.join(tmp, "changed.txt")
        with open(cpath, "w") as f:
            f.write("".join(p + "\n" for p in changed))
        cmd += ["--changed", cpath]
    cmd += list(extra)
    env = dict(os.environ)
    env.pop("GITHUB_TOKEN", None)
    env.pop("GH_TOKEN", None)
    try:
        p = subprocess.run(cmd, cwd=tmp, capture_output=True, text=True, timeout=TIMEOUT, env=env)
    except subprocess.TimeoutExpired:
        raise Fail(f"runner timed out after {TIMEOUT}s: {' '.join(cmd)}")
    return p.returncode, p.stdout + p.stderr


def fail_lines(out):
    return [l.strip() for l in out.splitlines() if l.strip().startswith("FAIL")]


def pass_lines(out):
    return [l.strip() for l in out.splitlines() if l.strip().startswith("PASS")]


def assert_green(tmp, label, *extra, changed=None):
    code, out = run_checks(tmp, *extra, changed=changed)
    need(code == 0, f"{label}: expected runner exit 0 (green), got {code}\n{tail(out)}")
    need(not fail_lines(out), f"{label}: exit 0 but FAIL lines printed: {fail_lines(out)[:5]}")
    return out


def assert_red(tmp, label, *extra, changed=None, mention=None):
    code, out = run_checks(tmp, *extra, changed=changed)
    need(code == 1, f"{label}: expected runner exit 1 (red), got {code}\n{tail(out)}")
    if mention:
        need(any(mention in l for l in fail_lines(out)),
             f"{label}: red, but no 'FAIL ...{mention}...' line. FAIL lines: {fail_lines(out)[:8]}")
    return out


def baseline(root):
    """A fresh tree that must be green unchanged, else every planted-red test is meaningless."""
    tmp = make_tree(root)
    try:
        assert_green(tmp, "baseline (unchanged copy of the repo)")
    except Fail:
        cleanup(tmp)
        raise
    return tmp


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def reset_pr(tmp, root):
    shutil.rmtree(os.path.join(tmp, "pr"))
    shutil.copytree(root, os.path.join(tmp, "pr"), ignore=IGNORE)


# Strings that must break a check, built at run time so that this file
# itself never trips check-refs or check-words when the repo is scanned.
def words_violation():
    return "Their " + "competitors " + "moved" + " into payroll last week.\n"


def refs_violation():
    return "See " + "§" + " 999.97 for the rule.\n"


GOOD_CAPTURE = "## Message 1\n\n**Digest ready: 3 stories this week.**\n"
BAD_CAPTURE = "## Message 1\n\nI read the files and checked the sources.\n"


# ---------- wrapping base scripts ----------

WRAPPER = r'''#!/usr/bin/env python3
import os, subprocess, sys
ORIG = {orig!r}
PR = {pr!r}
MODE = {mode!r}
MARK = {mark!r}
NAME = {name!r}
args = sys.argv[1:]
paths = [os.path.realpath(a) for a in args if not a.startswith("-")]
if not paths:
    paths = [os.path.realpath(os.getcwd())]
if MARK:
    os.makedirs(MARK, exist_ok=True)
    with open(os.path.join(MARK, NAME), "a") as f:
        f.write(repr(args) + "\n")
def under(p, sub):
    return p == sub or p.startswith(sub + os.sep)
if MODE == "exit2_always":
    print("CANNOT CHECK: planted by the ticket test"); sys.exit(2)
if MODE == "exit2_on_pr" and any(p == PR for p in paths):
    print("CANNOT CHECK: planted by the ticket test"); sys.exit(2)
if MODE == "exit2_on_captures" and any(under(p, os.path.join(PR, "tests", "captures")) for p in paths):
    print("CANNOT CHECK: planted by the ticket test"); sys.exit(2)
r = subprocess.run([sys.executable, ORIG] + args)
if MODE == "exit2_instead_of_1" and r.returncode == 1 and any(os.sep + "fail" + os.sep in p + os.sep for p in paths):
    sys.exit(2)
sys.exit(r.returncode)
'''


def wrap_base_script(tmp, name, mode, mark=""):
    """Replace base/scripts/<name>.py with a wrapper around the original copy."""
    sdir = os.path.join(tmp, "base", "scripts")
    orig = os.path.join(sdir, name + ".orig")
    src = os.path.join(sdir, name + ".py")
    if not os.path.exists(orig):
        shutil.copy(src, orig)
    write(src, WRAPPER.format(orig=orig, pr=os.path.realpath(os.path.join(tmp, "pr")),
                              mode=mode, mark=mark, name=name))


# ---------- self-test samples ----------

def cases(tree, script, kind):
    d = os.path.join(tree, "tests", "checks", script, kind)
    if not os.path.isdir(d):
        return []
    return sorted(os.path.join(d, c) for c in os.listdir(d) if os.path.isdir(os.path.join(d, c)))


def expect_text(case):
    p = os.path.join(case, "expect.txt")
    if not os.path.isfile(p):
        return None
    with open(p, encoding="utf-8") as f:
        return f.read()


def replace_contents(dst, src, keep=("expect.txt",)):
    for n in os.listdir(dst):
        if n in keep:
            continue
        p = os.path.join(dst, n)
        shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    for n in os.listdir(src):
        if n in keep:
            continue
        s, d = os.path.join(src, n), os.path.join(dst, n)
        shutil.copytree(s, d) if os.path.isdir(s) else shutil.copy(s, d)


# ---------- planted tickets ----------

def plant_ticket(tree, slug, criteria, tests):
    """criteria: list of criterion lines without '- '. tests: {filename: python source}."""
    d = os.path.join(tree, "tests", "tickets", slug)
    if os.path.isdir(d):
        shutil.rmtree(d)
    write(os.path.join(d, "criteria.md"),
          f"# {slug}\n\n" + "".join(f"- {c}\n" for c in criteria))
    for fn, src in tests.items():
        write(os.path.join(d, fn), src)
    return d


PASS_TEST = "import sys\nprint('ok')\nsys.exit(0)\n"
FAIL_TEST = "import sys\nprint('not built')\nsys.exit(1)\n"
ERROR_TEST = "import sys\nprint('cannot run')\nsys.exit(2)\n"


def marker_test(marker_name):
    """A test that passes only when given the pr root (it holds a marker file only pr has)."""
    return ("import os, sys\n"
            f"ok = len(sys.argv) > 1 and os.path.isfile(os.path.join(sys.argv[1], {marker_name!r}))\n"
            "print('pr root' if ok else 'not given the pr root: %r' % sys.argv[1:])\n"
            "sys.exit(0 if ok else 1)\n")


def read_criteria(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    out = []
    for l in text.splitlines():
        m = re.match(r"^- (C\d+):\s*(.+)$", l.strip())
        if m:
            out.append((m.group(1), m.group(2), m.group(2).rstrip().endswith("[kit]")))
    return out


def load_json(text):
    return json.loads(text)


# ---------- how --tests-pr is decided (spec 7) ----------

# PR text a contributor controls. The --tests-pr switch must never depend on it.
PR_CONTROLLED = re.compile(
    r"github\.event\.pull_request\.(body|title|head\.ref|head\.label|labels)"
    r"|github\.head_ref|github\.event\.(issue|label)\b|pulls/[^\s]*/labels|\.labels\b")


def step_id(step):
    return step_field(step, "id")


def tests_pr_steps(lines):
    """Steps that pass --tests-pr, plus every step whose outputs they read
    (transitively): together they decide the switch."""
    st = steps(lines)
    chosen = [s for s in st if "--tests-pr" in s]
    need(chosen, "the workflow never passes --tests-pr, so a test-writer PR cannot be checked")
    by_id = {step_id(s): s for s in st if step_id(s)}
    seen, todo = [], list(chosen)
    while todo:
        s = todo.pop()
        if s in seen:
            continue
        seen.append(s)
        for ref in re.findall(r"steps\.([\w-]+)\.outputs", s):
            if ref in by_id:
                todo.append(by_id[ref])
    return chosen, seen


def check_tests_pr_decision(lines):
    """--tests-pr must be chosen (never on every PR) and decided from the
    changed-file list, never from the PR body, title, branch name or a label."""
    chosen, deciders = tests_pr_steps(lines)
    for s in chosen:
        for line in run_text(s).splitlines():
            if "run-checks.py" in line and "--tests-pr" in line and not step_field(s, "if"):
                raise Fail("--tests-pr is passed on every PR, so build PRs could edit tests/tickets/: "
                           + line.strip())
    for s in deciders:
        m = PR_CONTROLLED.search(s)
        need(not m, "the --tests-pr switch depends on PR-controlled text "
                    f"({m.group(0) if m else ''}); decide it from the changed-file list only. Step: {s.strip()[:160]!r}")
