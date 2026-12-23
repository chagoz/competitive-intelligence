"""C6: every push to main runs the same checks, so a merge that went around
them shows red on main.

Static (workflow): a push trigger filtered to main with no paths filter; no
job or step that runs the checks is limited to pull requests by an if:; on a
push the pr/ checkout falls back to the pushed commit (head.sha is empty on a
push, so actions/checkout takes github.sha, unless the ref expression forces
something else).
Behaviour: the runner run the way a push runs it (no --changed, no --ticket)
on a tree that went around the checks (a check-words violation on main) is
red, and green on the clean tree.
Live part (not testable offline): a real push to main showing a red run.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def static(root):
    lines = h.workflow_lines(root)
    ev = h.triggers(lines)
    h.need("push" in ev, f"no push trigger; triggers: {sorted(ev)}")
    conf = "\n".join(ev["push"])
    h.need("main" in h.branches_of(ev["push"]), f"push is not filtered to branch main: {ev['push']}")
    h.need(not re.search(r"paths(-ignore)?\s*:|tags\s*:", conf), "push trigger has a paths/tags filter, so some pushes to main skip the checks")
    st = h.steps(lines)

    def excludes_push(cond):
        return bool(cond) and bool(re.search(r"pull_request|event_name\s*==|github\.event\.pull_request\.", cond)) \
            and not re.search(r"push", cond)

    # job-level if: lines (outside every step)
    in_step = set()
    for s in st:
        for l in s.splitlines():
            in_step.add(l)
    for l in lines:
        m = re.match(r"^\s*if\s*:\s*(.+)$", l)
        if m and l not in in_step:
            h.need(not excludes_push(m.group(1)), f"a job-level if: limits the checks to pull requests: {m.group(1).strip()}")
    runner_steps = [s for s in st if "run-checks.py" in h.run_text(s)]
    h.need(runner_steps, "no step runs run-checks.py")
    h.need(any(not excludes_push(h.step_field(s, "if") or "") for s in runner_steps),
           "every step that runs run-checks.py is limited to pull requests by its if:")
    pr = [s for s in st if re.search(r"uses\s*:\s*actions/checkout@", s) and h.step_field(s, "path") in ("pr", "./pr")]
    h.need(pr, "no checkout with path: pr")
    ref = h.step_field(pr[0], "ref") or ""
    h.need(not re.search(r"\|\|\s*['\"]?(main|refs/heads/main)", ref),
           f"on push the pr/ checkout falls back to the branch name instead of the pushed commit: {ref}")


def behaviour(root):
    tmp = h.baseline(root)
    try:
        for t in ("base", "pr"):  # on a push both are the pushed commit
            h.write(os.path.join(tmp, t, "docs", "zz-planted.md"), "# Planted\n\n" + h.words_violation())
        h.assert_red(tmp, "push of a commit that went around the checks", mention="check-words")
    finally:
        h.cleanup(tmp)


def run(root):
    static(root)
    behaviour(root)


if __name__ == "__main__":
    h.main(run)
