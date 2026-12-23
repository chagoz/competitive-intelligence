# digest-builds-folder: A first digest builds the missing data folder itself

Written by the test writer from the ticket's brief and criteria only, before
the build. Today, when setup's four documents (about-us.md,
competitor-list.md, watch-list.md, voice.md) exist but the data folder was
never built, `run competitive digest` stops in
skills/weekly-digest/SKILL.md Step 5.2, cause 2, and the only way out is
running setup again. After the ticket the run builds what is missing
itself, the way setup Phase 2 Part A does (shows what it will create, one
yes), then goes on with the digest.

Run a test as `python3 -I -B tests/tickets/digest-builds-folder/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network. Tests only read files in <pr_root>.

Reading chosen (the interface contract the tests are written against):
- **Rules, not wording.** C1 to C3 read the rule written in
  skills/weekly-digest/SKILL.md. The builder phrases it freely: each test
  looks for the parts of the rule, not for a sentence.
- **The build passage.** A block of the weekly digest skill (a paragraph,
  list item or table row) holding a build word (build, create and their
  forms, counted only when not negated: "never builds" is no build) and
  the data folder, configuration.md or "what is missing". Its region is that block plus the next four blocks of the same section. Each
  part of the rule may sit anywhere in the region. It never sends the
  person to type setup again (`/ci-system-setup`, `continue setup`, run or
  type setup, setup again), except in the case of a missing setup document.
- **One owner for the folder list.** docs/data-contract.md holds the
  layout. Setup Phase 2 Part A owns the plan of what to create, and may
  instead point to docs/data-contract.md as the one place the list lives.
  The weekly digest builds from the owner and names it, and never copies
  the list: at most four of the plan's paths in the build passage, and at
  most one block under skills/, rules/ and templates/ listing seven or more
  of them. The list may move to a shared file; the weekly skill and setup
  then both name that file.
- **Setup's documents.** "The four documents", "setup's documents", or
  about-us, competitor-list and watch-list by name. Voice is never
  required: weekly-digest Phase 2 Step 1 says an empty or missing voice.md
  is not wrong, and setup Step 0 skips its questions once the other three
  exist, so C2 reads a missing about-us.md, competitor-list.md or
  watch-list.md as the stop, and a sentence exempting voice passes.
- **Misshaped.** The word misshaped, or "missing a column", "set up
  differently", "wrong shape", in one sentence with a stop that is not
  negated ("no longer stops" fails). Nothing overwritten may be said in the
  build passage itself, or inherited from setup Part A when the passage
  builds through it and Part A still says so. A build passage that says it
  replaces, overwrites, rewrites or resets (not negated) fails, even when
  it names setup Part A.
- **Docs.** docs/setup-guide.md and docs/faq.md, HTML comments removed. A
  table row is read as one unit (a FAQ problem and its fix together); other
  text by sentence. A setup command next to a recovery word (again, re-run,
  data folder, configuration.md, picks up where, left off, goes on from
  there, partway) fails, unless the command is negated just before it. The
  first instruction to start setup is not read. Branch stranger-walkthrough
  (PR 127) also edits both docs; its FAQ row "A run stops because
  configuration.md or the data folder is missing" and its "type
  `/ci-system-setup` again" sentence both fail C4 as written. The build
  pull request is based on PR 127's branch and merges after it.
- **Live run.** C5 is the ticket's test section: one live run on the real
  test dataset with the data folder removed. Only the kit can run it.
- Not asserted: the wording of the build offer message, or what a scheduled
  run does while it waits for the yes.

- C1: With the four documents present and no data folder, `run competitive digest` offers to build the folder, builds it on one yes, then runs the first digest.
- C2: With any of the four documents missing, the run still stops and sends the person to setup.
- C3: A folder that exists but is misshaped still stops as today: nothing is overwritten.
- C4: Docs read back: the setup guide and FAQ no longer mention typing setup again.
- C5: One live run on the real test dataset, with the data folder removed, offers the build, builds it on one yes and delivers the first digest's pick list. [kit]

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | The weekly digest skill has a build passage (build word not negated) that names setup's documents, asks one yes (or confirmation) before creating, builds from setup Phase 2 Part A (or docs/data-contract.md or the file that now owns the folder list), goes on to research and the first digest (or as usual), and never sends the person to type setup again. The folder list has one owner besides docs/data-contract.md and the build passage names at most four of its paths. Step 5.2 points to the build. |
| C2 | test_C2.py | One block of the weekly digest skill says a missing setup document stops the run, names about-us, competitor-list and watch-list (or the four documents; voice not required) and sends the person to setup (`ci-system-setup`, or run, type, start or back to setup). |
| C3 | test_C3.py | The weekly skill still stops on a misshaped store; a build passage says a misshaped store still stops (stop not negated), that the build overwrites nothing (in its words, or through setup Part A, which still says so), and never that it replaces, overwrites, rewrites or resets. |
| C4 | test_C4.py | The setup guide and FAQ hold no unit pairing a setup command with a recovery word, unless negated; one of them says the digest (not setup) builds the missing data folder or configuration.md. |
