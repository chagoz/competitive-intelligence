"""C4: replay of the real case of 15 December, the cutoff, a missing rule
line, and the repo's own CHANGELOG.md.

Every planted case adds one entry as the newest line of a fresh copy's
CHANGELOG.md and runs `python3 <copy>/scripts/check-messages.py --changelog
<copy>`.
- The first draft, planted as 99.0.1 (DRAFT below, text after the headline
  included): exit 1, a FAIL line naming CHANGELOG.md, the planted line and
  U1, and one naming the planted line and U3.
- The rewrites, planted as 99.0.1 with nothing after the headline:
  `**The run now catches and fixes more mistakes on a page before it hands
  you the link.**` and `**A page that differs from what the run wrote is now
  caught in more places.**`: exit 0, no FAIL line.
- Below the cutoff: the copy's cutoff line set to 99.0.0, the DRAFT planted
  as 98.0.1 and, in another case, `**Your digest is not checked twice. It
  shows nothing new.** Nothing to do.` as 98.0.1: exit 0, no FAIL line.
  Emoji are still judged below the cutoff: `**🦄 Your digest now opens with
  the change Claimwise made this week.**` as 98.0.1 exits 1 with a FAIL line
  naming CHANGELOG.md, the planted line and "emoji".
- The copy's guidelines without the cutoff line, without the never-uses
  line, or without the denial line (one each, on an unmodified
  CHANGELOG.md): exit 2 and "cannot check" in the output.
- The repo's own unmodified CHANGELOG.md (`--changelog <pr_root>`, run from
  a temp folder): exit 0, no FAIL line.
Exit 0 pass, 1 fail.
"""
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

HEAD = "More of the page your team reads is now checked against your digest."
AFTER = ("Besides the text, the run now checks the title, the dates, the notes that show on hover and the "
         "list of sections at the side. If any of them says something your digest does not, the run corrects "
         "the page before it gives you the link. This update does not change how your pages look, and you "
         "have nothing to do.")
REWRITES = ("The run now catches and fixes more mistakes on a page before it hands you the link.",
            "A page that differs from what the run wrote is now caught in more places.")


def test(root):
    errors = []
    work = h.workdir()
    copies = h.Copies(root, work)
    try:
        c = copies.fresh()
        n = h.plant(c, h.entry("99.0.1", HEAD, AFTER))
        code, out = h.changelog_mode(c)
        for rule in ("U1", "U3"):
            h.expect_rule(errors, f"first draft of 15 December as 99.0.1 ({rule})", code, out, rule, n)

        for headline in REWRITES:
            code, out, _ = h.check_entry(copies, "99.0.1", headline)
            h.expect_pass(errors, f"rewrite {headline!r} as 99.0.1", code, out)

        below = [(HEAD, AFTER), ("Your digest is not checked twice. It shows nothing new.", "Nothing to do.")]
        for headline, after in below:
            c = copies.fresh()
            h.set_cutoff(c, "99.0.0")
            h.plant(c, h.entry("98.0.1", headline, after))
            code, out = h.changelog_mode(c)
            h.expect_pass(errors, f"cutoff 99.0.0, 98.0.1 entry {headline!r} with {after[:40]!r}... after it",
                          code, out)
        c = copies.fresh()
        h.set_cutoff(c, "99.0.0")
        n = h.plant(c, h.entry("98.0.1", "\U0001f984 Your digest now opens with the change Claimwise made this week."))
        code, out = h.changelog_mode(c)
        if code != 1 or not [l for l in h.fail_lines(out) if h.CHANGELOG in l and h.has_num(l, n)
                             and re.search(r"emoji", l, re.I)]:
            errors.append(f"cutoff 99.0.0, 98.0.1 headline opening with an emoji not on the list: expected exit 1 "
                          f"and a FAIL line naming {h.CHANGELOG}, line {n} and 'emoji'; got exit {code}:\n"
                          + h.tail(out))

        for marker in (h.CUTOFF_LINE, h.NEVER_LINE, h.DENIAL_LINE):
            c = copies.fresh()
            h.drop_line(c, marker)
            code, out = h.changelog_mode(c)
            if code != 2 or "cannot check" not in (out or "").lower():
                errors.append(f"guidelines without the line '{marker}': expected exit 2 and 'cannot check'; "
                              f"got exit {code}:\n" + h.tail(out))

        code, out = h.run_py(os.path.join(root, h.CHECK), ["--changelog", root], work)
        h.expect_pass(errors, "changelog mode on the repo's own CHANGELOG.md", code, out)
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return errors


if __name__ == "__main__":
    h.main(test)
