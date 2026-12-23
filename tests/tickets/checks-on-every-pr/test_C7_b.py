"""C7 (b): `merge-gate.py <pr-number>` reads the PR head and its check runs
through gh, and merges only on a green "checks" run on that head, passing the
head SHA to the merge so a later push cannot slip in.

A fake gh on PATH answers only the shapes the interface names (spec 9):
- `gh api <path>` (GET, no --jq; --paginate and -H are accepted) for
  repos/<o>/<r>/pulls/<n> and repos/<o>/<r>/commits/<sha>/check-runs (a query
  string is allowed; {owner}/{repo} placeholders are accepted), answering JSON;
- `gh api -X PUT repos/<o>/<r>/pulls/<n>/merge -f sha=<head>` (the merge).
Any other gh call is logged and fails (exit 1), like an unknown API path.
Cases: no run, red run, in-progress run, green run on an older commit (a
commit pushed after the green run): exit 1, REFUSE, and no merge call. Green
run on the head: exit 0 and exactly one merge call, a PUT that carries
sha=<head>.
Live part (not testable offline): the handoff message links the green run.
"""
import json
import os
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

HEAD = "c" * 40
OLD = "d" * 40
PRN = "42"

FAKE_GH = r'''#!/usr/bin/env python3
import json, os, re, sys
state = json.load(open(os.environ["FAKE_GH_STATE"]))
args = sys.argv[1:]
with open(os.environ["FAKE_GH_LOG"], "a") as f:
    f.write(json.dumps(args) + "\n")
def die(msg):
    sys.stderr.write("fake gh: " + msg + "\n")
    sys.exit(1)
if not args or args[0] != "api":
    die("only `gh api` is supported here (spec 9), got: " + " ".join(args))
method, fields, path, i = "GET", [], None, 1
while i < len(args):
    a = args[i]
    if a in ("-X", "--method"):
        method = args[i + 1].upper(); i += 2; continue
    if a.startswith("--method="):
        method = a.split("=", 1)[1].upper(); i += 1; continue
    if a in ("-f", "-F", "--field", "--raw-field"):
        fields.append(args[i + 1]); i += 2; continue
    if a in ("-H", "--header"):
        i += 2; continue
    if a == "--paginate":
        i += 1; continue
    if a in ("--jq", "-q", "--template", "-t"):
        die("--jq/--template are not supported here: read the JSON in Python (spec 9)")
    if a.startswith("-"):
        die("unsupported flag " + a)
    if path is not None:
        die("more than one path")
    path = a; i += 1
if path is None:
    die("no path")
p = path.lstrip("/").split("?", 1)[0]
p = p.replace("{owner}", "o").replace("{repo}", "r")
pr_n = state["pr"]
head = state["head"]
if re.fullmatch(r"repos/o/r/pulls/" + pr_n + r"/merge", p):
    if method != "PUT":
        die("merge must be PUT")
    print(json.dumps({"merged": True, "sha": "f" * 40, "message": "Pull Request successfully merged"}))
    sys.exit(0)
if method != "GET" or fields:
    die("unexpected %s %s %r" % (method, p, fields))
if re.fullmatch(r"repos/o/r/pulls/" + pr_n, p):
    print(json.dumps({"number": int(pr_n), "state": "open", "draft": False, "mergeable": True,
                      "head": {"sha": head, "ref": "feature", "repo": {"full_name": "o/r"}},
                      "base": {"ref": "main", "sha": "e" * 40, "repo": {"full_name": "o/r"}},
                      "html_url": "https://github.com/o/r/pull/" + pr_n}))
    sys.exit(0)
m = re.fullmatch(r"repos/o/r/commits/([0-9a-f]{40})/check-runs", p)
if m:
    # Answered as stored (stale runs included), so the gate must check head_sha itself.
    runs = state["runs"]["check_runs"] if m.group(1) == head else []
    print(json.dumps({"total_count": len(runs), "check_runs": runs}))
    sys.exit(0)
die("404 Not Found: " + path)
'''


