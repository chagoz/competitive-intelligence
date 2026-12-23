# Checks on every pull request

Every pull request to main, and every push to main, runs the repo's checks on
GitHub. The result shows on the pull request as one check run named `checks`.
A green run is the only proof that a change was checked: an agent's word is
not. This page says what runs, on which files, and how to read the result.

## Where the checks come from

The workflow is `.github/workflows/checks.yml`. It is triggered by
`pull_request_target`, so GitHub always uses main's copy of the workflow. The
job checks out main into `base/` and the pull request's latest commit into
`pr/`. Every script runs from `base/` and only reads the files in `pr/`. A pull
request that loosens a check, or the workflow, is still judged by main's copy
until it is merged.

The job holds no secret and can only read the repository. Ticket tests may run
scripts from the pull request's files, so the job is set up as if pull request
code runs in it: no stored credentials, read-only permissions, no cache.

## What runs

One job, `checks`, calls `scripts/run-checks.py`. On a build pull request it runs the rule-lines step first.
Each prints one line per check, PASS or FAIL, and run-checks ends on a Result line. An INFO line is information only and never counts.

| Line | Script | Input | What it checks |
|---|---|---|---|
| check-refs | `scripts/check-refs.py` | the pull request's files | Every section reference exists in the right rulebook. |
| check-templates | `scripts/check-templates.py` | the pull request's `templates/` | No content block is written in two templates. |
| check-words | `scripts/check-words.py` | the pull request's `templates/`, `rules/`, `skills/`, `docs/` | The word rules a search can find. |
| check-pages | `scripts/check-pages.py` | every `.html` page under the pull request's `docs/` | The design system's rules R1 to R4, R7 and R8 on the Stories page (`docs/design-system.md`, section 3): table titles as eyebrows, the story icon on story lists, competitor names semibold, the meta order, every level written "<Level> threat <n>" in the band of its number with a dot of the same colour, and only the page kit (its one style, its classes, no stylesheet link, inline styles only for display, top margin or the link line). R7 is judged against the pull request's own page kit, so a kit change and the pages it rebuilds land together. |
| check-sizes | `scripts/check-sizes.py` | every `.css` file in the pull request's `templates/page-kit/`, except `sheet.css` | Every text size in the page kit is one the design system names (`docs/design-system.md`, section 2: the type roles table and the Exceptions line). A new size fails until it is folded into a role or named there. |
| check-data | `scripts/check-data.py` | `tests/checks/check-data/pass/sample`, with the pull request's `docs/data-contract.md` | An invented data folder still matches the data contract. |
| check-messages | `scripts/check-messages.py` | every changed capture under `tests/captures/`, and every capture that names a changed file as its worded message, each on its own line | Captured operator messages follow the message rules. A sentence where the system says what it did fails anywhere in a message, such as "I checked the page" or "I made sure every link opens" (M8). Lines about what comes next pass, such as "I'll walk you through it", and so do option labels such as "I shared it". A Message heading may name the worded message it shows: `## Message 1, template: rules/operating-rules.md, Share this page once`. Each paragraph must then be a paragraph of that template, with any text in place of a `[placeholder]`, but no added sentence. A paragraph may be left out, and a lone link may sit anywhere. Any other paragraph fails (M18), and so does a named template that cannot be found. A one-line worded message is named by its opening words, such as `template: rules/operating-rules.md, Here is your`. A file with no Message heading, such as a pick sheet a run checks on its own, is checked as one whole message. A message that names its template opens with that template's first line, so it needs no bold first line (M1). The template is read from the pull request's files, so a changed worded message fails a capture that no longer fits it, even when the capture did not change. A short message over 80 words fails (M16). Lines quoted with `>`, a fenced post, failure lines, list items, table rows and a question's options are not counted: the limit is on prose. The pick sheet has no limit. With no capture to check, the line reads "check-messages: no capture changed and no capture names a changed file". |
| check-messages skills | `scripts/check-messages.py --skills` | every fenced block with answer options written `**A.** label` (at a line's start or inline after a numbered item) in `skills/*/SKILL.md`, `templates/*.md` and `rules/*.md`, plus every option line written in prose there, such as a skill's one-line `**Next:** A. Confirm · B. Correct a line`, on every pull request | Each question block keeps option labels to five words or fewer (a method name listed under M10 in `rules/language-guidelines.md` is allowed), opens no label on "Type" (a typed reply is the answer), marks no option, in prose lines too: no suggested or recommended tag, bracketed or not, and no label set apart in bold; says what silence does, puts no reply code like 1A on a line without a label, and opens a bold title only with an emoji from THE EMOJI SYSTEM list in the same file. |
| check-messages changelog | `scripts/check-messages.py --changelog` | every update headline in `CHANGELOG.md`, on every pull request | Every headline uses only emoji from THE EMOJI SYSTEM list. From the version named in `rules/language-guidelines.md` (Update headlines), a headline also fails when it uses a word from the U1 or U2 lists there (a listed method name such as "reality check" excepted), holds a second sentence, or, in a fix release, has text after it or any line below it, up to the next entry (U1 to U3). An entry with no bold headline fails too. Operators read these headlines in the Update available line. |
| kit-version | `scripts/run-checks.py` | the changed-file list, and `templates/page-kit/VERSION` on the pull request and on its base | A pull request that changes the page kit's code (`kit.css`, `kit.js`, `snippets.html`, `icons.html`, `fonts.css`, `scripts/page-kit.py`, `scripts/render-profiles.py`) also raises the number in `templates/page-kit/VERSION`, and no pull request lowers or removes it. Every page carries that number, so the next run knows a page is older than the kit and gives it the current design (`rules/operating-rules.md`, "A page built with an older page kit gets the current design first"). |
| kit-upgrade | `scripts/run-checks.py` | `templates/page-kit/upgrades.py` and the changed-file list | Every kit version from 3 has an entry in `UPGRADES`, and a kit version whose pull request changes `snippets.html` (how a block is built) has an upgrade step, not None. The step rewrites an old digest or Stories page's blocks to the new markup when `scripts/refresh-page.py` gives that page the current design, without changing a word. A pull request that turns an existing step back into None fails too. Before kit 3 no kit-upgrade line is printed. |
| self-test | every script above | `tests/checks/<script>/fail/` and `pass/` | The checks themselves still work (see below). |
| rule-lines | `scripts/pr-context.py rules`, its own step before the others | the pull request description and the changed-file list | A build pull request that changes text an operator reads needs rule lines in its description. That text is `CHANGELOG.md`, `README.md`, `starter-prompt.md`, and anything under `skills/`, `templates/`, `docs/` or `rules/`. A rule line judges one writing rule of `rules/language-guidelines.md` and quotes the words it judges: `[rule id] pass: "[the words judged]"`. The rule id must be real: one that `rules/language-guidelines.md` defines in bold, such as M8 or U1, or one of its heading titles, such as Sentence shape. An id that lists several, such as `M8, U1`, is real when each one is. The rule-lines line says PASS when the description holds at least one rule line and every rule line says pass with a real id. After a fix to the description, push a new commit: the gate reads every run on the latest commit. |
| workflow-untouched | `scripts/run-checks.py` | the changed-file list | The pull request changes nothing under `.github/`. A change to the workflows is merged by a person, never through the gate. |
| tests-untouched | `scripts/run-checks.py` | the changed-file list | A build pull request changes nothing under `tests/tickets/`, renamed files included. |
| tests-pr | `scripts/run-checks.py` | the changed-file list | A test-writer pull request changes only its own ticket folder. |
| ticket | the ticket's tests | `tests/tickets/<ticket>/` | Each acceptance criterion of the ticket (see below). Red when the description has no `Ticket:` line. |
| KIT | none | `criteria.md` | A criterion only the test kit can decide is listed, never passed. |

The page check of a run, `skills/weekly-digest/digest_check.py parity`, does not run here. The skills run it
on each page they write. It fails a page that does not draw every section, score and legend of the stored file.
A lone Talk or Implement mark, on an entry with no threat score, counts as a score: a page that drops or flips it
fails. The check script written in `skills/weekly-digest/SKILL.md` is the same file, word for word.

`scripts/check-release.sh` does not run here. It needs the private denylist,
and its log could show the denylist's terms. It stays the gate for the public
repository.

## Self-test: checking the checks

Each script has sample cases under `tests/checks/<script>/`. A case under
`fail/` breaks one rule on purpose and holds an `expect.txt` with the text the
script must print. A case under `pass/` breaks nothing. The self-test is red
when a fail case does not exit 1, when its output lacks the `expect.txt` text,
when a pass case does not exit 0, or when a rule has no fail case that shows
it. The list of rules per script is kept in `scripts/run-checks.py`, so a pull
request cannot drop a rule's case unnoticed. A fail case that is new in a
pull request and that main's script does not fail, such as one for a rule the
pull request adds, is an INFO line there and counts for no rule. The run on
the push to main checks it with the merged script: if the case is wrong, main
turns red after the merge, so read every INFO line before merging. `check-refs` skips
`tests/checks/`, since those files break the rules on purpose.

## Tickets: tests written before the build

1. When a ticket starts, an agent that does not build it writes one test per
   acceptance criterion in `tests/tickets/<ticket>/`, with `criteria.md`
   listing each criterion as `- C1: text`. A criterion that only the test kit
   can decide ends with `[kit]` and has no test.
2. That agent opens a pull request that changes only that folder. The workflow
   sees this from the changed-file list (never from the pull request's text)
   and runs the tests in test-writer mode: each test must fail, since nothing
   is built yet. It is merged on its own.
3. The build pull request names its ticket with a line `Ticket: <ticket>` in
   its description. The check runs main's copy of the ticket's tests on the
   pull request's files. It is red when a criterion has no test, when a test
   fails, or when the pull request changes anything under `tests/tickets/`.

4. A test can be wrong, and is then corrected by a test-writer agent too, in
   a pull request that changes only that ticket's folder. Test-writer mode
   then sorts the tests by what the pull request does to them:
   - A test it leaves unchanged from main is not judged on failing first. It
     is run to see whether the ticket is built: the ticket counts as built
     when at least one test is unchanged and every unchanged test passes.
   - A test it changes is a correction. On a built ticket a correction must
     pass; on a ticket not built yet it must fail, like any test written first.
   - A test it adds is new. A new test must fail, built ticket or not, since
     it asks for something not built yet.

   A ticket folder that is new on main has only new tests, so every test must
   fail, as in step 2.

   Three things stay red, built ticket or not: removing a test that is on
   main, dropping a criterion, and marking a tested criterion `[kit]`. When
   the pull request changes any other file in the folder, such as shared code
   the tests import, no test counts as unchanged, so the ticket counts as not
   built and every test must fail. A folder inside the ticket folder, such as
   `fixtures/`, counts as unchanged when it holds the same files as on main
   and each of them is unchanged. When a test of a built ticket breaks, the
   ticket counts as not built: correct every broken test in the same pull
   request. The check cannot tell a fair correction from a weaker one: on a
   built ticket, any correction that passes is green, even one that tests
   less, and so is one for a criterion added after the build. What guards
   that is who opens it: a test-writer agent that did not build the ticket,
   never the builder. A ticket with a single test, or a fix that also needs
   its shared code changed, cannot be corrected through the gate: a person
   merges it.

A change with no ticket says `Ticket: none`. A description with no `Ticket:`
line at all is red, so a build cannot skip its tests by leaving the line out.

A test is run as `python3 tests/tickets/<ticket>/test_Cn.py <pr folder>`.
Exit 0 means the criterion is met. A test may run the pull request's scripts.
Each test runs apart: Python starts isolated, with a fresh home and temp
folder, Python's cache files turned off, and every process the test started
is stopped when it ends, even one that detached itself. This needs Linux, as
on GitHub; elsewhere the ticket line is red. A test that starts Python with
`-I` should also pass `-B`, or its cache files count as a change. Before the
tests and after each one, the runner takes a fingerprint of main's scripts,
workflows and the ticket's tests: every file, folder and link, cache files
included. Cache files from an earlier local run are removed before the first
fingerprint. A change still there at the next fingerprint turns the ticket
line red.

## Test kit: does the AI output still hold

GitHub cannot run the skills, and real data never enters this repository, so
AI output is judged by a test kit kept outside the repository with the real
data it reads. An agent that did not build the change runs the weekly digest's
scoring three times, blind, on frozen inputs, with every write blocked. Then
`scripts/kit-check.py` judges the three runs against `tests/kit/pass-bar.md`:

```
python3 scripts/kit-check.py <set folder> --pass-bar tests/kit/pass-bar.md
```

The set folder holds `run-1`, `run-2`, `run-3`, each with the candidate sheet
(`gate-sheet.md`) and the scores (`result.json`). Four rules, one FAIL line
each: `missing-section` (a sheet part the pass bar names is absent),
`missing-field` (a key the pass bar names is absent), `score-out-of-range` (a
score, threat, grade or certainty outside its allowed values), and
`picks-too-different` (the top picks differ across runs by more than the pass
bar allows). Exit 0 pass, 1 a fault, 2 cannot check (fewer than three runs,
unreadable results, or a pass bar missing a section). It writes nothing.

The pass bar changes only through a reviewed pull request. Each rule has an
invented fault case under `tests/checks/kit-check/`, so the self-test shows
that kit-check still catches it. Each kit run keeps a log of the commit it
tested, who ran it, who built the change, and whether its inputs and the
repository stayed unchanged. kit-check and the pass bar always come from main,
never from the change under test. A reference run of main is kept before any
large change, so its result can be compared with the run after it.

The sheet is read between the lines `<!-- sheet -->` and `<!-- end sheet -->`
in `gate-sheet.md`, so the write plan after it never counts.

Limits: the kit judges shape, allowed values and stability, not whether a
score is the right call; that stays with the operator at the gate. The runs
are agents with a shell: the log proves their inputs, the kit folder and the
repository are unchanged, not that nothing else was touched.

## Exit codes

Every script follows the same meaning:

- Exit 0: the check passed.
- Exit 1: the check found a problem. The FAIL line and the output under it say what.
- Exit 2: cannot check (a missing input, an unreadable file, a timeout). Exit 2 counts as red: a check that could not run never passes.

`scripts/run-checks.py` exits 0 only when no line is FAIL (PASS, KIT and INFO lines never make it red), and 1 otherwise.

## Merging: merge-gate

The repository is private on GitHub's free plan, so GitHub cannot block the
merge button on a red check. Agents merge only through `scripts/merge-gate.py`:

```
python3 scripts/merge-gate.py <pr-number>
```

It reads the pull request's latest commit and the `checks` runs on it. It
merges only when every run named `checks` on that commit ended in success, so
a workflow added by the pull request cannot pass in its place, and it passes the commit to
GitHub, so a commit pushed after the green run makes the merge fail. It
refuses (exit 1, with a REFUSE reason) when there is no run, or the run is
queued, in progress, or ended in anything else. It prints the green run's link,
which goes in the handoff.

## What this cannot catch, and how it is covered

- A push straight to main cannot be blocked on the free plan, only seen after
  the fact: every push to main runs the same checks, so a change that breaks a
  check shows a red run on main.
- A pull request that changes a check script is judged by main's copy, so the
  change itself is only tested after the merge, by the push run. Before you
  open such a pull request, run its own copy locally:
  `python3 scripts/run-checks.py --base . --pr .`
- A green run is checked against main as it was when the run started. If main
  moved since, the push run after the merge checks the result.
- Rule lines are the author's own word. The check reads that they are there
  and that each says pass, never whether the words follow the rules. The
  reviewer of the text judges that.
- `Ticket: none` skips the ticket tests on the pull request's own word.
  Whoever merges checks that the change really has no ticket.
- The ticket tests run on the same machine as the checks. A test that runs
  the pull request's code is kept apart as described above, but not in a
  sealed container: a deliberate attack from inside the repository's own
  pull requests is out of scope.
- The checks read files. Whether an AI run still produces good output is the
  test kit's job, not this one.

## The first run

The workflow reaches GitHub only once it is on main, since
`pull_request_target` always uses main's copy. So the pull request that added
it was merged by a person, and the next pull request, naming
`Ticket: checks-on-every-pr`, gave the first green run and went through
merge-gate.

If a red run stays on a pull request after a fix that adds no commit (for
example a `Ticket:` line added to the description), push a new commit: the
gate reads every `checks` run on the latest commit, old ones included.
