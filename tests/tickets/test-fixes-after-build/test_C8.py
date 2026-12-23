"""C8: the other test-writer rules still hold for a built ticket.

Built ticket on main (test_C1.py unchanged and passing) in every case:
- a criterion C2 added with no test and not marked [kit]: red, a FAIL line
  names the ticket and C2; test_C1.py is not red;
- a passing correction plus a change outside the ticket folder: red with a
  FAIL line for tests-pr; test_C1.py is not red;
- a passing correction that writes into main's copy of the ticket folder
  while it runs: red, a FAIL line names the ticket and that test;
  test_C1.py is not red.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

SLUG = "zz-built-ticket"


def run(root):
    with h.Scratch(root) as s:
        crit = ["C1: first invented criterion"]
        crit2 = crit + ["C2: an added invented criterion"]
        base = (crit, {"test_C1.py": h.passing()})

        changed = s.scenario(SLUG, base, (crit2, {"test_C1.py": h.passing()}))
        code, out = s.run(SLUG, changed)
        label = "built ticket, criterion C2 with no test and no [kit]"
        h.expect_red(code, out, label, SLUG, "C2")
        h.expect_not_red(out, label, SLUG, ["test_C1.py"])

        crit3 = crit + ["C3: third invented criterion"]
        base3 = (crit3, {"test_C1.py": h.passing(), "test_C3.py": h.passing(1)})
        changed = s.scenario(SLUG, base3, (crit3, {"test_C1.py": h.passing(), "test_C3.py": h.passing(2)}))
        with open(os.path.join(s.tmp, "pr", "docs", "checks.md"), "a", encoding="utf-8") as f:
            f.write("\nAn extra line outside the ticket folder.\n")
        code, out = s.run(SLUG, changed + ["docs/checks.md"])
        label = "built ticket, passing correction plus a change outside the ticket folder"
        h.need(code == 1 and any("tests-pr" in l for l in h.verdict_lines(out, "FAIL")),
               f"{label}: expected red with a FAIL tests-pr line, got exit {code}\n{h.tail(out)}")
        h.expect_not_red(out, label, SLUG, ["test_C1.py"])
        import shutil
        shutil.copy(os.path.join(s.tmp, "base", "docs", "checks.md"), os.path.join(s.tmp, "pr", "docs", "checks.md"))

        changed = s.scenario(SLUG, base3, (crit3, {"test_C1.py": h.passing(), "test_C3.py": h.tampering(2)}))
        code, out = s.run(SLUG, changed)
        label = "built ticket, passing correction that writes into main's ticket folder"
        h.expect_red(code, out, label, SLUG, "test_C3.py")
        h.expect_not_red(out, label, SLUG, ["test_C1.py"])


if __name__ == "__main__":
    h.main(run)
