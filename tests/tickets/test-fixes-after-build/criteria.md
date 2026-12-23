# test-fixes-after-build: A test can be corrected after its ticket is built

Written by the test writer from the owner's brief only, before the build.
Today a pull request that changes only one ticket's test folder runs in
test-writer mode (`run-checks.py --tests-pr`), and every test in the folder
must fail. That is right before the build, but a corrected test for a built
ticket can then never go green. The new rule, for a ticket folder already on
main:

- a test file the pull request adds must still fail;
- a test file on main that the pull request leaves unchanged is not judged on
  fail-first; it is run, and the ticket counts as built when at least one
  test file is unchanged and every unchanged, non-kit test passes;
- a test file on main that the pull request changes (a correction) must pass
  if the ticket is built, and must fail if it is not.

Everything else stays: only the ticket's own folder may change, a criterion
with no test and no [kit] is red, the fingerprint guard stays, and a ticket
folder that is new on main needs every test to fail.

Run a test as
`python3 -I -B tests/tickets/test-fixes-after-build/test_Cn.py <pr_root>`
(exit 0 pass, 1 fail). harness.py is shared code, not a test. Each scenario
copies `<pr_root>` into a temp folder as base/ (main) and pr/ (the pull
request), plants an invented ticket whose tests only exit 0 or 1, and runs
`base/scripts/run-checks.py --base base --pr pr --changed <file> --tests-pr
--ticket <slug>` as the workflow does. The changed-file list holds exactly
the files that differ between the two copies. Verdicts are read from PASS and
FAIL lines that name the planted ticket and a test file (or criterion), not
from their wording.

- C1: A correction to a built ticket's test that passes is green.
- C2: A correction to a built ticket's test that fails is red, and the unchanged passing tests are not red.
- C3: A correction to an unbuilt ticket's test (some unchanged test fails, or no test is unchanged) must fail; a passing correction is red.
- C4: A test file added to a built ticket must still fail first; one that already passes is red.
- C5: In test-writer mode an unchanged test is never red for passing, nor for failing.
- C6: A ticket folder new on main still needs every test to fail.
- C7: docs/checks.md states the rule in plain words: a correction, when a ticket counts as built, unchanged tests, new tests still fail first.
- C8: For a built ticket the other test-writer rules still hold: a criterion with no test and no [kit] is red, a change outside the ticket folder is red, and a test that changes main's copy while it runs is red.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | Main: test_C1.py and test_C2.py pass. PR changes test_C2.py to another passing version: green with a PASS line naming test_C2.py. Same with C2 marked [kit] and test_C3.py corrected: green. |
| C2 | test_C2.py | Main: test_C1.py and test_C2.py pass. PR changes test_C2.py to fail: red, a FAIL line names test_C2.py, none names test_C1.py. |
| C3 | test_C3.py | Main: test_C1.py passes, test_C2.py fails, test_C3.py is corrected. Failing correction: green. Passing correction: red naming test_C3.py, no FAIL naming test_C1.py or test_C2.py. A ticket whose only test is corrected (nothing unchanged, so not built): passing correction red, failing correction green. |
| C4 | test_C4.py | Main: test_C1.py passes. PR adds test_C1_b.py: failing is green, passing is red naming it (test_C1.py not red). PR adds criterion C2 and test_C2.py: failing is green, passing is red naming it. |
| C5 | test_C5.py | PR changes only criteria.md: green when the unchanged tests all pass, and green when one passes and one fails. With two unchanged passing tests and a passing correction, no FAIL line names an unchanged test. |
| C6 | test_C6.py | Precondition: the C1 case is green (so this test fails until the rule exists). Folder absent on main: all new tests failing is green; one passing is red naming it; all passing is red naming each. |
| C7 | test_C7.py | One '## ' section of docs/checks.md that names the test-writer pull request (or --tests-pr) also contains 'correct...', 'built', 'unchanged', and a paragraph with 'new' and 'fail'. |
| C8 | test_C8.py | Main: test_C1.py passes. A criterion C2 added with no test: red, a FAIL line names C2, test_C1.py not red. A passing correction plus a change to docs/checks.md: red with a FAIL tests-pr line, test_C1.py not red. A passing correction that writes into main's ticket folder while it runs: red naming that test, test_C1.py not red. |

C6 alone would pass on main as it is today, since a new folder already needs
every test to fail; its precondition makes it fail until the rule is built,
so every test here fails first.
