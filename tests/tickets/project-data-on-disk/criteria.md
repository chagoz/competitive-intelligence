# project-data-on-disk: A run updates the Competitors page even when your data lives in the Claude project

Written by the test writer from the ticket's brief only, before the build. On
a real scheduled run the operator's data folder lived in the Claude project,
read and written with project tools, not on the run's own disk. The run
skipped check-data.py, migrate-profiles.py, read-profiles.py and the
Competitors page rebuild (scripts/render-profiles.py) and publish, writing
that the profile files were not on disk in this session. Another run in the
same setup copied the files to its own disk first and carried on. No skill
said to copy them, and the method text even allowed reading by hand "in a
Claude project".

Run a test as `python3 -I -B tests/tickets/project-data-on-disk/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). Standard library only, no network, no
fixtures: the tests read the pull request's skill and rule text.

Reading chosen (the interface contract the tests are written against):
- **The rule paragraph.** Each skill that runs a script on data files
  (check-data.py, migrate-profiles.py, read-profiles.py, render-profiles.py,
  archive-data.py) holds exactly one paragraph opening with the bold lead
  `**Data in the Claude project.**`. Those skills are weekly-digest,
  monthly-reality-check, competitor-profile-setup and competitive-mission.
  The paragraph (that line to the next blank line) holds, case aside, "local
  working folder", "copy", "back through the project", "not on disk" and
  "never skipped": when the data folder lives in the Claude project, copy the
  files the script reads to a local working folder, run the script there,
  write any changed file back through the project; a script is never skipped
  because the files are not on disk.
- **No exception.** A sentence is split at `.`, `!`, `?`, `:` or `;` followed
  by a space, or at a line break. Outside a rule paragraph, no sentence in
  skills/*/SKILL.md, rules/*.md, docs/data-contract.md or
  templates/read-layer-adapters.md names the setup ("claude project", "on
  disk" or "project tool") and also holds a skip phrase ("skip", "cannot run",
  "can't run", "cannot be run", "not run", "by reading", "by their headings",
  "keep the old page", "not publish"; C2 uses the same list without "by their
  headings"), once any "never skip..." is taken out of the sentence. The words
  "not on disk in this session" appear nowhere in those files. A Notion
  exception that does not name the setup is not touched.
- **The write pass.** weekly-digest Phase 2 `### Step 4, write and read back`
  has a sentence holding "render-profiles.py", "profiles page" or
  "Competitors page", and "Claude project": the profiles page is rebuilt with
  render-profiles.py and published in that setup too.
- No helper script is asked for: project files are reached only with project
  tools, so a script cannot do the copy. Not asserted: what a live run does.

- C1: Each skill that runs a script on data files states, once, how to run it when the data folder lives in the Claude project (copy to a local working folder, run there, write changed files back through the project), and no method text lets a run skip a script for that reason.
- C2: The weekly digest write pass rebuilds and publishes the Competitors page when the data lives in the Claude project, with no exception for project-stored data in the steps that rebuild or publish it.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | One `**Data in the Claude project.**` paragraph in each of the four skills, holding the five phrases; no sentence pairing a setup word with a skip phrase in any skill, rule file, the data contract or the read-layer adapters; no "not on disk in this session". On main it fails on the missing paragraphs and on four sentences: monthly-reality-check's archive step, two in rules/operating-rules.md (the data check and Reading profiles) and docs/data-contract.md, Archive. |
| C2 | test_C2.py | weekly-digest Step 4 of the write pass has a sentence with "render-profiles.py", "profiles page" or "Competitors page", and "Claude project"; Step 4, `**The read layer waits for the gate.**` and `**First, bring the store up to date.**` carry no sentence pairing a setup word with a skip phrase. |
