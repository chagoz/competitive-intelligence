"""C3: `--changelog` fails U3 when an update headline is more than one
sentence (. ! or ? then a space and more text inside the bold), or when a
fix entry (patch number above 0) has any text after its headline's closing
** on the same line.

Every case plants one entry as the newest line of a fresh copy's
CHANGELOG.md and runs `--changelog <copy>`.
- 99.0.0 `**Your digest now opens with the change Claimwise made this week. It
  also names who made it.**`: exit 1, a FAIL line naming CHANGELOG.md, the
  planted line and U3.
- 99.0.1 `**Your digest now opens with the change Claimwise made this week.**
  It also names who made it.`: same.
- 99.0.0 with that same text after the one-sentence headline: exit 0, no
  FAIL line.
- 99.0.1 with nothing after the headline: exit 0, no FAIL line.
Exit 0 pass, 1 fail.
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

ONE = "Your digest now opens with the change Claimwise made this week."
MORE = "It also names who made it."


def test(root):
    errors = []
    work = h.workdir()
    copies = h.Copies(root, work)
    try:
        code, out, n = h.check_entry(copies, "99.0.0", f"{ONE} {MORE}")
        h.expect_rule(errors, f"99.0.0 two-sentence headline {ONE + ' ' + MORE!r}", code, out, "U3", n)
        code, out, n = h.check_entry(copies, "99.0.1", ONE, MORE)
        h.expect_rule(errors, f"99.0.1 headline {ONE!r} with {MORE!r} after it", code, out, "U3", n)
        code, out, _ = h.check_entry(copies, "99.0.0", ONE, MORE)
        h.expect_pass(errors, f"99.0.0 headline {ONE!r} with {MORE!r} after it", code, out)
        code, out, _ = h.check_entry(copies, "99.0.1", ONE)
        h.expect_pass(errors, f"99.0.1 headline {ONE!r} with nothing after it", code, out)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return errors


if __name__ == "__main__":
    h.main(test)
