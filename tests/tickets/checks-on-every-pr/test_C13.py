"""C13: shown on this ticket itself (process criterion).

Offline part: this ticket's own folder is read by the runner the way any
ticket is. In a temp copy, base/'s tests for checks-on-every-pr are swapped
for stubs (so this test does not run itself recursively):
- every stub passes -> runner with --ticket checks-on-every-pr is green, and
  every [kit] criterion of this ticket is printed as 'KIT Cn';
- the stub for one non-kit criterion (C5) removed -> red;
- the stub for C7 fails -> red.
Live part (not testable offline): the build PR for this ticket said
'Ticket: checks-on-every-pr', its green check run ran these tests from main,
and the merge went through merge-gate.
"""
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

SLUG = "checks-on-every-pr"


def run(root):
    d = os.path.join(root, "tests", "tickets", SLUG)
    crit_path = os.path.join(d, "criteria.md")
    h.need(os.path.isfile(crit_path), f"tests/tickets/{SLUG}/criteria.md not found")
    crits = h.read_criteria(crit_path)
    h.need(len(crits) == 13, f"expected 13 criteria, found {len(crits)}")

    tmp = h.baseline(root)
    try:
        bd = os.path.join(tmp, "base", "tests", "tickets", SLUG)

        def stub(fail=(), drop=()):
            for f in os.listdir(bd):
                if re.fullmatch(r"test_C\d+(_\w+)?\.py", f):
                    os.remove(os.path.join(bd, f))
            for c, _, kit in crits:
                if kit or c in drop:
                    continue
                h.write(os.path.join(bd, f"test_{c}.py"), h.FAIL_TEST if c in fail else h.PASS_TEST)

        stub()
        out = h.assert_green(tmp, f"--ticket {SLUG} with every test stubbed to pass", "--ticket", SLUG)
        for c, _, kit in crits:
            if kit:
                h.need(re.search(rf"^KIT {c}\b", out, re.M), f"[kit] criterion {c} not printed as 'KIT {c}'")
        stub(drop=("C5",))
        h.assert_red(tmp, f"--ticket {SLUG} with C5's test removed", "--ticket", SLUG)
        stub(fail=("C7",))
        h.assert_red(tmp, f"--ticket {SLUG} with C7's test failing", "--ticket", SLUG)
    finally:
        h.cleanup(tmp)


if __name__ == "__main__":
    h.main(run)
