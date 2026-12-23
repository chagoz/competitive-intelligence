# every-named-competitor-profile: Every competitor a digest names has a profile

Written by the test writer from the ticket's brief and criteria only, before
the build. From the first digest, every competitor a reader sees has a
profile to open, so a recommendation rests on a baseline instead of one
week's news. A new operator's profiles/ folder starts empty, and today only
competitor-profile-setup builds a profile, behind a human gate. The owner's
rules: profile work is system upkeep, done by the run, told after in one
line, never asked. The first run creates a page for every listed competitor,
even almost empty, so the operator can ask for its update.

Run a test as `python3 -I -B
tests/tickets/every-named-competitor-profile/test_Cn.py <pr_root>` (exit 0
pass, 1 fail). harness.py is shared code, not a test. Standard library only,
no network. Tests read files in <pr_root>; test_C1.py builds its data folders
in a temp folder outside <pr_root> and removes them. Every company name used
is invented.

Reading chosen (the interface contract the tests are written against):
- **Detection.** `python3 -I -B scripts/check-data.py <data folder>`, run from
  <pr_root> with no configuration file, so the competitor list is
  competitor-list.md and the profiles are profiles/ (the Data table's
  defaults). It prints exactly one line starting `NO PROFILE` when listed
  competitors have no profile, holding their count and each name, such as
  `NO PROFILE Competitor Profiles: 2 listed competitor(s) without a profile: Brightmesh, Kolvo.`
  No such line when every listed competitor has one. The line is not a
  fault: the exit code is the same as for the folder with the profiles
  present (0 on a well-shaped folder).
- **Listed competitors** are the "- " bullets under the group headings of
  `## Your groups` (`### 1 · Direct competitors` to `### 5 · Alternatives
  buyers already use`, and `### To sort`), laid out as the your-workspace/
  template is. A bullet under an `### AI-native flag` heading, under
  `## Corrections log`, under `## Not competitors` or under `## What to
  capture per company` (the template's own bullets) is not a listed
  competitor. A parenthetical is not part of the name: "Kolvo (AI-native)" is
  Kolvo. A name is counted once.
- **Has a profile**: a profiles/ file whose frontmatter Name equals the name
  (case aside), or whose file name is the name in lower case with each run of
  characters other than letters and digits written as "-" ("Tallowby / ERP
  with modules" is tallowby-erp-with-modules.md).
- **Data folder** in the test: the six file stores with their header rows
  (as tests/checks/check-data/pass/sample on main), profiles/, then
  competitor-list.md and the profiles the case names, each with every field
  the contract requires.
- **Starter profile.** templates/competitor-profile-template.md has a section
  headed exactly `## Starter profile` (up to the next `## ` heading) naming
  Name and Group from the competitor list, the website the list gives, and
  that nothing is invented, with an italic line holding a quoted request the
  operator can type that includes "update". The wording is not locked beyond
  that: it goes through a separate plain-language review.
- **Weekly digest, research pass.** Step 7 of skills/weekly-digest/SKILL.md
  (from `### Step 7` to the next heading) mentions `NO PROFILE` and
  `Starter profile`.
- **Weekly digest, write pass.** Phase 2 (from `## Phase 2` to the next
  `## ` heading) has a paragraph opening with the bold title
  `**Missing profiles are built by the run.**`, read up to the next
  bold-titled paragraph, heading or rule (`---`), blank lines included, so an
  italic line set on its own below belongs to it. It names
  `competitor-profile-setup`, says "up to 3" and "group 1", holds no "?",
  shows an italic one-line template holding `[n]` and "profile", and says the
  line is "left out" (or "no line") when no profile was created or completed.
- **Profile setup.** The "## Route first" section of
  skills/competitor-profile-setup/SKILL.md has a bullet holding "competitor
  list" and "no gate" or "without the gate" (case aside).
- Not asserted: that a live run writes the profiles (only a live run shows
  that), the exact one-line message, or which three starters a run picks.

- C1: When a listed competitor has no profile, the data check prints one NO PROFILE line with their count and each name, and nothing when every listed competitor has one. The line never changes the check's result.
- C2: The research pass writes a starter profile (name, group, what the list gives, nothing invented) for every listed competitor that has none, and the starter page tells the operator how to ask for its full update.
- C3: The write pass builds the full profile of every competitor the edition names that has only a starter or none, without asking, then completes up to 3 more starters, group 1 first.
- C4: The operator is told after the run in one line how many profiles were built, and sees no line when none was.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | On an invented list (Brightmesh, "Kolvo (AI-native)", Sorrelwick, "Tallowby / ERP with modules", Pellwick Labs, plus Quorrel under AI-native flag, Drizzleform under Not competitors, Vantrello in the Corrections log and the template's What to capture bullets), with Sorrelwick matched by frontmatter Name only (SORRELWICK in swk.md) and Tallowby by file name only: all profiles present gives no NO PROFILE line and exit 0; Brightmesh and Kolvo missing gives exactly one NO PROFILE line with 2, both names, no "(AI-native)" and no other name, and the same exit code; Kolvo and Tallowby missing likewise; the blank template list with no profile gives no line and exit 0. |
| C2 | test_C2.py | The template's `## Starter profile` section names Name, Group, the competitor list, the website and "invent", and holds an italic line with a quoted request holding "update". Step 7 of the weekly digest mentions `NO PROFILE` and `Starter profile`. |
| C3 | test_C3.py | The Phase 2 paragraph `**Missing profiles are built by the run.**` names `competitor-profile-setup`, "up to 3" and "group 1", and holds no "?". Route first in competitor-profile-setup has a bullet with "competitor list" and "no gate" or "without the gate". |
| C4 | test_C4.py | The same paragraph holds an italic line with `[n]` and "profile", and says "left out" or "no line". |
