"""C7 (a): the merge step refuses a PR unless the latest commit has a green
check run; a commit pushed after a green run makes it refuse again.

Runs scripts/merge-gate.py --decide --head <sha> --runs <checks.json> on
crafted GitHub check-runs responses. MERGE (exit 0) only for a completed run
named "checks" with conclusion success on --head. REFUSE: <reason> (exit 1)
for: no run, empty response, a run on another SHA (pushed after green),
queued, in progress, failure, cancelled, skipped, neutral, timed out,
action required, stale, a green run with another name only. A fake gh on PATH
proves --decide makes no GitHub call. The workflow's check run is named
"checks" (job id or job name), so the gate looks at the right run.
"""
import json
import os
import re
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

HEAD = "a" * 40
OLD = "b" * 40


def runobj(name="checks", sha=HEAD, status="completed", conclusion="success", rid=1):
    return {"id": rid, "name": name, "head_sha": sha, "status": status, "conclusion": conclusion,
            "html_url": f"https://github.com/o/r/runs/{rid}", "app": {"slug": "github-actions"}}


def resp(*runs):
    return {"total_count": len(runs), "check_runs": list(runs)}


CASES = [
    ("no run at all", resp(), False),
    ("green run on the head", resp(runobj()), True),
    ("red run on the head", resp(runobj(conclusion="failure")), False),
    ("queued", resp(runobj(status="queued", conclusion=None)), False),
    ("in progress", resp(runobj(status="in_progress", conclusion=None)), False),
    ("cancelled", resp(runobj(conclusion="cancelled")), False),
    ("skipped", resp(runobj(conclusion="skipped")), False),
    ("neutral", resp(runobj(conclusion="neutral")), False),
    ("timed out", resp(runobj(conclusion="timed_out")), False),
    ("action required", resp(runobj(conclusion="action_required")), False),
    ("stale", resp(runobj(conclusion="stale")), False),
    ("green run on an older commit (a commit was pushed after it)", resp(runobj(sha=OLD)), False),
    ("green run with another name only", resp(runobj(name="lint")), False),
    ("green 'lint' and red 'checks'", resp(runobj(name="lint", rid=2), runobj(conclusion="failure")), False),
    ("green 'checks' and an unrelated red 'lint'", resp(runobj(), runobj(name="lint", conclusion="failure", rid=2)), True),
    ("green 'checks' on old commit, in-progress 'checks' on head",
     resp(runobj(sha=OLD), runobj(status="in_progress", conclusion=None, rid=2)), False),
]


def run(root):
    lines = h.workflow_lines(root)
    js = h.jobs(lines)
    # A job's check run is named after its name: if it has one, else its id.
    shown = [(j[0], h.job_name(lines, j)) for j in js]
    h.need(any((name or jid) == "checks" for jid, name in shown),
           f"no job whose check run is named 'checks' (jobs as id/name: {shown})")

    gate = os.path.join(root, "scripts", "merge-gate.py")
    h.need(os.path.isfile(gate), "scripts/merge-gate.py not found")
    tmp = tempfile.mkdtemp(prefix="gate-test-")
    try:
        fakebin = os.path.join(tmp, "bin")
        mark = os.path.join(tmp, "gh-called")
        h.write(os.path.join(fakebin, "gh"), f"#!/bin/sh\necho called >> '{mark}'\nexit 1\n")
        os.chmod(os.path.join(fakebin, "gh"), 0o755)
        env = dict(os.environ)
        env["PATH"] = fakebin + os.pathsep + env.get("PATH", "")
        env["GH_TOKEN"] = "invalid"
        env["GITHUB_TOKEN"] = "invalid"
        for label, data, merge in CASES:
            jp = os.path.join(tmp, "checks.json")
            with open(jp, "w") as f:
                json.dump(data, f)
            p = subprocess.run([sys.executable, gate, "--decide", "--head", HEAD, "--runs", jp],
                               capture_output=True, text=True, timeout=60, env=env, cwd=tmp)
            out = (p.stdout + p.stderr).strip()
            if merge:
                h.need(p.returncode == 0 and re.search(r"^MERGE\b", p.stdout, re.M),
                       f"{label}: expected MERGE / exit 0, got exit {p.returncode}: {out[:300]}")
                h.need("REFUSE" not in p.stdout, f"{label}: prints both MERGE and REFUSE")
            else:
                h.need(p.returncode == 1, f"{label}: expected exit 1 (refuse), got {p.returncode}: {out[:300]}")
                m = re.search(r"^REFUSE:\s*(\S.*)$", p.stdout, re.M)
                h.need(m, f"{label}: no 'REFUSE: <reason>' line: {out[:300]}")
                h.need(not re.search(r"^MERGE\b", p.stdout, re.M), f"{label}: prints MERGE while refusing")
        h.need(not os.path.exists(mark), "--decide called gh: the offline mode must not touch GitHub")
    finally:
        h.cleanup(tmp)


if __name__ == "__main__":
    h.main(run)
