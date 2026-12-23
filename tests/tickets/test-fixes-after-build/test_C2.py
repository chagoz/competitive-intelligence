"""C2: the same correction that fails is red.

Built ticket on main: test_C1.py and test_C2.py both pass. The pull request
changes test_C2.py to a version that fails. Expected: red, with a FAIL line
naming the ticket and test_C2.py, and no FAIL line naming the unchanged,
passing test_C1.py.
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
                             (crit, {"test_C1.py": h.passing(), "test_C2.py": h.failing(2)}))
        h.need(changed == [f"tests/tickets/{SLUG}/test_C2.py"], f"scenario setup: {changed}")
        code, out = s.run(SLUG, changed)
        label = "built ticket, failing correction to test_C2.py"
        h.expect_red(code, out, label, SLUG, "test_C2.py")
        h.expect_not_red(out, label, SLUG, ["test_C1.py"])


if __name__ == "__main__":
    h.main(run)
