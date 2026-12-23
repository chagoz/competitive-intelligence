"""C5: unchanged tests are never red for passing in test-writer mode.

- Built ticket, the pull request changes only criteria.md (a wording fix):
  test_C1.py and test_C2.py are unchanged and pass. Green.
- Unbuilt ticket (test_C2.py fails), the pull request changes only
  criteria.md: the passing test_C1.py and the failing test_C2.py are
  unchanged, so neither is judged on fail-first. Green.
- Built ticket with two unchanged passing tests and one passing correction:
  no FAIL line names an unchanged test.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

SLUG = "zz-wording-ticket"


def run(root):
    with h.Scratch(root) as s:
        old = ["C1: first invented criterion", "C2: second invented criterion"]
        new = ["C1: first invented criterion, worded better", "C2: second invented criterion"]

        changed = s.scenario(SLUG, (old, {"test_C1.py": h.passing(), "test_C2.py": h.passing()}),
                             (new, {"test_C1.py": h.passing(), "test_C2.py": h.passing()}))
        h.need(changed == [f"tests/tickets/{SLUG}/criteria.md"], f"scenario setup: {changed}")
        code, out = s.run(SLUG, changed)
        h.expect_not_red(out, "built ticket, criteria.md wording only", SLUG, ["test_C1.py", "test_C2.py"])
        h.expect_green(code, out, "built ticket, criteria.md wording only", SLUG)

        changed = s.scenario(SLUG, (old, {"test_C1.py": h.passing(), "test_C2.py": h.failing()}),
                             (new, {"test_C1.py": h.passing(), "test_C2.py": h.failing()}))
        code, out = s.run(SLUG, changed)
        h.expect_not_red(out, "unbuilt ticket, criteria.md wording only", SLUG, ["test_C1.py", "test_C2.py"])
        h.expect_green(code, out, "unbuilt ticket, criteria.md wording only", SLUG)

        crit = old + ["C3: third invented criterion"]
        changed = s.scenario(SLUG,
                             (crit, {"test_C1.py": h.passing(), "test_C2.py": h.passing(), "test_C3.py": h.passing(1)}),
                             (crit, {"test_C1.py": h.passing(), "test_C2.py": h.passing(), "test_C3.py": h.passing(2)}))
        code, out = s.run(SLUG, changed)
        h.expect_not_red(out, "built ticket, two unchanged passing tests and a passing correction",
                         SLUG, ["test_C1.py", "test_C2.py"])


if __name__ == "__main__":
    h.main(run)
