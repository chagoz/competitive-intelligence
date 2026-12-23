"""C4: a new test added to a built ticket must still fail first.

Built ticket on main: test_C1.py passes. The pull request adds a test file
that is not on main:
- test_C1_b.py that fails: green, and test_C1.py is not red;
- test_C1_b.py that passes: red, a FAIL line names test_C1_b.py;
- a new criterion C2 (criteria.md changed) with a new test_C2.py that fails:
  green; the same test_C2.py passing: red naming test_C2.py.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

SLUG = "zz-built-ticket"


def run(root):
    with h.Scratch(root) as s:
        crit = ["C1: first invented criterion"]
        base = (crit, {"test_C1.py": h.passing()})

        changed = s.scenario(SLUG, base, (crit, {"test_C1.py": h.passing(), "test_C1_b.py": h.failing()}))
        h.need(changed == [f"tests/tickets/{SLUG}/test_C1_b.py"], f"scenario setup: {changed}")
        code, out = s.run(SLUG, changed)
        h.expect_green(code, out, "built ticket, new failing test_C1_b.py", SLUG, ["test_C1_b.py"])

        changed = s.scenario(SLUG, base, (crit, {"test_C1.py": h.passing(), "test_C1_b.py": h.passing()}))
        code, out = s.run(SLUG, changed)
        label = "built ticket, new test_C1_b.py that already passes"
        h.expect_red(code, out, label, SLUG, "test_C1_b.py")
        h.expect_not_red(out, label, SLUG, ["test_C1.py"])

        crit2 = crit + ["C2: an added invented criterion"]
        changed = s.scenario(SLUG, base, (crit2, {"test_C1.py": h.passing(), "test_C2.py": h.failing()}))
        code, out = s.run(SLUG, changed)
        h.expect_green(code, out, "built ticket, new criterion C2 with a failing test_C2.py", SLUG, ["test_C2.py"])

        changed = s.scenario(SLUG, base, (crit2, {"test_C1.py": h.passing(), "test_C2.py": h.passing()}))
        code, out = s.run(SLUG, changed)
        h.expect_red(code, out, "built ticket, new criterion C2 whose test_C2.py already passes", SLUG, "test_C2.py")


if __name__ == "__main__":
    h.main(run)
