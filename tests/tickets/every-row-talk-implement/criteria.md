Ticket: Every signal says Talk or Implement, company events included

# every-row-talk-implement: Every signal says Talk or Implement, company events included

Written by the test writer from the ticket's brief, criteria and the builder's
behaviour contract, before the build. Today the method stores company events
(Funding, Acquisition, Partnership, Integration, Senior hire, Ownership change
and Positioning) on a profile's Signal history table with the Talk/Implement
cell left empty, so story and profile pages show blank cells. The owner
decided every row carries one. The run judges each company event: live, or
signed and running, is Implement; announced for later is Talk. Positioning is
Talk.

Run a test as `python3 -I -B tests/tickets/every-row-talk-implement/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network, no browser. Every script a test runs is
<pr_root>'s own copy, started as `python3 -I -B` with <pr_root> as the working
folder. The tests write only to a temp folder outside <pr_root>, removed
after. Data folders and profiles are built by harness.py in that folder, never
copied from <pr_root> or from real data. Every name is invented (Groundline
world: Inkhaus, Claimwise, Sorrel, Cyclometric).

real_data_check.py is not a test and CI does not run it. Run by hand, it
copies a real profiles snapshot to a temp folder (the path is in the script,
or given as a second argument), runs migrate-profiles with --write on the
copy, runs check-data on a data folder around it, and checks every old row
with an empty cell gets a TO GRADE line, a Partnership row among them, exit
code unchanged. It prints SKIP and exits 0 when the folder is not there. It
names no company and the real data never enters the repository.

Reading chosen (the interface contract the tests are written against):
- **check-data.py.** `python3 scripts/check-data.py <data folder> --contract
  <pr_root>/docs/data-contract.md`. A data folder holds every file store with
  its header row, the five outputs folders and `stories/`.
- **New and old rows.** A row of a new-form (nine-column) Signal history
  table is new when Threat, Read or Title is filled (`is_new_row` today). Any
  other row is old, as is every row of an old five-column table (Date | Type
  | What happened | Talk/Implement | Source), whose fourth column may still
  be named Grade. Tables count under `## ... Signal history` and under
  `### 📒 Signal history` inside the Working record.
- **TO FIX (C2).** A new row with an empty Talk/Implement cell, whatever its
  Type, gets a line whose state word is `TO FIX` (at the start of the line or
  of a detail line `- TO FIX ...`), naming the row's date and holding the
  words "Talk or Implement" (case aside). Today's form is `TO FIX <file>.md,
  Signal history <date>: <fault>. <fix>.`; only the state word, the date and
  the words are asserted. TO FIX lines keep today's exit code: 0 on a folder
  that is otherwise well shaped, and the profiles line is not MISSHAPED. A
  new Partnership row with Implement and an empty Threat gets no TO FIX line
  at all (no Talk/Implement line, no threat fault).
- **TO GRADE (C3).** Every old row with an empty Talk/Implement (or Grade)
  cell gets exactly one line whose state word is `TO GRADE` (at the start of
  the line or of a detail line), naming the profile file (its identifier,
  with or without `.md`, case aside) and the row's date as stored. A line
  may name several rows of one profile; each row must be named by exactly
  one line. Rows carrying Talk or Implement, and new rows, get none. TO GRADE
  is upkeep, never a failure: the exit code is the same as for the same
  folder with every cell filled (0), and the profiles line is not MISSHAPED.
  skills/monthly-reality-check/SKILL.md and
  skills/competitor-profile-setup/SKILL.md each hold a paragraph with the
  words "TO GRADE" and "reason" (the run judges each TO GRADE row once in the
  write plan, with a one-line reason the operator can check).
- **The rule (C1).** No sentence under rules/, skills/, templates/ or docs/
  (docs/history.md aside; CHANGELOG.md is outside these) still says a
  Talk/Implement cell is left empty for some rows: "no talk-versus-implement",
  "empty Talk/Implement", "Talk/Implement cell is left empty", "carries no
  Talk/Implement", "no Talk/Implement", or "left empty" / "leaves the cell
  empty" / "an empty cell on such a row" in a sentence (or just after one)
  naming Talk/Implement, unless that sentence is about the Threat cell.
  analysis-rules.md §2.5 (the `### 2.5` heading, renamed or not) has a
  sentence joining Implement with live, signed or running, a sentence joining
  Talk with announced or later, and a sentence saying every (or each) row or
  signal carries Talk or Implement, with no exemption in it. The Event
  paragraph of §2.5 does not count (it already pairs Implement with a live
  demo).
