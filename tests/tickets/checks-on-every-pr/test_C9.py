"""C9: before the build, a non-builder agent writes one test per criterion in
tests/tickets/<ticket>/, merged alone; on that PR each must fail.

Files: tests/tickets/checks-on-every-pr/criteria.md lists C1..C13 in the
'- Cn: text' form, and each non-kit criterion has a test_Cn.py or
test_Cn_x.py.
Behaviour (runner, test-writer PR mode): a planted ticket whose tests are new
in pr/ only, with --changed listing them and --tests-pr:
- every ticket test fails -> green, and no 'FAIL tests-untouched';
- one ticket test passes -> red;
- a non-kit criterion with no test -> red;
- the PR's copies run: pr's test passes while main's copy fails -> red;
- a changed path outside tests/tickets/ -> red; changes under two slugs -> red.
Static: the workflow passes --tests-pr only behind a condition, and the steps
that decide it never read the PR body, title, branch name or labels (spec 7:
decided from the changed-file list only).
Live part (not testable offline): that the test PR was merged alone, before
the build, by an agent that is not the builder.
"""
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

SLUG = "zz-planted-ticket"


def own_folder(root):
    d = os.path.join(root, "tests", "tickets", "checks-on-every-pr")
    crit = os.path.join(d, "criteria.md")
    h.need(os.path.isfile(crit), "tests/tickets/checks-on-every-pr/criteria.md not found")
    cs = h.read_criteria(crit)
    ids = [c for c, _, _ in cs]
    h.need(ids == [f"C{i}" for i in range(1, 14)], f"criteria.md must list C1..C13 in order as '- Cn: text', found {ids}")
    files = os.listdir(d)
    for c, _, kit in cs:
        if kit:
            continue
        h.need(any(re.fullmatch(rf"test_{c}(_\w+)?\.py", f) for f in files), f"{c} is not [kit] and has no test file")


def run(root):
    own_folder(root)
    lines = h.workflow_lines(root)
    runs = "\n".join(h.run_text(s) for s in h.steps(lines))
    h.need("--tests-pr" in runs, "the workflow never passes --tests-pr, so a test-writer PR cannot be checked")
    h.check_tests_pr_decision(lines)

    tmp = h.baseline(root)
    try:
        pr = os.path.join(tmp, "pr")
        changed = [f"tests/tickets/{SLUG}/criteria.md", f"tests/tickets/{SLUG}/test_C1.py",
                   f"tests/tickets/{SLUG}/test_C2.py"]
        crit = ["C1: first planted criterion", "C2: second planted criterion", "C3: judged by the kit [kit]"]

        h.plant_ticket(pr, SLUG, crit, {"test_C1.py": h.FAIL_TEST, "test_C2.py": h.FAIL_TEST})
        out = h.assert_green(tmp, "test-writer PR, every ticket test fails", "--tests-pr", "--ticket", SLUG, changed=changed)
        h.need("tests-untouched" not in " ".join(h.fail_lines(out)), "test-writer PR flagged tests-untouched")

        h.plant_ticket(pr, SLUG, crit, {"test_C1.py": h.FAIL_TEST, "test_C2.py": h.PASS_TEST})
        h.assert_red(tmp, "test-writer PR, one ticket test already passes", "--tests-pr", "--ticket", SLUG, changed=changed)

        h.plant_ticket(pr, SLUG, crit, {"test_C1.py": h.FAIL_TEST})
        h.assert_red(tmp, "test-writer PR, a non-kit criterion has no test", "--tests-pr", "--ticket", SLUG,
                     changed=changed[:2])

        # The PR's copies are what run (main has none yet, or an older one).
        h.plant_ticket(os.path.join(tmp, "base"), SLUG, crit, {"test_C1.py": h.FAIL_TEST, "test_C2.py": h.FAIL_TEST})
        h.plant_ticket(pr, SLUG, crit, {"test_C1.py": h.FAIL_TEST, "test_C2.py": h.PASS_TEST})
        h.assert_red(tmp, "test-writer PR whose own test passes while main's copy fails "
                          "(the runner must run the PR's copies)", "--tests-pr", "--ticket", SLUG, changed=changed)
        shutil.rmtree(os.path.join(tmp, "base", "tests", "tickets", SLUG))

        h.plant_ticket(pr, SLUG, crit, {"test_C1.py": h.FAIL_TEST, "test_C2.py": h.FAIL_TEST})
        h.assert_red(tmp, "--tests-pr with a changed path outside tests/tickets/", "--tests-pr", "--ticket", SLUG,
                     changed=changed + ["scripts/run-checks.py"])
        h.plant_ticket(pr, "zz-second-ticket", ["C1: x"], {"test_C1.py": h.FAIL_TEST})
        h.assert_red(tmp, "--tests-pr with changes under two ticket slugs", "--tests-pr", "--ticket", SLUG,
                     changed=changed + ["tests/tickets/zz-second-ticket/test_C1.py"])
    finally:
        h.cleanup(tmp)


if __name__ == "__main__":
    h.main(run)
