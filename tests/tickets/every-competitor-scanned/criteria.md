# every-competitor-scanned: Every run looks at every competitor before the pick list

Written by the test writer from the ticket's brief and criteria only, before
the build. The digest rests on the whole market every week, so a move by a
smaller competitor is never missed. A scheduled weekly run scanned 10 of its
21 listed competitors, wrote "other names covered by topic and company
searches" and called its search complete, because nothing checked Step 4 or
Step 5.1. It also dropped a news item that sat undated on a list page it had
opened.

Run a test as `python3 -I -B tests/tickets/every-competitor-scanned/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). Standard library only, no network. Every
sheet, competitor list and run record the tests use is invented in a temp
folder, with invented company names.

Reading chosen (the interface contract the tests are written against):
- **Scan line.** The run record's Progress holds one line per listed
  competitor: `- Scan: [name]. Looked at: [what]. Found: [what].` The name is
  the competitor list's name, case aside. A parenthetical, or a note after
  ":", "," or " - " on the list bullet, is not part of the name (as
  `listed_competitors` in scripts/check-data.py reads the list, with the
  comma cut too): "Haskelby Systems, haskelby.example" is Haskelby Systems.
- **Listed competitors** are the bullets under `### 1 · ...` to
  `### 5 · ...`, `### To sort`, or an older `## Tier N` heading; not those
  under AI-native flag, Not competitors, Corrections log or What to capture
  per company.
- **The check.** `digest_check.py sheet sheet.txt --record rec.md --list
  competitor-list.md` fails (non-zero exit) when a listed competitor has no
  Scan line, or its Scan line has an empty "Looked at:" or "Found:", with an
  error line starting "- " that holds "scan" (case aside) and the
  competitor's name, one per competitor. A line that sums up groups ("Groups 2
  to 4: other names covered by topic and company searches"), bare or written
  as a Scan line naming groups, scans no competitor. `record` mode with
  `--list` applies the same check (it runs before the empty-week message).
  Without `--list`, both modes behave as on main. The existing write plan
  check still applies.
- Not asserted: where in the record a Scan line outside Progress counts, the
  exact error wording, or what a live run looks at.

- C1: A run shows no pick list until every listed competitor has a Scan line saying what it looked at and what it found.
- C2: The weekly digest asks for one Scan line per listed competitor, counts the search complete only once each has one, and runs the sheet check against the competitor list.
- C3: An item a list or index page shows without a date is opened to read its own date before it is kept or dropped.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | On an invented list (Ferrowyn (AI-native), "Glimmerdane: ...", "Haskelby Systems, ...", "Jorvane - ...", Lumbrisk, Mottlebay Ledger, "Tarnwhistle (Looks close to you)" under To sort; Pellquist under AI-native flag, Ordenvale under Not competitors, Vexmoor in the Corrections log not listed) and a valid write plan: a record with every competitor scanned (one name in lower case) passes sheet --record --list and record --list; a record with no Scan line passes both modes without --list. Sheet --record --list fails with a "- " line holding "scan" and the name when Lumbrisk and Tarnwhistle have no Scan line (both named), when Jorvane's Found or Looked at is empty, and when groups 2 to 5 and To sort are summed up as "covered by topic and company searches", bare or as a Scan line naming groups (each unscanned name). Record --list fails the same way on the two-missing record. |
| C2 | test_C2.py | SKILL.md Step 4 mentions `Scan:` and has a sentence with "one", "line" and "listed competitor"; Step 5.1 has a sentence with "complete", "every listed competitor" and "Scan"; `--list` is in SKILL.md and in the "Command, sheet" line; the ```python block under "## Check script" equals digest_check.py. |
| C3 | test_C3.py | SKILL.md Step 5 (from `### Step 5,` to the next heading) has a sentence holding "without a date", "open" and "own date" (case aside). |

C1 fixture note: the full record that must pass carries `- Scan check: PASS, 7 of 7 listed competitors.` in Progress, before the write plan, since the scan-check-order ticket makes `--list` require that line.
