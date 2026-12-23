"""C2: a sentence saying what the system did fails anywhere in a message;
worded lines in the first person still pass.

Every fixture is one message with a bold first line, otherwise clean.
Asserts:
 1. Each fixtures/c2/fail-*.md exits 1 with a FAIL line naming M8 or M18:
    "I checked" after another sentence on its line, "I changed" after a
    colon, "I made sure" after a comma, "I checked" inside a list item, and
    "I checked" inside the italic ℹ️ line.
 2. Each fixtures/c2/pass-*.md exits 0 with no FAIL line: the worded update
    line ending "Say **update** and I'll walk you through it.", the option
    labels "I shared it" and "I'll send it", and third-person sentences
    ("Groundline changed ...", "Cyclometric checked in ...", "Make sure ...").
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def test(root):
    errors = []
    fails, passes = h.fixtures("c2", "fail-"), h.fixtures("c2", "pass-")
    if len(fails) < 5 or len(passes) < 4:
        raise h.Fail("fixtures/c2 is missing cases")
    for rel in fails:
        errors += h.expect_fail(root, h.fixture(rel), rel, ["M8", "M18"])
    for rel in passes:
        errors += h.expect_pass(root, h.fixture(rel), rel)
    return errors


if __name__ == "__main__":
    h.main(test)
