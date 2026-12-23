# operator-text-rule-lines: Operator text changes carry their rule lines

Written by the test writer from the ticket's value, acceptance criteria and
the behaviour contract only, before the build. A change to text an operator
reads cannot merge without a pass or fail line per writing rule, quoting the
words judged. The lines live in the pull request text, so the repo stays
free of working-setup rules.

Run a test as `python3 -I -B tests/tickets/operator-text-rule-lines/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network. Every script a test runs is <pr_root>'s
own copy, started as `python3 -I -B` with <pr_root> as the working folder and
no GITHUB_OUTPUT set. Event files and changed-file lists are written to a
temp folder outside <pr_root>, removed after. Every pull request text is
invented.

Reading chosen (the interface contract the tests are written against):
- **Mode.** `python3 scripts/pr-context.py rules <event file> <changed
  file>`. The event file is a GitHub pull_request event (body at
  pull_request.body, may be null); the changed file lists paths one per line,
  as the `files` mode writes it.
- **Operator text.** A changed path that is `CHANGELOG.md` or `README.md` at
  the repo root, or starts with `skills/`, `templates/` or `docs/`. A
  `README.md` in a subfolder (scripts/README.md) is not operator text.
- **Rule line.** One line: an optional list marker (`- ` or `* `), a rule id
  (1 to 40 characters starting with a letter, such as `M1`, `U2`, `Sentence
  shape`, `M8, U1`, possibly in backticks), a space, `pass` or `fail` (any
  case), a colon, then non-empty judged words in straight "..." or curly
  “...” quotes. `M1 pass` with no quoted words, unquoted words, empty quotes
  and a line with no id are not rule lines.
- **Results.** No operator text changed: a line starting `PASS`, exit 0,
  whatever the body (a fail line included). Operator text changed and no rule
  line (empty or null body included): a line starting `FAIL` that says no rule
  line was found (holds "no" and "rule line"), exit 1. Any rule line marked
  fail: a `FAIL` line naming that rule id, exit 1. At least one rule line and
  none marked fail: `PASS`, exit 0. A red result prints no PASS line; a green
  one no FAIL line.
- **Workflow.** `.github/workflows/checks.yml` has a step that runs
  `python3 base/scripts/pr-context.py rules` with `$GITHUB_EVENT_PATH` (or
  `${{ github.event_path }}`) and `changed.txt`, after the step that writes
  changed.txt (`pr-context.py files`). Its `if:` is not limited to pushes or
  to test-writer pull requests, reads no PR text, and the step carries no
  `continue-on-error: true` and does not swallow the exit code (`|| true`).
- **Operator text, added by C3.** A path under `rules/` and the root file
  `starter-prompt.md` are operator text too. A `starter-prompt.md` in a
  subfolder is not.
- **Fail line, added by C3.** A rule id joined to the fail word by a hyphen,
  an en dash or an em dash (`M8 - fail: x`, `M8 – fail: x`, `M8 — fail: …`),
  or followed by `fails` (`U1 fails: "x"`), is a fail line naming that id, quoted
  words or not. Prose ("Nothing fails here."), quoted words and code blocks
  still hold no fail line.
- **Doc.** `docs/checks.md` has a line holding "rule line".
- Not asserted: the exact wording of the PASS and FAIL lines beyond the
  above, where in the job the step sits beyond "after changed.txt", whether
  it is a step of its own or part of the build-PR step, and push runs.

- C1: A pull request that changes CHANGELOG.md, skills/, templates/, README.md or docs/ fails the automatic checks when its text holds no rule lines.
- C2: A rule line marked fail blocks the merge.
- C3: A fail line blocks the merge however its rule id and fail word are joined, and a change to rules/ or starter-prompt.md needs rule lines like any other operator text.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1_a.py | For each kind (CHANGELOG.md, README.md, skills/weekly-digest/SKILL.md, templates/digest-template.md, docs/checks.md): a body with no rule line, an empty body, a null body, and a body of near misses only (`M1 pass`, unquoted words, `""`, no id, "All rules pass.") are red with a FAIL line saying no rule line; three pass lines (plain, `- `, `* ` with an id holding a space) are green; the same with scripts/ files changed too, red and green the same way. A scripts/-only change is green with no lines and with a null body; scripts/README.md and tests/checks/README.md alone are green. Every kind changed is green for one rule line with curly quotes, a backticked id, a backticked id with a space in a list, the id `M8, U1`, upper-case PASS, and one rule line among near misses. |
| C1 | test_C1_b.py | checks.yml has a step that runs base/scripts/pr-context.py rules with the event path and changed.txt, after the `pr-context.py files` step that writes changed.txt; its if: does not limit it to pushes or to test-writer PRs (`tests_pr == 'true'`), does not exclude pull_request_target, and reads no PR body, title, branch or labels; the step pastes no PR text. docs/checks.md has a line holding "rule line". |
| C2 | test_C2.py | For each kind: one `Sentence shape` fail line among two pass lines is red with a FAIL line naming "Sentence shape"; a lone `U2` fail line is red naming U2. Every kind changed: a fail line with curly quotes (M7), a backticked id in a `* ` list (M9) and upper-case FAIL (U3) are red naming the id. A fail line on a scripts/-only change is green. The workflow's rules step has no continue-on-error (other than false) and the call is not followed by `|| true`, `|| :`, `|| exit 0` or `; true`. |
| C3 | test_C3_a.py | With one pass line in the body, for each kind and for every kind changed (fail line before and after the pass line): `M8 - fail: x`, `M8 – fail: x`, `M8 — fail: …`, `U1 fails: "x"`, `- M8 - fail: ...`, `* M8 – fail: ...` and `- U1 fails: "..."` are red with a FAIL line naming M8 or U1. Still green: "Nothing fails here.", a pass line whose quoted words hold `M8 - fail: x` or `U1 fails: x`, and those fail lines inside a code block. |
| C3 | test_C3_b.py | rules/operating-rules.md, rules/language-guidelines.md and starter-prompt.md, each alone and beside scripts/ files: no rule line, empty body and null body are red with a FAIL line saying no rule line; one pass line is green; a `U2` fail line is red naming U2. tests/checks/sample/starter-prompt.md alone is green with no rule line. |

## Result on main (ede2929)

| Test | Result | Why |
|---|---|---|
| test_C1_a.py | FAIL | pr-context.py has no `rules` mode: it prints its usage and exits 2 ("CHANGELOG.md changed, no rule line: expected exit 1, got 2"). |
| test_C1_b.py | FAIL | checks.yml has no step running `pr-context.py rules`; docs/checks.md has no rule-line line. |
| test_C2.py | FAIL | Same as C1 (a): no `rules` mode, exit 2 on the first fail-line case. |

Positive path checked once on a throwaway copy of main (not committed): a
`rules` mode in pr-context.py as the contract reads, a workflow step
`python3 base/scripts/pr-context.py rules "$GITHUB_EVENT_PATH" changed.txt`
with the build-PR step's `if:`, and a docs/checks.md row: all three tests
passed. Mutations of that copy each made the matching test fail: fail lines
ignored (C2), no curly quotes (C1 a), unquoted or empty words counted (C1 a),
README.md counted in any folder (C1 a), docs/ not covered (C1 a), every
change judged (C1 a), the step run only on test-writer PRs (C1 b), `|| true`
after the call (C2), the PR's copy run instead of base's (C1 b), the doc line
removed (C1 b).

## Result on main for C3 (1d20a2a)

| Test | Result | Why |
|---|---|---|
| test_C3_a.py | FAIL | A hyphen, en dash or em dash between the id and `fail`, and `fails`, are not read as fail lines: "CHANGELOG.md changed, a pass line and a fail line (hyphen: 'M8 - fail: x'): expected exit 1, got 0". |
| test_C3_b.py | FAIL | rules/ and starter-prompt.md are not operator text: "rules/operating-rules.md changed, no rule line: expected exit 1, got 0". |

test_C1_a.py, test_C1_b.py and test_C2.py still pass on main. Positive path
checked once on a throwaway copy of main (not committed): `rules/` and
`starter-prompt.md` added to the operator text, and FAIL_WORD taking a hyphen
or dash before the fail word and `fails`: all five tests passed.
