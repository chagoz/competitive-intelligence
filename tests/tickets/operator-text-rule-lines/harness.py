"""Shared helpers for the operator-text-rule-lines ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network. Event files and changed-file lists are written to a temp folder
outside <pr_root> and removed after. Every pull request text is invented.

What the tests rely on (stated in criteria.md, Reading chosen):
- `python3 -I -B <pr_root>/scripts/pr-context.py rules <event file> <changed
  file>`, run from <pr_root> with no GITHUB_OUTPUT set. The event file is a
  GitHub pull_request event (body at pull_request.body, may be null); the
  changed file lists paths one per line.
- PASS / FAIL are read from any output line (stdout and stderr) that starts
  with that word once leading spaces are dropped.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

SCRIPT = "scripts/pr-context.py"
WORKFLOW = ".github/workflows/checks.yml"
CHECKS_DOC = "docs/checks.md"
TIMEOUT = 60

# One changed path per kind of operator text the ticket names.
OPERATOR_KINDS = {
    "CHANGELOG.md": ["CHANGELOG.md"],
    "README.md": ["README.md"],
    "skills/": ["skills/weekly-digest/SKILL.md"],
    "templates/": ["templates/digest-template.md"],
    "docs/": ["docs/checks.md"],
}
NOT_OPERATOR = ["scripts/check-words.py", "tests/checks/check-words/pass/clean/sample.md"]


class Fail(Exception):
    pass


def main(fn):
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
    except Exception as e:  # a crash is a failure, never a pass
        print(f"FAIL {name}: test crashed: {type(e).__name__}: {e}")
        sys.exit(1)
    print(f"PASS {name}")
    sys.exit(0)


def need(cond, msg):
    if not cond:
        raise Fail(msg)


def tail(text, n=15):
    return "\n".join(text.splitlines()[-n:])


def body_of(*lines):
    """A pull request body: invented prose around the given lines."""
    head = ["Ticket: none", "", "Moves the digest opening line above the table.", ""]
    foot = ["", "Checked on the Groundline example pages."]
    return "\r\n".join(head + list(lines) + foot)


def run_rules(root, body, changed, keep_null=False):
    """Run pr-context.py rules on a planted event and changed list. Returns (code, output)."""
    script = os.path.join(root, SCRIPT)
    need(os.path.isfile(script), f"{SCRIPT} not found")
    tmp = tempfile.mkdtemp(prefix="rule-lines-")
    try:
        event = {
            "action": "edited",
            "number": 4242,
            "pull_request": {"number": 4242, "title": "Move the digest opening line",
                             "body": None if keep_null else body,
                             "head": {"sha": "c" * 40, "ref": "build/opening-line"},
                             "base": {"ref": "main"}},
            "repository": {"full_name": "example/archive"},
        }
        ev = os.path.join(tmp, "event.json")
        with open(ev, "w", encoding="utf-8") as f:
            json.dump(event, f, ensure_ascii=False)
        ch = os.path.join(tmp, "changed.txt")
        with open(ch, "w", encoding="utf-8") as f:
            f.write("".join(p + "\n" for p in changed))
        env = {k: v for k, v in os.environ.items()
               if k not in ("GITHUB_OUTPUT", "GITHUB_EVENT_PATH", "GH_TOKEN", "GITHUB_TOKEN")}
        try:
            p = subprocess.run([sys.executable, "-I", "-B", script, "rules", ev, ch], cwd=root,
                               capture_output=True, text=True, timeout=TIMEOUT, env=env)
        except subprocess.TimeoutExpired:
            raise Fail(f"pr-context.py rules timed out after {TIMEOUT}s")
        return p.returncode, p.stdout + p.stderr
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def lines_starting(out, word):
    return [l.strip() for l in out.splitlines() if l.strip().startswith(word)]


def expect_pass(root, label, body, changed, keep_null=False):
    code, out = run_rules(root, body, changed, keep_null)
    need(code == 0, f"{label}: expected exit 0, got {code}\n{tail(out)}")
    need(lines_starting(out, "PASS"), f"{label}: exit 0 but no line starting PASS\n{tail(out)}")
    need(not lines_starting(out, "FAIL"), f"{label}: exit 0 but a FAIL line: {lines_starting(out, 'FAIL')}")


def expect_fail(root, label, body, changed, keep_null=False, naming=None, words=None):
    """naming: text the FAIL line must hold. words: list of lowercase words the FAIL line must all hold."""
    code, out = run_rules(root, body, changed, keep_null)
    need(code == 1, f"{label}: expected exit 1, got {code}\n{tail(out)}")
    fails = lines_starting(out, "FAIL")
    need(fails, f"{label}: exit 1 but no line starting FAIL\n{tail(out)}")
    need(not lines_starting(out, "PASS"), f"{label}: red, but a PASS line too: {lines_starting(out, 'PASS')}")
    if naming:
        need(any(naming in l for l in fails), f"{label}: no FAIL line names '{naming}': {fails}")
    if words:
        need(any(all(w in l.lower() for w in words) for l in fails),
             f"{label}: no FAIL line says {words}: {fails}")


# ---------- workflow text (no YAML library) ----------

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


def indent(line):
    return len(line) - len(line.lstrip(" "))


def workflow_steps(root):
    """Every step of the workflow as a text chunk, in file order."""
    path = os.path.join(root, WORKFLOW)
    need(os.path.isfile(path), f"{WORKFLOW} not found")
    with open(path, encoding="utf-8") as f:
        lines = [strip_comment(l) for l in f.read().splitlines()]
    out, cur, in_steps, steps_indent, dash = [], None, False, None, None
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
    return m.group(1).strip() if m else None


def run_text(step):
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
