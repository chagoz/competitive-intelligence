"""C10: a build PR names its ticket; its check runs main's copy of that
ticket's tests on the PR's files, red if a criterion has no test or a test
fails.

Static (workflow): the PR body's 'Ticket: <slug>' line is read through env:
(never pasted into the shell) and turned into --ticket.
Behaviour (runner with --ticket, planted ticket in base/):
- all tests pass -> green; each test is given the pr root (a marker file only
  pr/ has);
- a test passes only in pr/'s copy but fails in base/'s copy -> red (main's
  copy is what runs);
- a test passes in base/ while pr/'s copy is deleted -> green;
- one test fails -> red; one test exits 2 -> red;
- a non-kit criterion without a test -> red;
- a criterion with two test files (test_C2_a, test_C2_b), one failing -> red;
- --ticket naming a ticket main does not have -> red.
"""
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

SLUG = "zz-planted-ticket"
MARK = "zz-pr-only-marker.txt"
CRIT = ["C1: first planted criterion", "C2: second planted criterion"]


def static(root):
    lines = h.workflow_lines(root)
    text = "\n".join(lines)
    st = h.steps(lines)
    runs = "\n".join(h.run_text(s) for s in st)
    h.need("--ticket" in runs, "the workflow never passes --ticket to run-checks.py")
    h.need(re.search(r"Ticket:", text), "the workflow never looks for a 'Ticket:' line")
    h.need(re.search(r"github\.event\.pull_request\.body|GITHUB_EVENT_PATH", text),
           "the workflow does not read the PR body (github.event.pull_request.body or the event file)")
    h.need(not re.search(r"\$\{\{\s*github\.event\.pull_request\.body", runs),
           "the PR body is pasted into a run: script; pass it through env:")


def behaviour(root):
    tmp = h.baseline(root)
    try:
        base, pr = os.path.join(tmp, "base"), os.path.join(tmp, "pr")
        h.write(os.path.join(pr, MARK), "pr only\n")
        arg = ("--ticket", SLUG)

        h.plant_ticket(base, SLUG, CRIT, {"test_C1.py": h.marker_test(MARK), "test_C2.py": h.PASS_TEST})
        h.assert_green(tmp, "every ticket test passes (and gets the pr root)", *arg)

        h.plant_ticket(base, SLUG, CRIT, {"test_C1.py": h.marker_test(MARK), "test_C2.py": h.FAIL_TEST})
        h.plant_ticket(pr, SLUG, CRIT, {"test_C1.py": h.PASS_TEST, "test_C2.py": h.PASS_TEST})
        h.assert_red(tmp, "main's test_C2 fails, the PR's own copy passes", *arg)
        shutil.rmtree(os.path.join(pr, "tests", "tickets", SLUG))

        h.plant_ticket(base, SLUG, CRIT, {"test_C1.py": h.marker_test(MARK), "test_C2.py": h.PASS_TEST})
        h.assert_green(tmp, "main has the tests, the PR has no copy of them", *arg)

        h.plant_ticket(base, SLUG, CRIT, {"test_C1.py": h.marker_test(MARK), "test_C2.py": h.ERROR_TEST})
        h.assert_red(tmp, "a ticket test exits 2", *arg)

        h.plant_ticket(base, SLUG, CRIT, {"test_C1.py": h.marker_test(MARK)})
        h.assert_red(tmp, "C2 has no test file", *arg)

        h.plant_ticket(base, SLUG, CRIT, {"test_C1.py": h.marker_test(MARK),
                                          "test_C2_a.py": h.PASS_TEST, "test_C2_b.py": h.FAIL_TEST})
        h.assert_red(tmp, "test_C2_b fails while test_C2_a passes", *arg)

        h.plant_ticket(base, SLUG, CRIT, {"test_C1.py": h.marker_test(MARK),
                                          "test_C2_a.py": h.PASS_TEST, "test_C2_b.py": h.PASS_TEST})
        h.assert_green(tmp, "test_C2_a and test_C2_b both pass", *arg)

        os.remove(os.path.join(pr, MARK))
        h.assert_red(tmp, "the pr root lacks the marker, so test_C1 (run on the pr root) fails", *arg)

        h.assert_red(tmp, "--ticket names a ticket main does not have", "--ticket", "zz-no-such-ticket")
    finally:
        h.cleanup(tmp)


def run(root):
    static(root)
    behaviour(root)


if __name__ == "__main__":
    h.main(run)
