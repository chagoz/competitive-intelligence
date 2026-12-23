"""C3: a correction to an unbuilt ticket's test must fail; a passing one is red.

Unbuilt ticket on main: test_C1.py passes, test_C2.py fails (so not every
unchanged test passes), test_C3.py is the one corrected.
- correction to test_C3.py that fails: green, and neither unchanged test is
  red (test_C1.py passing is not judged on fail-first);
- correction to test_C3.py that passes: red, a FAIL line names test_C3.py,
  and none names test_C1.py or test_C2.py.
A ticket whose only test is changed has no unchanged test, so it is not
built: its passing correction is red and its failing correction is green.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

SLUG = "zz-unbuilt-ticket"


def run(root):
    with h.Scratch(root) as s:
        crit = ["C1: first invented criterion", "C2: second invented criterion", "C3: third invented criterion"]
        base = (crit, {"test_C1.py": h.passing(), "test_C2.py": h.failing(), "test_C3.py": h.passing(1)})

        changed = s.scenario(SLUG, base, (crit, {"test_C1.py": h.passing(), "test_C2.py": h.failing(),
                                                 "test_C3.py": h.failing(2)}))
        h.need(changed == [f"tests/tickets/{SLUG}/test_C3.py"], f"scenario setup: {changed}")
        code, out = s.run(SLUG, changed)
        h.expect_green(code, out, "unbuilt ticket, failing correction to test_C3.py", SLUG, ["test_C3.py"])

        changed = s.scenario(SLUG, base, (crit, {"test_C1.py": h.passing(), "test_C2.py": h.failing(),
                                                 "test_C3.py": h.passing(2)}))
        code, out = s.run(SLUG, changed)
        label = "unbuilt ticket, passing correction to test_C3.py"
        h.expect_red(code, out, label, SLUG, "test_C3.py")
        h.expect_not_red(out, label, SLUG, ["test_C1.py", "test_C2.py"])

        crit = ["C1: the only invented criterion"]
        changed = s.scenario(SLUG, (crit, {"test_C1.py": h.passing(1)}), (crit, {"test_C1.py": h.passing(2)}))
        code, out = s.run(SLUG, changed)
        h.expect_red(code, out, "no unchanged test (not built), passing correction to test_C1.py",
                     SLUG, "test_C1.py")
        changed = s.scenario(SLUG, (crit, {"test_C1.py": h.passing(1)}), (crit, {"test_C1.py": h.failing(2)}))
        code, out = s.run(SLUG, changed)
        h.expect_green(code, out, "no unchanged test (not built), failing correction to test_C1.py", SLUG)


if __name__ == "__main__":
    h.main(run)
