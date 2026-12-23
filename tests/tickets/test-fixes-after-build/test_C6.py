"""C6: a brand-new ticket folder still requires every test to fail.

Precondition (so this test means something only once the rule exists): a
passing correction to a built ticket's test is green, as in C1.
Then, with the ticket folder absent on main:
- every new test fails: green;
- one new test passes: red, a FAIL line names it;
- a new test passes even though another one fails: still red (a folder new
  on main is never treated as built).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

SLUG = "zz-new-ticket"


def run(root):
    with h.Scratch(root) as s:
        crit = ["C1: first invented criterion", "C2: second invented criterion"]
        changed = s.scenario(SLUG, (crit, {"test_C1.py": h.passing(), "test_C2.py": h.passing(1)}),
                             (crit, {"test_C1.py": h.passing(), "test_C2.py": h.passing(2)}))
        code, out = s.run(SLUG, changed)
        h.expect_green(code, out, "precondition: built ticket, passing correction to test_C2.py",
                       SLUG, ["test_C2.py"])

        changed = s.scenario(SLUG, None, (crit, {"test_C1.py": h.failing(), "test_C2.py": h.failing()}))
        h.need(len(changed) == 3, f"scenario setup: {changed}")
        code, out = s.run(SLUG, changed)
        h.expect_green(code, out, "new ticket folder, every test fails", SLUG, ["test_C1.py", "test_C2.py"])

        changed = s.scenario(SLUG, None, (crit, {"test_C1.py": h.failing(), "test_C2.py": h.passing()}))
        code, out = s.run(SLUG, changed)
        h.expect_red(code, out, "new ticket folder, test_C2.py already passes", SLUG, "test_C2.py")

        changed = s.scenario(SLUG, None, (crit, {"test_C1.py": h.passing(), "test_C2.py": h.passing()}))
        code, out = s.run(SLUG, changed)
        h.expect_red(code, out, "new ticket folder, every test passes", SLUG, "test_C1.py")
        h.expect_red(code, out, "new ticket folder, every test passes", SLUG, "test_C2.py")


if __name__ == "__main__":
    h.main(run)
