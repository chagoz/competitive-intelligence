"""C2: `--changelog` fails U2 when an update headline holds a word from the
"Denial words an update headline never uses:" line of
rules/language-guidelines.md. Words match whole words, any case, a curly
apostrophe read as straight. Only the bold headline counts.

Every case plants one entry as the newest line of a fresh copy's
CHANGELOG.md and runs `--changelog <copy>`.
- 99.0.0 `**Renamed plans of Claimwise are not shown twice in your digest.**`,
  `**Your digest no longer lists Example Pay twice.**`,
  `**The pick sheet doesn't repeat a company you already follow.**` and the
  same with doesn’t (U+2019): exit 1 and a FAIL line naming CHANGELOG.md,
  the planted line and U2.
- 99.0.0 `**Your digest now opens with the change Claimwise made this week.**`:
  exit 0, no FAIL line.
- 99.0.0 `**Your digest now opens with the change Claimwise made this week.**
  You have nothing to do, and it does not change your pages.` (denial words
  after the closing **, minor entry): exit 0, no FAIL line.
Also: the denial line in <pr_root>'s guidelines lists at least "not", "no",
"never", "nothing", "no longer", "does not", "doesn't" and "don't".
Exit 0 pass, 1 fail.
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

CLEAN = "Your digest now opens with the change Claimwise made this week."


def test(root):
    errors = []
    h.require_words(errors, root, h.DENIAL_LINE,
                    ["not", "no", "never", "nothing", "no longer", "does not", "doesn't", "don't"])
    work = h.workdir()
    copies = h.Copies(root, work)
    try:
        for headline in ("Renamed plans of Claimwise are not shown twice in your digest.",
                         "Your digest no longer lists Example Pay twice.",
                         "The pick sheet doesn't repeat a company you already follow.",
                         "The pick sheet doesn’t repeat a company you already follow."):
            code, out, n = h.check_entry(copies, "99.0.0", headline)
            h.expect_rule(errors, f"99.0.0 headline {headline!r}", code, out, "U2", n)
        code, out, _ = h.check_entry(copies, "99.0.0", CLEAN)
        h.expect_pass(errors, f"99.0.0 headline {CLEAN!r}", code, out)
        after = "You have nothing to do, and it does not change your pages."
        code, out, _ = h.check_entry(copies, "99.0.0", CLEAN, after)
        h.expect_pass(errors, f"99.0.0 headline {CLEAN!r} with {after!r} after it", code, out)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return errors


if __name__ == "__main__":
    h.main(test)
