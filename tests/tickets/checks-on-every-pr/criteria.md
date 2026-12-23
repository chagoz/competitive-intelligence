# checks-on-every-pr: Every pull request is checked automatically, and the merge step refuses a failed check

Written by the test writer from the acceptance criteria and the interface
(ticket1-interface.md) only, before the build. One line per criterion. No
criterion is left to the kit: each is decided by reading files or running
local scripts on planted inputs. Run a test as
`python3 tests/tickets/checks-on-every-pr/test_Cn.py <pr_root>` (exit 0 pass,
1 fail). harness.py is shared code, not a test. Temp copies skip .git and
media (docs/media, *.gif, *.png ...), which no check reads; one runner call
may take up to 600 s before it counts as red.

Known and accepted: ticket tests may run Python scripts from the PR tree on
fake inputs (these tests do: they run scripts/run-checks.py and
scripts/merge-gate.py from <pr_root>). So on a build PR, PR code does run
inside the checks job. That is the reason for the C3 workflow rules
(persist-credentials: false on every checkout, read-only permissions, no
`secrets.`, no caches, PR text never pasted into a shell): they are the
mitigation that keeps it safe, and test_C3.py enforces each of them.

- C1: On every PR to main, check-refs, check-templates and check-words run on the PR's files, and check-data runs on a committed, invented sample data folder that passes on main.
- C2: check-messages runs on every changed capture file, and the job states the reason when none changed.
- C3: The checks and the workflow come from main (pull_request_target, base checkout): a test PR that weakens check-words and adds a violation stays red.
- C4: Every check rule has a committed fault sample that must fail, and each script has a clean sample that must pass; the job fails if either behaves otherwise.
- C5: A script's "cannot check" exit (2) counts as red.
- C6: Every push to main runs the same checks, so a merge that went around them shows red on main.
- C7: The merge step refuses a PR unless the latest commit has a green check run (no run, red run, green run cases). A commit pushed after a green run makes it refuse again. The handoff links the green run.
- C8: The checks doc lists each job, its script, its input, and what each exit code means.
- C9: Before the build, a non-builder agent writes one test per criterion in tests/tickets/<ticket>/, merged alone; on that PR each must fail.
- C10: A build PR names its ticket; its check runs main's copy of that ticket's tests on the PR's files, red if a criterion has no test or a test fails.
- C11: A build PR that changes anything under tests/tickets/ goes red.
- C12: A kit-only criterion is marked in the ticket's test folder and listed as left to the kit, never passed silently.
- C13: Shown on this ticket itself (process criterion).

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | Workflow: pull_request_target on main with no filter that skips PRs, runs base/scripts/run-checks.py --base base --pr pr. Runner: unchanged copy green with PASS for the four checks; a fault planted in pr/ for check-words, check-refs, check-templates turns it red naming that check; the same fault only in base/ stays green; the check-data sample passes main's check-data, has profiles, and breaking it turns the runner red. |
| C2 | test_C2.py | Workflow passes --changed and reads the list from pulls/<n>/files, not git diff. Runner (given a list): no capture changed prints "check-messages: no capture changed" and stays green; a clean changed capture is green; a bad one, a clean plus a bad one, and a bad one in a subfolder are red naming check-messages. |
| C3 | test_C3.py | Workflow: pull_request_target and no plain pull_request; base/ checkout not at the PR head; pr/ checkout at the head SHA; persist-credentials: false on every checkout; permissions at top level (or on every job) with read scopes only; no `secrets.`; no actions/cache and no cache: on setup-python; no run step executes anything in pr/; PR body, title or branch never pasted into a shell. Runner: pr/ with an always-pass check-words.py and run-checks.py plus a violation stays red; pr/scripts copies are never executed, base's five scripts all are. |
| C4 | test_C4.py | Each of the five scripts has fail cases with expect.txt and pass cases; every count-check rule has a fail case that, run through main's script, exits 1 with its expect.txt text in a problem line naming the rule (FAIL line for check-messages; check-messages' judgment checklist, printed on every run, never counts). Runner red when: a fail case is made clean, a pass case is given a fault, expect.txt names text never printed, all fail cases are removed, the fail cases of one rule are removed, all pass cases are removed. |
| C5 | test_C5.py | With base scripts wrapped: pass-through control is green; each script exiting 2 on its main input is red naming it; each script exiting 2 instead of 1 on its fail cases is red naming it. |
| C6 | test_C6.py | Workflow: push trigger on main without paths filter; no job-level if: limits to PRs; at least one run-checks step runs on push; pr/ checkout does not fall back to a branch name. Runner, run as on a push (both trees the same commit) with a violation: red. |
| C7 | test_C7_a.py | merge-gate --decide on crafted check-runs JSON: MERGE only for a completed "checks" run with success on --head; REFUSE: reason and exit 1 for no run, red, queued, in progress, cancelled, skipped, neutral, timed out, action required, stale, a run on an older SHA, a green run with another name; --decide calls no gh. The workflow has a job whose check run is named "checks" (name: checks, or id checks with no name), at any indentation. |
| C7 | test_C7_b.py | merge-gate <pr> with a fake gh that answers only `gh api <path>` (GET, JSON, no --jq) and `gh api -X PUT .../pulls/<n>/merge -f sha=<head>`: refuses with no merge call on no run, red, in progress, green on an older commit; on green at the head makes exactly one merge call, a PUT with sha=<head>. |
| C8 | test_C8.py | docs/checks.md names the workflow, every script, every input folder, what exit 0, 1 and 2 mean (2 = cannot check, red); every check name the runner prints appears in the doc. |
| C9 | test_C9.py | This folder lists C1 to C13 with a test for each non-kit criterion; workflow passes --tests-pr only behind a condition that never reads the PR body, title, branch name or labels; runner with --tests-pr runs the PR's copies: all failing is green without tests-untouched, one passing is red (also when main's copy fails), a missing test is red, a changed path outside tests/tickets/ is red, changes under two slugs are red. |
| C10 | test_C10.py | Workflow reads the PR body's Ticket: line through env and passes --ticket. Runner with --ticket: main's copy runs (base fails while pr's passes is red; pr copy deleted is green), on the pr root, red on a failing test, a test exiting 2, a missing test, a failing test_Cn_b, an unknown ticket. |
| C11 | test_C11.py | Runner with --changed: any path under tests/tickets/ is red with FAIL tests-untouched, even when the ticket's tests pass; other paths are not flagged; with --tests-pr, a build change outside tests/tickets/ or a second slug is still red. Workflow passes --changed, never passes --tests-pr on every PR, and decides --tests-pr from the changed-file list only (no PR body, title, head.ref, head_ref or labels in the deciding steps). |
| C12 | test_C12.py | Runner with --ticket: [kit] criteria are printed as KIT Cn and never as PASS; an unmarked criterion with no test is red; a kit-only ticket prints KIT C1. In this folder no [kit] criterion has a test. |
| C13 | test_C13.py | Runner with --ticket checks-on-every-pr on a copy whose tests are stubbed: green when all pass, red when C5's test is removed or C7's fails. |

## Left to a live check (not decidable offline)

These parts need GitHub itself. The tests above cover everything about them
that files and local runs can show.

| Criterion | Live part |
|---|---|
| C2 | How the changed list is built: the real run reads pulls/<n>/files from the API (pr/ is a shallow checkout) and writes the paths, one per line, to the file given to --changed. Offline: the workflow names pulls/<n>/files and no git diff; the runner is tested on given lists. |
| C3 | A real test PR that weakens check-words and adds a violation shows a red run. Offline: workflow shape plus the planted pr/ run. |
| C6 | A real push to main that went around the checks shows red on main. Offline: push trigger plus the runner on the pushed tree. |
| C7 | The handoff message links the green run. Offline: merge-gate decisions and its gh calls. |
| C9 | The test PR was merged alone, before the build, by an agent that is not the builder, and its run was green with every ticket test failing. |
| C13 | The build PR for this ticket says "Ticket: checks-on-every-pr", its green run ran these tests from main, and it was merged through merge-gate. |
