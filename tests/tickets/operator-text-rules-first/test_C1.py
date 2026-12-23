"""C1: `--changelog` fails U1 when an update headline holds a word from the
"Words an update headline never uses:" line of rules/language-guidelines.md
(it says how the system works, not what changes for the operator).

Every case plants one entry, version 99.0.0 (minor, above any cutoff), as
the newest line of a fresh copy's CHANGELOG.md, and runs
`python3 <copy>/scripts/check-messages.py --changelog <copy>`.
- `**Your digest is now checked against the pricing page of Claimwise.**`:
  exit 1 and a FAIL line naming CHANGELOG.md, the planted line and U1.
- `**The run compares your digest with the page Example Pay shows.**`: same.
- `**Your digest now opens with the change Claimwise made this week.**`:
  exit 0, no FAIL line.
Also: the never-uses line in <pr_root>'s guidelines lists at least
"check", "checks", "checked", "compares", "parity" and "script".
Exit 0 pass, 1 fail.
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def test(root):
    errors = []
    h.require_words(errors, root, h.NEVER_LINE, ["check", "checks", "checked", "compares", "parity", "script"])
    work = h.workdir()
    copies = h.Copies(root, work)
    try:
        for headline in ("Your digest is now checked against the pricing page of Claimwise.",
                         "The run compares your digest with the page Example Pay shows."):
            code, out, n = h.check_entry(copies, "99.0.0", headline)
            h.expect_rule(errors, f"99.0.0 headline {headline!r}", code, out, "U1", n)
        headline = "Your digest now opens with the change Claimwise made this week."
        code, out, _ = h.check_entry(copies, "99.0.0", headline)
        h.expect_pass(errors, f"99.0.0 headline {headline!r}", code, out)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return errors


if __name__ == "__main__":
    h.main(test)
