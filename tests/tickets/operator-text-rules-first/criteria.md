# operator-text-rules-first: an update headline that breaks the writing rules blocks the merge

Written by the test writer from the ticket's brief and criteria only, before
the build. Operators see each CHANGELOG.md update headline (the bold
sentence in a line like `` `2.24.0` · 15 December. **The notes at the end of
your monthly review are now easier to scan.** ``) in the app's "Update
available" line. Today `scripts/check-messages.py --changelog` checks only
emoji. The ticket makes it also fail headlines that describe how the system
works, deny something, or say more than one thing.

Run a test as `python3 -I -B tests/tickets/operator-text-rules-first/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network. Every test works on copies of <pr_root>
in a temp folder outside <pr_root>, removed at the end; C1, C2 and C5 also
read <pr_root>'s files, and C4 runs the check on <pr_root> itself, read only.
Every name used is invented (Groundline world: Claimwise, Example Pay).

Reading chosen (the interface contract the tests are written against, from
the brief):
- **Changelog mode** is `python3 <copy>/scripts/check-messages.py
  --changelog <copy>`, reading `<copy>/CHANGELOG.md` and
  `<copy>/rules/language-guidelines.md`.
- **Three lines in rules/language-guidelines.md**, read by the script
  (found with bold marks `*` ignored):
  - `Update headline rules apply from version: X.Y.Z` (the cutoff). An entry
    whose version is lower than the cutoff is not judged by U1 to U3; emoji
    still are. To move it, the test replaces the first X.Y.Z after "from
    version:" on that line in the copy.
  - `Words an update headline never uses:` then a comma-separated list of
    quoted words, holding at least "check", "checks", "checked",
    "compares", "parity", "script".
  - `Denial words an update headline never uses:` in the same form, holding
    at least "not", "no", "never", "nothing", "no longer", "does not",
    "doesn't", "don't".
  Quotes may be straight, curly or backticks. Words match whole words, any
  case, a curly apostrophe read as straight. If any of the three lines is
  missing, `--changelog` prints "cannot check" and exits 2; the test removes
  the whole line from the copy.
- **Rules**, each on a FAIL line (an output line holding `FAIL`) naming
  CHANGELOG.md, the entry's line number and the rule id:
  - U1: the headline (the bold text) holds a word from the never-uses list.
  - U2: the headline holds a denial word.
  - U3: the headline is more than one sentence (`.` `!` or `?` then a space
    and more text inside the bold), or the entry is a fix release (patch
    number above 0, such as 99.0.1) and any non-space text follows the
    headline's closing `**` on that line.
  Text after the closing `**` is never judged by U1 or U2.
- **Planted entries** are one line, `` `<version>` · 15 December.
  **<headline>** <text after, if any> ``, put in the copy's CHANGELOG.md
  right under its first `## ` heading, with a blank line before and after,
  so it is the newest entry. Versions are 99.0.0 (minor) and 99.0.1 (fix),
  above any cutoff. The below-cutoff case sets the copy's cutoff to 99.0.0
  and plants 98.0.1.
- **CONTRIBUTING.md** lists (C5): a `## ` section whose text holds
  "CHANGELOG" and "headline" holds a line starting `Headlines to copy:` and
  one starting `Headlines not to copy:`. Their items are the `- ` lines that
  follow (blank lines right after the label skipped, an indented line
  joined to the item above), ending at the first blank line. An item's
  headline is its text with surrounding quotes, backticks or `**` removed.
- **run-checks** is run as the workflow runs it: `python3
  <base>/scripts/run-checks.py --base <base> --pr <pr> --changed <list>`.
  Its line for this check starts `PASS check-messages changelog` or
  `FAIL check-messages changelog`, as on main today.
- Not asserted: the wording of a FAIL line beyond file, line and rule id;
  that only one rule is printed for a headline; where in the guidelines the
  three lines sit; the cutoff value in the repo (only that the repo's own
  CHANGELOG.md passes); how a headline with several faults is reported
  beyond the rules named.

