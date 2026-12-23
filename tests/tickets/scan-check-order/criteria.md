# scan-check-order: The scan check runs before scoring

Written by the test writer from the ticket's brief and criteria only, before
the build. The weekly digest tells the run, at Step 5.1, to run
`digest_check.py record <record> --list competitor-list.md --scans-only`
before scoring (Step 6), so a competitor not looked at is scanned before the
pick list is built. On live runs one run never ran it and another ran it only
after the sheet was written, and the Step 10 sheet check still passed: nothing
enforced the order.

Run a test as `python3 -I -B tests/tickets/scan-check-order/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). Standard library only, no network. Every
sheet, competitor list and run record the tests use is invented in a temp
folder, with invented company names.

Reading chosen (the interface contract the tests are written against):
- **Scan check line.** `- Scan check: PASS, [n] of [n] listed competitors.`,
  exactly, where n is the number of listed competitors (read as the
  every-competitor-scanned ticket reads the list). `--scans-only` prints it
  on its own output line when it passes, and prints no line starting
  `- Scan check: PASS` when it fails. The run copies it into the record's
  Progress.
- **Order check.** With `--list` and without `--scans-only`, both
  `sheet <sheet> --record <rec> --list <list>` and `record <rec> --list
  <list>` fail when the record has no Scan check line, when its n is not the
  number of listed competitors (or the line is not n of n), or when it comes
  after the first `- Write plan line:` line. The error line starts "- " and
  holds "scan check", "5.1" and "rebuil" (case aside): run the Step 5.1
  check, then rebuild. A record whose Scan check line comes before the first
  write plan line passes, in Progress or in the Log.
- Unchanged: without `--list`, both modes behave as on main;
  `record --list --scans-only` never asks for the Scan check line.
- Not asserted: where the line sits besides its order against the write
  plan, the rest of the error wording, or what happens with two Scan check
  lines.

- C1: A passing `--scans-only` check prints the line the run copies into its record's Progress: `- Scan check: PASS, [n] of [n] listed competitors.`
- C2: The sheet check and the record check with `--list` fail, saying to run the Step 5.1 check and then rebuild, when the record has no Scan check line for the listed competitors, or it comes after the first write plan line.
- C3: SKILL.md Step 6 opens by saying scoring starts only after the Step 5.1 Scan check has passed and its line is in the run record, and the embedded check script still equals digest_check.py.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | `record --list --scans-only` on a record scanning all six listed competitors (Brindlecove, "Quillmarsh: ...", "Sorrelgate Analytics, ...", "Wexhallow - ...", Ylverstone, "Zandrio (...)" under To sort; Corvellin under AI-native flag and Plinkara under Not competitors not listed) exits 0 and prints `- Scan check: PASS, 6 of 6 listed competitors.`; on a three-name list it prints `- Scan check: PASS, 3 of 3 listed competitors.`; with Ylverstone unscanned it fails and prints no `- Scan check: PASS` line. |
| C2 | test_C2.py | On the six-name list, records with every Scan line and a valid write plan (two `Result: written` lines, `Write plan ran: 2 written, 0 failed.`): the 6 of 6 line in Progress, or in the Log before the first write plan line, passes `sheet --record --list` and `record --list`. Both modes fail with a "- " line holding "scan check", "5.1" and "rebuil" on: no line; 5 of 5; 8 of 8; 5 of 6; the line between the two write plan lines; the line after `Write plan ran`. Without `--list`, and with `--scans-only`, the record with no line still passes. |
| C3 | test_C3.py | The first sentence of `### Step 6, score` (bold and code marks ignored) holds "only after", "5.1", "scan check", "pass" and "run record", before "Score every surviving finding"; the ```python block under "## Check script" equals digest_check.py. |

## Known conflict for the builder

`tests/tickets/every-competitor-scanned/test_C1.py` runs `sheet --record
--list` and `record --list` (without `--scans-only`) on its FULL record and
expects a pass. That record has no Scan check line, so on a correct build of
this ticket those two cases fail (checked on a trial build: every other test
in every-competitor-scanned and write-plan-before-sheet still passes). The
builder cannot change that test (tests-untouched). It needs a test-writer
correction in its own pull request that adds `- Scan check: PASS, 7 of 7
listed competitors.` to that FULL record's Progress, opened with the build so
the ticket goes green.

Resolved in its own pull request: the fixture fix (the FULL record in that
test carrying `- Scan check: PASS, 7 of 7 listed competitors.` in its
Progress, before the Log's write plan line) lives on branch
tests/every-competitor-scanned-scan-check, a test-writer pull request for the
every-competitor-scanned ticket, since this one may change only its own folder.