def runobj(sha, status="completed", conclusion="success"):
    return {"id": 7, "name": "checks", "head_sha": sha, "status": status, "conclusion": conclusion,
            "html_url": "https://github.com/o/r/runs/7"}


CASES = [
    ("no run", [], False),
    ("red run", [runobj(HEAD, conclusion="failure")], False),
    ("run in progress", [runobj(HEAD, status="in_progress", conclusion=None)], False),
    ("green run on an older commit, then a push", [runobj(OLD)], False),
    ("green run on the head", [runobj(HEAD)], True),
]


def is_merge_call(args):
    return any(re.search(r"/merge(\?|$)", a) for a in args)


def merge_sha_ok(args):
    """A PUT carrying sha=<head> as a field."""
    method = None
    for i, a in enumerate(args):
        if a in ("-X", "--method") and i + 1 < len(args):
            method = args[i + 1].upper()
        elif a.startswith("--method="):
            method = a.split("=", 1)[1].upper()
    fields = [args[i + 1] for i, a in enumerate(args[:-1]) if a in ("-f", "-F", "--field", "--raw-field")]
    return method == "PUT" and f"sha={HEAD}" in fields


def run(root):
    gate = os.path.join(root, "scripts", "merge-gate.py")
    h.need(os.path.isfile(gate), "scripts/merge-gate.py not found")
    tmp = tempfile.mkdtemp(prefix="gate-live-")
    try:
        fakebin = os.path.join(tmp, "bin")
        h.write(os.path.join(fakebin, "gh"), FAKE_GH)
        os.chmod(os.path.join(fakebin, "gh"), 0o755)
        for label, runs, merge in CASES:
            log = os.path.join(tmp, "gh.log")
            if os.path.exists(log):
                os.remove(log)
            st = os.path.join(tmp, "state.json")
            with open(st, "w") as f:
                json.dump({"head": HEAD, "pr": PRN, "runs": {"total_count": len(runs), "check_runs": runs}}, f)
            env = dict(os.environ)
            env.update({"PATH": fakebin + os.pathsep + env.get("PATH", ""), "FAKE_GH_STATE": st,
                        "FAKE_GH_LOG": log, "GH_REPO": "o/r", "GITHUB_REPOSITORY": "o/r",
                        "GH_TOKEN": "fake", "GITHUB_TOKEN": "fake"})
            p = subprocess.run([sys.executable, gate, PRN], capture_output=True, text=True,
                               timeout=120, env=env, cwd=tmp)
            out = (p.stdout + p.stderr).strip()
            calls = []
            if os.path.exists(log):
                calls = [json.loads(l) for l in open(log) if l.strip()]
            merges = [c for c in calls if is_merge_call(c)]
            shown = "\n  ".join(" ".join(c) for c in calls) or "(no gh call)"
            h.need(calls, f"{label}: merge-gate made no gh call; it must read the PR and its check runs via gh. Output: {out[:300]}")
            if merge:
                h.need(p.returncode == 0, f"{label}: expected exit 0, got {p.returncode}: {out[:300]}\n  gh calls:\n  {shown}")
                h.need(len(merges) == 1, f"{label}: expected exactly one merge call, got {len(merges)}\n  gh calls:\n  {shown}")
                h.need(merge_sha_ok(merges[0]),
                       f"{label}: the merge call is not `gh api -X PUT .../pulls/{PRN}/merge -f sha=<head>`: {merges[0]}")
            else:
                h.need(p.returncode == 1, f"{label}: expected exit 1 (refuse), got {p.returncode}: {out[:300]}\n  gh calls:\n  {shown}")
                h.need(not merges, f"{label}: merge-gate called merge while it should refuse: {merges}")
                h.need(re.search(r"REFUSE", out), f"{label}: no REFUSE reason printed: {out[:300]}")
    finally:
        h.cleanup(tmp)


if __name__ == "__main__":
    h.main(run)