- C1: `--changelog` fails with U1 (exit 1, FAIL line naming CHANGELOG.md, the planted line and U1) on a planted headline holding "checked" and on one holding "compares"; passes a clean planted headline.
- C2: `--changelog` fails with U2 on planted headlines holding "not", "no longer" and "doesn't" (curly apostrophe too); passes a clean one. A denial word after the closing ** of a minor (99.0.0) entry does not fail.
- C3: `--changelog` fails with U3 on a two-sentence headline; fails with U3 on a 99.0.1 entry with text after the headline; passes a 99.0.0 entry with text after a one-sentence headline; passes a 99.0.1 entry with nothing after the headline.
- C4: Replay of the real case: planted as 99.0.1, the first draft of 15 December ("More of the page your team reads is now checked against your digest." with its text after) fails with U1 and U3; the rewrites "The run now catches and fixes more mistakes on a page before it hands you the link." and "A page that differs from what the run wrote is now caught in more places." pass. Entries below the cutoff pass whatever they say (emoji still judged); a missing cutoff or list line gives exit 2 with "cannot check"; and `--changelog` on the repo's own unmodified CHANGELOG.md exits 0.
- C5: CONTRIBUTING.md, in the section about the CHANGELOG entry, has a line starting `Headlines to copy:` followed by at least three `- ` items and a line starting `Headlines not to copy:` followed by at least three `- ` items. Each "to copy" headline, planted as a 99.0.1 entry, passes; each "not to copy" headline, planted as 99.0.1, fails; the "not to copy" list includes "More of the page your team reads is now checked against your digest."
- C6: scripts/run-checks.py, run as the workflow runs it, exits 1 with a FAIL line for "check-messages changelog" on a pull request copy whose CHANGELOG.md gains a 99.0.1 entry holding "checked", and prints PASS for it on a clean copy.
- C7: From the cutoff version on, `--changelog` fails with U3 (FAIL line naming CHANGELOG.md and U3) when a fix release (99.0.1) has any non-blank line below its headline before the next entry, a `#` heading or `---`: a `> **What it gives you:** ...` note line, and a plain text line. It passes a 99.0.1 entry followed only by a blank line and the next entry, and a 99.0.0 (minor) entry with a `>` note below. A version line at or above the cutoff with no bold headline (for example "`99.0.1` · 15 December. Pages load faster.") fails with U3. Below the cutoff (cutoff set to 99.0.0, entry 98.0.1) neither case fails.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | The never-uses line in the repo's guidelines lists at least check, checks, checked, compares, parity, script. 99.0.0 headlines `Your digest is now checked against the pricing page of Claimwise.` and `The run compares your digest with the page Example Pay shows.` each give exit 1 and a FAIL line naming CHANGELOG.md, the planted line and U1; `Your digest now opens with the change Claimwise made this week.` gives exit 0 and no FAIL line. |
| C2 | test_C2.py | The denial line in the repo's guidelines lists at least not, no, never, nothing, no longer, does not, doesn't, don't. 99.0.0 headlines holding "not", "no longer", "doesn't" and "doesn’t" each give exit 1 and a FAIL line naming CHANGELOG.md, the planted line and U2; the clean headline passes, and so does the clean headline followed by `You have nothing to do, and it does not change your pages.` |
| C3 | test_C3.py | A 99.0.0 two-sentence headline and a 99.0.1 entry with `It also names who made it.` after its headline each give exit 1 and a FAIL line naming CHANGELOG.md, the planted line and U3; the same text after a 99.0.0 one-sentence headline passes; a 99.0.1 entry with nothing after passes. |
| C4 | test_C4.py | The first draft of 15 December as 99.0.1 gives exit 1 with FAIL lines naming the planted line with U1 and with U3; both rewrites as 99.0.1 pass. With the copy's cutoff at 99.0.0, the first draft and `Your digest is not checked twice. It shows nothing new.` (text after) as 98.0.1 pass, and a 🦄 headline as 98.0.1 still fails with "emoji". Removing the cutoff, never-uses or denial line gives exit 2 and "cannot check". `--changelog <pr_root>` exits 0 with no FAIL line. |
| C5 | test_C5.py | CONTRIBUTING.md's CHANGELOG section has both lists with at least three items each; "not to copy" includes the first draft headline; every "to copy" headline planted as 99.0.1 passes; every "not to copy" headline planted as 99.0.1 gives exit 1 and a FAIL line naming CHANGELOG.md and its line. |
| C6 | test_C6.py | run-checks on a clean copy prints a line starting `PASS check-messages changelog`; on a copy with the 99.0.1 entry `Your digest is now checked against the pricing page of Claimwise.` it exits 1 with a line starting `FAIL check-messages changelog`. |
| C7 | test_C7.py | A 99.0.1 headline with `> **What it gives you:** the change Example Pay made comes first.` on the line below, and one with `It also names who made it.` on the line below, each give exit 1 and a FAIL line naming CHANGELOG.md and U3; the 99.0.1 headline followed only by a blank line and the next entry passes, and so does a 99.0.0 headline with the `>` note below. `` `99.0.1` · 15 December. Pages load faster. `` (no bold) gives exit 1 and a FAIL line naming CHANGELOG.md and U3. With the copy's cutoff at 99.0.0, the note case and the no-bold line as 98.0.1 pass. |