- **Pages (C4).** No script draws Signal history rows on a page: render-profiles
  leaves Signal history out, and the Stories page's Signals list is drawn by
  the run from templates/story-template.md ("What the Stories page draws from
  it"). So C4 is asserted on both: render-profiles draws a profile whose
  latest row is a Partnership carrying Implement with "Implement" in its
  Latest signal graded fact (already true on main), and the story template's
  section says, in a sentence naming Talk/Implement, that every signal or row
  shows it, company events included, or that it is never empty (or always
  shown).
- **The weekly sheet and the digest (C5, added after the build).** Read from
  <pr_root>'s files, tokens only, never whole sentences.
  skills/weekly-digest/SKILL.md: a paragraph naming a corporate (or company)
  event, the write plan, Signal history and §2.5 holds both words Talk and
  Implement; and a paragraph naming a corporate event and "no threat score"
  has a marked mark (`🔧 Implement` or `🗣️ Talk`) before its last "no threat
  score". templates/digest-template-structure.md: a sentence or list item
  about an entry holding "only corporate events" holds Talk and Implement (or
  a marked mark) and still says it has no threat score (no score, not scored,
  never scored, unscored or without a score). rules/operating-rules.md, the
  **Resolve before research.** paragraph: a sentence holding `TO GRADE`, with
  the sentence after it, says it stops nothing (stops nothing, never stops,
  does not stop, ...) and names monthly and profile. The Groundline examples:
  the Cyclometric pulse entry in docs/examples/groundline-weekly-digest.md
  (from `### Cyclometric` to the next heading or Other competitors) and in
  docs/examples/groundline-digest-page.html (the Competitor pulse article
  linking `#cyclometric`, tags stripped) each carry exactly one of Talk or
  Implement as a value (the label "Talk/Implement" and "Talk or Implement"
  left out) and no threat score (no n/5, no circle, no "High threat"-style
  level, no `dot` class); docs/examples/groundline-profiles/cyclometric.md
  carries one in its What changed item for the retail partnership (a
  Talk/Implement part, as the profile template's item parts allow) and in
  the Talk/Implement cell of its 2026-11-26 Signal history row. The three
  examples give the same mark. Which mark is right is not asserted.
- Not asserted: the exact wording of a TO FIX or TO GRADE line beyond the
  above, how the run judges a row (its reason's wording), the Notion read
  layer's Working record table, and the profile template's "Latest signal
  graded ... empty when the row has none" line (a group 5 profile has no
  table, so it may stay).

- C1: The method rule says every signal row, company events included, carries Talk or Implement, and says how a company event is judged.
- C2: A new weekly or monthly run writes Talk or Implement on every new row: check-data gives a TO FIX line for a new row with an empty Talk/Implement cell, whatever its Type.
- C3: Existing rows with an empty cell are filled once, each with a one-line reason the operator can check: check-data names each as TO GRADE, without failing, and the monthly and setup skills judge them in the write plan.
- C4: No story or profile page shows an empty Talk or Implement cell.
- C5: A corporate event keeps its Talk or Implement on the weekly candidate sheet, in the digest and in the examples, still with no threat score, and an old row waiting for its grade stops no run.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | No sentence under rules/, skills/, templates/ or docs/ (docs/history.md aside) says a Talk/Implement cell is left empty for some rows. analysis-rules.md §2.5 says live, or signed and running, is Implement, announced for later is Talk, and every row carries Talk or Implement. |
| C2 | test_C2.py | inkhaus (nine columns) with new rows: Partnership, Positioning, Signal and Funding with an empty Talk/Implement each get a TO FIX line naming the date with "Talk or Implement"; a Partnership with Implement and no Threat and a Signal with Talk get no TO FIX line; profiles not MISSHAPED; exit 0. Control: the same rows all filled give no such line, exit 0. |
| C3 | test_C3.py | claimwise (five columns, Grade header, `##`), inkhaus (nine columns: one new row, old rows) and sorrel (five columns, Talk/Implement header, `###` inside the Working record): each old row with an empty cell (Funding, Signal, Partnership, Positioning, Acquisition, Senior hire) gets exactly one TO GRADE line naming file and date; rows with Talk or Implement and the new row get none; profiles not MISSHAPED; exit code equal to the filled control (0), which prints no TO GRADE line. Both skills hold a paragraph with "TO GRADE" and "reason". |
| C4 | test_C4.py | render-profiles draws cyclometric (latest row a Partnership with Implement) with Implement in Latest signal graded. story-template.md, What the Stories page draws from it, keeps Talk/Implement in the Signals row and says every signal shows it, company events included, never empty. |
| C5 | test_C5.py | weekly-digest SKILL.md: the corporate event write-plan paragraph says Talk or Implement per §2.5; the candidate sheet's Score field for a corporate event shows `🔧 Implement` or `🗣️ Talk` before "no threat score". digest-template-structure.md: a pulse entry holding only corporate events carries Talk or Implement, still no threat score. operating-rules.md, Resolve before research: a TO GRADE line stops nothing and the next monthly check or full profile update grades the rows. Groundline examples (weekly digest, digest page, cyclometric profile item and 2026-11-26 row): the corporate event carries one mark, the same in all three, and no threat score. |

## Result on main (ede2929)

| Test | Result | Why |
|---|---|---|
| test_C1.py | FAIL | Eight sentences still exempt company events: analysis-rules.md §2.5 (two, plus Positioning "carries no Talk/Implement"), language-guidelines.md "One exemption, corporate events" (two), monthly-reality-check Step 6, competitor-profile-setup "Corporate events", competitor-profile-template.md "Left empty on the seven other types". §2.5 names neither outcome and does not say every row carries one. |
| test_C2.py | FAIL | check-data checks no Talk/Implement cell: the four new rows with an empty cell (Signal included) get no TO FIX line. The rows that carry one already pass, with exit 0. |
| test_C3.py | FAIL | check-data has no TO GRADE line (old rows, and every old five-column table, are never read); neither skill names TO GRADE. The exit code (0) already matches the control. |
| test_C4.py | FAIL | The story template's Signals part lists Talk/Implement as the row has it and never says a company event's cell is filled. The render-profiles part already passes. |
| real_data_check.py | FAIL (by hand) | On the real snapshot (26 profiles, 23 with tables): 88 old rows with an empty cell, all company events (32 Partnership), get no TO GRADE line; exit 0. |

Positive path checked once on a throwaway copy of main (not committed):
check-data with a Talk or Implement TO FIX in check_new_rows and a TO GRADE
line per old row with an empty fourth cell (five- and nine-column tables),
the rule sentences rewritten in analysis-rules §2.5, language-guidelines, the
two skills and the two templates, and a TO GRADE paragraph in each skill:
all four tests and real_data_check.py passed (88 TO GRADE lines, exit 0).
Mutations of that copy (no TO GRADE for five-column tables; exit 1 when a
TO GRADE line is printed) each made test_C3.py fail.

## Result on main for C5 (470fcbc)

| Test | Result | Why |
|---|---|---|
| test_C5.py | FAIL | The weekly digest's write-plan line for a corporate event and its Score field (*Company change, no threat score*) carry no Talk or Implement; the digest template says an entry holding only corporate events "carries no score line"; Resolve before research names no TO GRADE line; the Groundline examples show "Corporate event, not scored" with no mark, and the cyclometric 2026-11-26 row has an empty Talk/Implement cell. test_C1 to test_C4 still pass. |

Positive path checked once on a throwaway copy of main (not committed): the
five edits of the follow-up, with Talk on the Cyclometric partnership in all
three examples, made test_C5.py pass, and test_C1 to test_C4 still passed.
Reverting any one of the six files, emptying the profile row's cell alone, or
giving the digest example a different mark from the other two each made it
fail. Another wording (`🗣️ Talk` or `🔧 Implement`, then *Company change, no
threat score*; "its Talk/Implement cell judged per §2.5") also passed.
