#!/usr/bin/env python3
"""Merge a pull request only when its latest commit has a green "checks" run.

Usage:
  python3 scripts/merge-gate.py <pr-number> [--repo owner/name]
  python3 scripts/merge-gate.py --decide --head <sha> --runs <checks.json>

The repository is private on GitHub's free plan, so GitHub itself cannot
block a merge on a red check. Every agent merges through this script instead
of a merge button or a plain API call (docs/checks.md).

It reads the pull request's head commit and the check runs on that commit
(gh api, no --jq), and merges with sha=<head>: if a commit is pushed after the
green run, GitHub refuses the merge. It refuses when there is no "checks" run
on the head, or when any "checks" run on the head is queued, in progress, or
ended in anything but success. The --decide form makes the same decision on a saved check-runs
response, with no GitHub call.

Prints MERGE or MERGED with the link of the green run (the handoff links it),
or REFUSE: <reason>. Exit 0 when it merged (or would merge), 1 when it refused.
"""
import json
import os
import re
import subprocess
import sys

CHECK_NAME = "checks"


def decide(head, response):
    """Return (merge, reason or run link)."""
    runs = response.get("check_runs") or []
    named = [r for r in runs if r.get("name") == CHECK_NAME]
    on_head = [r for r in named if r.get("head_sha") == head]
    if not on_head:
        if named:
            return False, f"the '{CHECK_NAME}' run is on an older commit; a commit was pushed after it, wait for its run"
        return False, f"no '{CHECK_NAME}' run on the latest commit {head[:7]}"
    # Every run named "checks" on the head, old ones included (filter=all),
    # must be green: a pull request could add its own workflow with a job of
    # that name that always passes. This fails safe: a stale red run keeps
    # the gate shut until a new commit gets a fresh run.
    for run in sorted(on_head, key=lambda r: r.get("id") or 0):
        if run.get("status") != "completed":
            return False, f"a '{CHECK_NAME}' run is {run.get('status') or 'not finished'}; wait for it to end"
        if run.get("conclusion") != "success":
            return False, f"a '{CHECK_NAME}' run ended as {run.get('conclusion')}: {run.get('html_url', '')}"
    run = max(on_head, key=lambda r: r.get("id") or 0)
    return True, run.get("html_url", "")


def gh(*args):
    p = subprocess.run(["gh", "api"] + list(args), capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"gh api {' '.join(args)}: {p.stderr.strip() or p.stdout.strip()}")
    return json.loads(p.stdout) if p.stdout.strip() else {}


def repo_name(explicit):
    if explicit:
        return explicit
    for key in ("GH_REPO", "GITHUB_REPOSITORY"):
        if os.environ.get(key):
            return os.environ[key]
    p = subprocess.run(["git", "remote", "get-url", "origin"], capture_output=True, text=True)
    m = re.search(r"github\.com[:/]([^/]+/[^/.]+?)(?:\.git)?$", p.stdout.strip())
    if m:
        return m.group(1)
    raise RuntimeError("cannot tell the repository: pass --repo owner/name")


def refuse(reason):
    print(f"REFUSE: {reason}")
    return 1


def main(argv):
    if "--decide" in argv:
        try:
            head = argv[argv.index("--head") + 1]
            with open(argv[argv.index("--runs") + 1], encoding="utf-8") as f:
                response = json.load(f)
        except (ValueError, IndexError, OSError, json.JSONDecodeError) as e:
            return refuse(f"cannot read the inputs: {e}")
        ok, why = decide(head, response)
        if ok:
            print(f"MERGE green run: {why}")
            return 0
        return refuse(why)

    args = [a for a in argv if not a.startswith("--")]
    repo = argv[argv.index("--repo") + 1] if "--repo" in argv else None
    if repo in args:
        args.remove(repo)
    if len(args) != 1 or not args[0].isdigit():
        print(__doc__.strip())
        return 1
    number = args[0]
    try:
        repo = repo_name(repo)
        pr = gh(f"repos/{repo}/pulls/{number}")
        if pr.get("state") != "open":
            return refuse(f"pull request {number} is {pr.get('state')}")
        head = pr["head"]["sha"]
        runs = gh(f"repos/{repo}/commits/{head}/check-runs?filter=all&per_page=100")
    except (RuntimeError, KeyError, json.JSONDecodeError) as e:
        return refuse(f"cannot read the pull request or its checks: {e}")
    ok, why = decide(head, runs)
    if not ok:
        return refuse(why)
    try:
        gh("-X", "PUT", f"repos/{repo}/pulls/{number}/merge", "-f", f"sha={head}", "-f", "merge_method=merge")
    except (RuntimeError, json.JSONDecodeError) as e:
        return refuse(f"GitHub refused the merge (a commit may have been pushed since the green run): {e}")
    print(f"MERGED pull request {number} at {head[:7]}. Green run: {why}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
