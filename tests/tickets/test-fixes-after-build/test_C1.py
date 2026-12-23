"""C1: a correction to a built ticket's test that passes is green.

Built ticket on main: test_C1.py and test_C2.py both pass. The pull request
changes only test_C2.py, to another version that still passes. Expected:
green, with a PASS line naming the ticket and test_C2.py. A second case adds
a [kit] criterion and a third test: C1 unchanged and passing, C3 corrected
and passing, still green.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

SLUG = "zz-built-ticket"


def run(root):
    with h.Scratch(root) as s:
        crit = ["C1: first invented criterion", "C2: second invented criterion"]
        changed = s.scenario(SLUG,
                             (crit, {"test_C1.py": h.passing(), "test_C2.py": h.passing(1)}),
                             (crit, {"test_C1.py": h.passing(), "test_C2.py": h.passing(2)}))
        h.need(changed == [f"tests/tickets/{SLUG}/test_C2.py"], f"scenario setup: {changed}")
        code, out = s.run(SLUG, changed)
        h.expect_green(code, out, "built ticket, passing correction to test_C2.py", SLUG, ["test_C2.py"])

        crit = ["C1: first invented criterion", "C2: judged by the kit [kit]", "C3: third invented criterion"]
        changed = s.scenario(SLUG,
                             (crit, {"test_C1.py": h.passing(), "test_C3.py": h.passing(1)}),
                             (crit, {"test_C1.py": h.passing(), "test_C3.py": h.passing(2)}))
        code, out = s.run(SLUG, changed)
        h.expect_green(code, out, "built ticket with a [kit] criterion, passing correction to test_C3.py",
                       SLUG, ["test_C3.py"])


if __name__ == "__main__":
    h.main(run)
