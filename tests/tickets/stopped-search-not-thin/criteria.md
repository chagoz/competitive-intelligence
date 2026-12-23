# stopped-search-not-thin: A stopped search is never shown as a Thin reason

Written by the test writer from the ticket's brief and criteria only, before
the build. A search that stops shows no pick list until it resumes
(skills/weekly-digest/SKILL.md Step 5.1, rules/operating-rules.md), so the
health line on a shown sheet never names a stopped research pass. Run a test
as `python3 -I -B tests/tickets/stopped-search-not-thin/test_Cn.py <pr_root>`
(exit 0 pass, 1 fail). Every sheet the tests use is invented in a temp
folder, with invented company names.

- C1: The weekly digest's health line no longer names a stopped research pass as a reason.
- C2: The sheet check fails a sheet that names one.
- C3: A kit run after the change passes and keeps the same top three as the reference run. [kit]

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | In skills/weekly-digest/SKILL.md, the bullet starting "- **The health line**" names no stopped search or research pass (case-insensitive: "stopped early", "stopped before", "pass that stopped", "search that stopped", "incomplete search", "stopped search"), and still names setup inputs missing, groups not read, sources not read and the identity look-back. Step 5.1's resume rule ("When the search stops before it is complete" ... "the run shows no pick list") is still there. |
| C2 | test_C2.py | skills/weekly-digest/digest_check.py sheet mode on invented sheets: a well-formed sheet whose health line reads "Thin run: 2 groups not read." passes (exit 0); the same sheet with "Thin run: a research pass that stopped early.", "Thin run: the search stopped early." or "Thin run: search stopped before the end." fails (non-zero exit) with an error line that mentions the stop. |
