"""C7: from the cutoff version on, `--changelog` fails U3 when a fix entry
(patch number above 0) has any non-blank line below its headline before the
next entry, a `#` heading or `---`, and when a version line has no bold
headline at all.

Every case plants one entry, right under the first `## ` heading of a fresh
copy's CHANGELOG.md (blank line before; after the entry's last line a blank
line, then the copy's next entry), and runs `--changelog <copy>`.
- 99.0.1 `**Your digest now opens with the change Claimwise made this
  week.**` with the line `> **What it gives you:** the change Example Pay
  made comes first.` right below it: exit 1, a FAIL line naming CHANGELOG.md
  and U3.
- The same 99.0.1 headline with the plain line `It also names who made it.`
  right below it: same.
- The same 99.0.1 headline followed only by a blank line and the next entry:
  exit 0, no FAIL line.
- 99.0.0 with the same `>` note line below the headline: exit 0, no FAIL
  line.
- 99.0.1 with no bold headline, `` `99.0.1` · 15 December. Pages load
  faster. ``: exit 1, a FAIL line naming CHANGELOG.md and U3.
- Below the cutoff (the copy's cutoff set to 99.0.0, the entry as 98.0.1):
  the `>` note case and the no-bold case each exit 0, no FAIL line.
Not asserted: which line number the FAIL line names for a line below the
headline.
Exit 0 pass, 1 fail.
"""
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

ONE = "Your digest now opens with the change Claimwise made this week."
NOTE = "> **What it gives you:** the change Example Pay made comes first."
PLAIN = "It also names who made it."
NO_BOLD = "Pages load faster."


def bare(version):
    """A version line with no bold headline."""
    return f"`{version}` · 15 December. {NO_BOLD}"


def run(copies, text, cutoff=None):
    c = copies.fresh()
    if cutoff:
        h.set_cutoff(c, cutoff)
    h.plant(c, text)
    return h.changelog_mode(c)


def expect_u3(errors, what, code, out):
    named = [l for l in h.fail_lines(out) if h.CHANGELOG in l and re.search(r"\bU3\b", l)]
    if code != 1 or not named:
        errors.append(f"{what}: expected exit 1 and a FAIL line naming {h.CHANGELOG} and U3; "
                      f"got exit {code}:\n" + h.tail(out))


def test(root):
    errors = []
    work = h.workdir()
    copies = h.Copies(root, work)
    try:
        fix = h.entry("99.0.1", ONE)
        code, out = run(copies, f"{fix}\n{NOTE}")
        expect_u3(errors, f"99.0.1 headline with the note line {NOTE!r} below it", code, out)
        code, out = run(copies, f"{fix}\n{PLAIN}")
        expect_u3(errors, f"99.0.1 headline with the line {PLAIN!r} below it", code, out)
        code, out = run(copies, fix)
        h.expect_pass(errors, "99.0.1 headline followed only by a blank line and the next entry", code, out)
        code, out = run(copies, f"{h.entry('99.0.0', ONE)}\n{NOTE}")
        h.expect_pass(errors, f"99.0.0 headline with the note line {NOTE!r} below it", code, out)
        code, out = run(copies, bare("99.0.1"))
        expect_u3(errors, f"version line with no bold headline {bare('99.0.1')!r}", code, out)

        try:
            code, out = run(copies, f"{h.entry('98.0.1', ONE)}\n{NOTE}", cutoff="99.0.0")
            h.expect_pass(errors, "below the cutoff (99.0.0): 98.0.1 headline with a note line below it", code, out)
            code, out = run(copies, bare("98.0.1"), cutoff="99.0.0")
            h.expect_pass(errors, f"below the cutoff (99.0.0): {bare('98.0.1')!r}", code, out)
        except h.Fail as e:
            errors.append(str(e))
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return errors


if __name__ == "__main__":
    h.main(test)
