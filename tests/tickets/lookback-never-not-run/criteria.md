# lookback-never-not-run: A due identity look-back is never shown as not run

Written by the test writer from the ticket's brief and criteria only, before
the build. A due identity look-back is part of a complete search
(skills/weekly-digest/SKILL.md Step 5.1), and an incomplete search shows no
pick list, so the health line on a shown sheet never names a look-back that
did not run. A look-back that ran but could not read the company's pages is
named as "the identity look-back could not read [company]". Run a test as
`python3 -I -B tests/tickets/lookback-never-not-run/test_Cn.py <pr_root>`
(exit 0 pass, 1 fail). Every sheet the tests use is invented in a temp
folder, with invented company names.

- C1: The health line never names an identity look-back that did not run; a look-back that ran but could not read is named as such.
- C2: The sheet check fails a health line that says the look-back did not run.
- C3: A kit run after the change passes and keeps the same top three as the reference run. [kit]

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | In skills/weekly-digest/SKILL.md, the bullet starting "- **The health line**" contains none of (case-insensitive) "look-back not run", "look-back that did not run", "look-back did not run", "look-back was not run", "no identity look-back"; it names a look-back that could not read (a sentence with both "look-back" and "could not read"), and still names setup inputs missing, groups not read and sources not read. The paragraph starting "**The pick list is shown only after a complete search.**" still names the identity look-back and "due". The test does not depend on whether the stopped-search reason is still in the bullet. |
| C2 | test_C2.py | skills/weekly-digest/digest_check.py sheet mode on invented sheets: a well-formed sheet whose health line reads "Thin run: 2 groups not read, the identity look-back could not read Example Co." passes (exit 0); the same sheet with "Thin run: the identity look-back did not run.", "Thin run: 2 groups not read, no identity look-back." or "Thin run: identity look-back not run." fails (non-zero exit) with an error line ("- " prefix) that mentions "look-back". |
