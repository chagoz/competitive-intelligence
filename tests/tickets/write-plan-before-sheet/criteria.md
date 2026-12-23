# write-plan-before-sheet: A run saves its profile updates before showing the pick list

Written by the test writer from the ticket's brief and criteria only, before
the build. The write plan runs at the end of the research pass, before the
gate (skills/weekly-digest/SKILL.md Step 7, rules/operating-rules.md §9).
Each plan line is logged in the run record's Log as one bullet starting
"- Write plan line: " and ending "Result: written" or
"Result: failed, [reason]", then one bullet
"- Write plan ran: [n] written, [m] failed." (docs/data-contract.md, Run
memory). The sheet check, run with `--record` on the run record of this run, fails
while a line has no result, so no pick list is shown before the plan has run;
the write pass runs `digest_check.py record` before the result message, so an
unsaved line never becomes an improvement row. Run a test as
`python3 -I -B tests/tickets/write-plan-before-sheet/test_Cn.py <pr_root>`
(exit 0 pass, 1 fail). Every sheet and run record the tests use is invented
in a temp folder, with invented company names.

- C1: A run whose updates were not saved does not show the pick list. It saves them first, or names the update that failed.
- C2: If an update is still unsaved when the digest is written, the write pass saves it before the result message. It never becomes an improvement row.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | skills/weekly-digest/digest_check.py sheet mode on an invented well-formed sheet: without `--record` it still passes, and a sheet with no Details line still fails. With `--record`, a record whose plan lines all end "Result: written" or "Result: failed, [reason]" with a matching "- Write plan ran: 2 written, 1 failed." passes, and a record with "- Write plan ran: 0 written, 0 failed." and no line passes. It fails (non-zero exit, an error line "- " that mentions "write plan") on a record with no "Write plan ran:" bullet, "Result: deferred to the write pass", "Result: pending", a line with no Result, "Result: failed" with no or an empty reason, counts that do not match, or the 15 December case (plan deferred, never run). The ```python block under SKILL.md's "## Check script" equals digest_check.py (trailing whitespace and trailing blank lines ignored). |
| C1 | test_C1_skill.py | In SKILL.md, Step 9 to Step 10 names `--record`, and says a FAIL means the run writes the lines first and shows no pick list (a sentence, with the next one, holding "fail", "pick list", "write" and "record" or "plan"). The "Command, sheet:" line mentions `--record`; a "Command, record:" line runs `digest_check.py record`. docs/data-contract.md Run memory names "Write plan line:", "Result: written", "Result: failed" and "Write plan ran:". |
| C2 | test_C2.py | digest_check.py record mode on the same invented records as test_C1.py: the two good records pass (exit 0, PASS); each bad record fails with exit 1 and an error line "- " that mentions "write plan". |
| C2 | test_C2_skill.py | In SKILL.md, Phase 2 names `digest_check.py record` and says a plan line left without a result is written before the result message (a sentence, with the next one, holding "plan line" or "write plan", "without a result" or "no result", and "before the result"). Phase 3 has none of (case-insensitive) "record updates", "finish this run", "write them now", "plan line", "deferred", "unsaved", "unwritten". Every sentence of SKILL.md holding "defer" and "write pass" also holds "never", "not" or "no ". |
