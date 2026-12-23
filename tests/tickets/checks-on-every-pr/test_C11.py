"""C11: a build PR that changes anything under tests/tickets/ goes red.

Behaviour (runner with --changed, no --tests-pr):
- a changed test file of this ticket -> red with 'FAIL tests-untouched';
- a changed criteria.md of another ticket -> red with 'FAIL tests-untouched';
- a new file in a new ticket folder -> red with 'FAIL tests-untouched';
- a changed path elsewhere (README.md, tests/checks/...) -> no tests-untouched failure, green;
- the red holds even when --ticket is given and every ticket test passes.
- --tests-pr cannot be used to slip a build through: with --tests-pr, a
  changed path outside tests/tickets/ is red, and changes under two ticket
  slugs are red.
Static: the workflow passes --changed on pull requests and never passes
--tests-pr unconditionally; the steps that decide --tests-pr (the step that
passes it and every step whose outputs it reads) never reference the PR body,
title, branch name (head.ref, head_ref) or labels. The switch comes from the
changed-file list only (all paths under tests/tickets/<one slug>/).
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def static(root):
    lines = h.workflow_lines(root)
    runs = [h.run_text(s) for s in h.steps(lines)]
    calls = [r for r in runs if "run-checks.py" in r]
    h.need(calls, "no step runs run-checks.py")
    h.need(any("--changed" in r for r in calls), "run-checks.py is never given --changed")
    h.check_tests_pr_decision(lines)


def run(root):
    static(root)
    tmp = h.baseline(root)
    try:
        pr = os.path.join(tmp, "pr")
        for paths in (["tests/tickets/checks-on-every-pr/test_C1.py"],
                      ["README.md", "tests/tickets/some-other-ticket/criteria.md"],
                      ["tests/tickets/zz-new-ticket/test_C1.py"]):
            h.assert_red(tmp, f"build PR changes {paths}", changed=paths, mention="tests-untouched")

        out = h.assert_green(tmp, "build PR changes only README.md and a self-test sample",
                             changed=["README.md", "tests/checks/check-words/README.md"])
        h.need("tests-untouched" not in " ".join(h.fail_lines(out)), "tests-untouched flagged with no tests/tickets change")

        slug = "zz-planted-ticket"
        h.plant_ticket(os.path.join(tmp, "base"), slug, ["C1: planted"], {"test_C1.py": h.PASS_TEST})
        h.plant_ticket(pr, slug, ["C1: planted"], {"test_C1.py": h.PASS_TEST})
        h.assert_red(tmp, "build PR with passing ticket tests that also edits tests/tickets/",
                     "--ticket", slug, changed=[f"tests/tickets/{slug}/test_C1.py"], mention="tests-untouched")

        # --tests-pr must not open a door for build changes. The planted
        # ticket's tests fail (as a test-writer PR's must), so the only
        # reason left to go red is the changed-file list itself.
        h.plant_ticket(os.path.join(tmp, "base"), slug, ["C1: planted"], {"test_C1.py": h.FAIL_TEST})
        h.plant_ticket(pr, slug, ["C1: planted"], {"test_C1.py": h.FAIL_TEST})
        tchg = [f"tests/tickets/{slug}/criteria.md", f"tests/tickets/{slug}/test_C1.py"]
        h.assert_green(tmp, "control: --tests-pr with only this ticket's test files changed, all failing",
                       "--tests-pr", "--ticket", slug, changed=tchg)
        for extra in (["scripts/check-words.py"], ["README.md"], ["tests/captures/zz-x.md"]):
            h.assert_red(tmp, f"--tests-pr but the PR also changes {extra[0]} (outside tests/tickets/)",
                         "--tests-pr", "--ticket", slug, changed=tchg + extra)
        other = "zz-other-ticket"
        h.plant_ticket(pr, other, ["C1: other"], {"test_C1.py": h.FAIL_TEST})
        h.assert_red(tmp, "--tests-pr but the PR changes tests under two ticket slugs",
                     "--tests-pr", "--ticket", slug, changed=tchg + [f"tests/tickets/{other}/test_C1.py"])
    finally:
        h.cleanup(tmp)


if __name__ == "__main__":
    h.main(run)
