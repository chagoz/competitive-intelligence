# test-kit: A fixed test kit says whether the AI output still holds, and records today's state before the refactor

Written by the test writer from the acceptance criteria and the interface
(ticket2-interface.md) only, before the build. One line per criterion. C4
and C8 are decided in the repo, by reading the pass bar and by running
scripts/kit-check.py on invented run sets. The other criteria live outside
the repo, in the project files' test-kit folder, so only the test kit can
decide them: they end with [kit] and have no test. Run a test as
`python3 tests/tickets/test-kit/test_Cn_x.py <pr_root>` (exit 0 pass, 1
fail). harness.py is shared code, not a test; it also judges every invented
set and committed fixture by the tests' own reading of the stricter pass
bar contract, so a clean set is truly clean and a planted fault truly breaks
its rule. Every run set the tests use
is invented in a temp folder, with invented company names; no real input
or result is read.

- C1: Frozen inputs and results from the real workspace live in a named folder outside the repo; a scan proves no real-workspace file is tracked in the repo. [kit]
- C2: A kit run makes zero writes, shown in its run log. [kit]
- C3: The run log names the session that ran it, and it differs from the session that built the change. [kit]
- C4: Before the first run, a pass bar file is committed: each required section and field by name, each score's allowed range from the data contract, and a number for how far top picks may differ across 3 runs.
- C5: Each run saves its results under a dated name in that folder, with the commit it tested. [kit]
- C6: If a script renders pages, its output on fixed invented inputs matches a committed reference copy exactly, checked on every PR (today no script renders pages; the kit run confirms). [kit]
- C7: A reference run of today's main, with its commit, is stored before the refactor's first PR opens. [kit]
- C8: Each kind of pass bar rule (missing section, missing field, score out of range, picks too different) has a planted fault that makes the kit fail, and an unaltered reference run passes.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C4 | test_C4_a.py | tests/kit/pass-bar.md has each of the four headings once; Sheet sections names `<!-- sheet -->` and `<!-- end sheet -->` and marks literals on the first line, on the last line and on every candidate; Result fields lists every top-level and findings[] key of the interface's result.json shape; Score ranges has the lines status (with `scored`), score 1 to 5, threat High, Moderate, Low, threat by score (High 4 to 5, Moderate 3, Low 1 to 2), grade Talk, Implement, certainty Confirmed, Reported, Inferred, origin, citing docs/data-contract.md or rules/analysis-rules.md; Picks has `top: 3` and a whole number max_extra_picks. |
| C4 | test_C4_b.py | kit-check reads that file: a clean invented set passes with it; a copy missing any one heading gives exit 2; a copy with one more sheet section, or with the last-line literal marked for the first line, fails missing-section; copies dropping a used status or origin, or turning threat by score around, fail score-out-of-range; a set over max_extra_picks fails, and passes once a copy raises max_extra_picks by one. |
| C8 | test_C8_a.py | Clean invented sets pass (plain with titles as `**A. claim**` and a certainty on a finding that is not scored, titles as `**A.** claim`, a folded candidate line with `Folded:`, symbol spellings without and with U+FE0F, exactly max_extra_picks apart, 4 runs); missing-section faults in run-2 fail with that rule only: a literal removed, no sheet markers, a literal only after the end marker, first-line literals only before the start marker, the first-line literal on line two, a line after the last-line literal, an every-candidate literal missing from candidate B (also beside a folded candidate, and with `Folded:` below B's first line), no candidate block; 2 runs or a result.json that is not JSON gives exit 2; kit-check writes nothing. |
| C8 | test_C8_b.py | Committed fixtures: tests/checks/kit-check/pass/clean (3 runs or more) and fail/<rule> with an expect.txt naming the rule, for each of the four rules; by the tests' own reading of the contract, pass/clean breaks nothing and each fail case breaks its rule; kit-check passes pass/clean and fails each fail/<rule> with its rule. run-checks.py on a temp copy prints 'PASS self-test kit-check' and is green; removing a rule's fail case, or breaking the pass case, turns it red with 'FAIL self-test kit-check'. |
| C8 | test_C8_c.py | missing-field faults in run-2 fail: each listed key removed; findings empty, an object or text; each list field as text; in_window or on_sheet as text; event_date as a number; a repeated finding id; empty event_date or rule_used; low_quality_warning not true/false; format not non-empty text. |
| C8 | test_C8_d.py | score-out-of-range faults in run-2 fail: score out of range, null, 4.5 or text; threat, grade, certainty outside their sets; status "scord"; a finding that is not scored with a score, threat or grade, or a certainty outside its set (a certainty from the set or null passes there); a threat that does not match the score, also with U+FE0F; origin outside its set or null; fewer scored findings than top. |
| C8 | test_C8_e.py | picks-too-different: ids after the top picks do not count; top picks over max_extra_picks fail; run-2 fails when its first N ids are not N different ids of its own scored findings (shorter order, a repeat, an unknown id, a finding that is not scored, a scored id of run-1 only, a top pick with in_window false). |

## Left to the kit

| Criterion | Why not here |
|---|---|
| C1 | The frozen inputs and the scan live in the project files, never in the repo. |
| C2 | Zero writes is shown in the kit run's own log. test_C8_a.py checks that kit-check itself writes nothing. |
| C3 | Which session ran the kit is only in its run log. |
| C5 | Results are saved in the project files, outside the repo. |
| C6 | No script renders pages today; the kit run confirms none exists. |
| C7 | The reference run of main is stored in the project files before the refactor's first PR. |
