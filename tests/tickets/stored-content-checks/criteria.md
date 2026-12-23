# stored-content-checks: check-data checks what new-form stores hold, and the page kit keeps placeholder links from readers

Written by the test writer from the ticket's brief and criteria only, before
the build. Run a test as
`python3 -I -B tests/tickets/stored-content-checks/test_Cn.py <pr_root>` (exit 0
pass, 1 fail). harness.py is shared code, not a test. Standard library only,
no network, no browser. The tests read files in <pr_root> and write only to a
temp folder outside it, removed after. Fixtures are this folder's own copies
(`fixtures/`), never <pr_root>'s, so a build cannot change what they judge.
Every name in the fixtures is invented (Groundline world).

Reading chosen (the interface contract the tests are written against):
- **How check-data is run**, as CI runs it: from <pr_root>,
  `python3 -I -B scripts/check-data.py <data folder> --contract
  docs/data-contract.md`. Exit 0 well shaped, 1 a problem. A problem is
  "reported" when one output line holds the thing's name (row date, item
  title, file name) and the fault's word, compared in lower case.
- **TO FIX lines (C1 to C4, C9).** After the operator-message review
  (rules/language-guidelines.md Part 4, M1 to M17) the lane owner changed
  the behaviour: a fault in new content (a new Signal history row, a new
  Reality check item, a Dated value, a Never stored word in a new item, a
  new row or a new edition) no longer makes the store misshaped and no
  longer changes the exit code. check-data prints it on a line of its own
  kind that starts with the label `TO FIX` (leading spaces allowed). The
  line names the profile (its file name, as `sorrel`) or the edition (its
  file name, as `2026-12-14-weekly-3`), the row (its date) or the item (its
  title), the fault's word and the fix. A Never stored word may name its
  row or item by its line number, as the review's example does
  (`"Medium" as a level on line 5. Write Moderate.`). With only TO FIX
  lines the exit code is 0 and no MISSHAPED, MISSING or STOP line is
  printed. Clean new content prints no TO FIX line, and neither does old
  content (C5). A TO FIX line is in plain words (C9): it ends with a full
  stop, never says "ISO", joins no two sentences with a semicolon, glues
  no second idea on after a comma (", write Moderate"), and names a fix
  with a word such as Write, Remove, Add, Use or must. Text in quotes (a
  value copied from the file, as `Dated 'last autumn'`) is not judged. No
  TO FIX line is printed twice in one run. The weekly and monthly skills
  put each TO FIX line once in the improvement matrix at the end of the run
  (M15), never as a stop (C7, read loosely).
- **A data folder** in a test holds every file store with its header row
  (the fields the contract names today), the five `outputs/` folders, then
  the fixture files the test names.
- **A new-form profile** is one whose `## ... Signal history` table has the
  nine columns of the contract, in order: Date, Type, What happened,
  Talk/Implement, Threat, Source, Story, Read, Title; the fourth may still
  say Grade (template, New columns on an old table: an older header keeps
  Grade until the rename). A table of five columns (Date, Type, What
  happened, Grade, Source) is old form. An old table widened at its next
  change, as the template says, is new form from then on.
  The table counts under a `##` or a `###` heading: seven real profiles keep
  it inside the Working record as `### 📒 Signal history` (below a
  `#### **Working record ...**` line); the table ends at the next heading.
- **A new row** of a new-form table is a row with any of its new-form cells
  (Threat, Story, Read, Title) filled. A row with all four empty is an old
  row, written before those columns existed (template, New columns on an
  old table), and is never failed. Position does not decide: the table is
  ordered by Date, the source's own date, not by Read, so a new row about
  an older-dated source sits below old rows. A new row needs a Title and an
  ISO Read date (a day such as 2026-12-14), and a Threat on a Signal or
  Event row.
  Known limit: a new row written with all four new cells empty looks old
  and is not failed here; the run's own write check owns that case. A corporate event row (Funding, Acquisition, Partnership,
  Integration, Senior hire, Ownership change, Positioning) keeps an empty
  Threat: the contract and the template say no run scores it.
- **A new-form item** is a `###` heading followed by at least one part line
  `- [Part]: value` with a part the template's item table names. An item with
  no part line is old and never failed. A new-form Reality check item needs
  a title ending with "?", a body (what we found), Verdict, Origin,
  Certainty, Sources, Read and Dated.
- **Dated forms**: an ISO date (`2026-10-19`), a month (`2026-10`) or the word
  `undated`. The contract does not state them on main (it says "Dates are
  ISO"; the template allows a month and undated), so the build writes them
  into docs/data-contract.md.
- **A new edition** is a `.md` file in any `outputs/` folder whose file name
  starts with a date on or after 2026-12-10 (version 2.9.1, the day editions
  stopped signing their text, CHANGELOG). An older edition is old form and
  never failed. The build writes this boundary into the contract.
- **Banned in new content only**: "Prepared by", a signature line
  `<name> x Claude`, the level word "Medium", checked in a new edition and
  in a profile's new content: its new-form items (from the `###` heading to
  the next heading) and its new Signal history rows. Old lines of a profile
  (a "Last scan: ... <name> x Claude" footer, old prose, a line outside any
  new item) are never checked, even once the profile is new-form: the
  template widens an old table at its next change, and a run must not then
  stop on a line it did not write. The words are
  read from the file that owns them, rules/language-guidelines.md or
  docs/data-contract.md (language-guidelines does not ban Medium as a level
  on main; the build adds it). Tier keeps today's RENAME line and exit 0.
  A signature line is a line that is only `<name> x Claude` (emphasis and a
  trailing ` · <date>` allowed), or the old `Last scan: ... · <name> x
  Claude` form; " x Claude" inside a sentence ("the Sorrel x Claude
  connector shipped") is not one and passes.
- **Main's script** for C5 is a copy taken while writing these tests, at main
  6f26745: `fixtures/main/check-data.py` with its contract
  `fixtures/main/data-contract.txt` (kept as .txt so the repo's reference
  check does not read it). Problem lines compared: MISSHAPED, MISSING, STOP,
  RENAME and the `- ` detail lines, in order; OK, OLD FORM, NOT YET and
  Result lines are not compared.
- **No published mode.** After the second build review the owner of this
  lane dropped `check-pages --published` from the ticket: stored pages mark
  every edition view hidden, and pages published before this version keep
  the old kit, which a run may not change (operating-rules section 11, one
  insertion only). The reader-side protection stays: the page's own script
  hides or unlinks what has no address yet. check-pages' default mode must
  behave exactly as on main (C6 compares it with main's script, copied at
  ae3de73 as `fixtures/main/check-pages.py.txt`); no test requires or
  forbids a `--published` flag, and no test runs one (test_C8.py's former
  part 6 is removed).
- **Content links (C6)**, read statically from `templates/page-kit/kit.js`
  with test_C8.py's own reader: a step that runs at open selects links,
  reads the href as written, turns a link whose href holds a `[... page
  address]` placeholder (any case, with or without an anchor) into plain
  text that keeps its words (replaceWith, replaceChild, createTextNode,
  outerHTML, insertAdjacentText/HTML, or removeAttribute('href')), and no
  test of the step matches a real address (`https://...`, `#...`).
  `fixtures/pages/content-links.html` (a run's weekly page, invented) is
  read with the kit inlined: the step's selectors reach every placeholder
  link in the content and leave the real ones alone.
- **Hidden at open (C8)**, read statically from `templates/page-kit/kit.js`,
  as the page-design-system and output-page-run-data tests read it. A step
  is a top-level statement; it runs at open unless its code sits inside an
  addEventListener callback for an event other than DOMContentLoaded, load,
  pageshow or readystatechange (a top-level function counts when a step
  that runs at open calls it or passes it to one of those events). The
  header step names `.hdr`, reads the href as written (getAttribute('href')
  or an `[href*=...]`-style selector, not the resolved href property),
  hides (hidden, display none, visibility hidden, remove()) and holds a test
  (regular expression, RegExp, includes, indexOf, startsWith, endsWith or an
  attribute selector) matching every `[... page address]` form, in any case,
  and no real address (https addresses, `#`, `#week-...`). The Copy link step names
  `data-act="link"`, reads data-address and does the same. When a step hides
  with the hidden attribute, the styles must let it work: a `[hidden]` rule
  with display none that beats the kit's display rules on `.hdr` elements
  (`.hdr .acts>span{display:grid}` would show a hidden Copy link). Every
  example page carries data-address (a placeholder or an https address), so
  the step has an address to read; without one, Copy link copies the
  viewer's location, which the adapter says is not the page's address.

- C1: In a profile whose Signal history table is in the new form, scripts/check-data.py prints a TO FIX line, naming the profile, the row and the fix, for every new row with an empty Title, Read or Threat cell (Threat on Signal and Event rows); the store is not misshaped and the exit code stays 0.
- C2: check-data.py prints a TO FIX line for every new-form Reality check item that lacks any of: the question ending with "?", what we found, the Verdict, Origin, Certainty, Sources, Read date or Dated; exit 0, not misshaped.
- C3: check-data.py prints a TO FIX line for a new-form item whose Dated value is not a day, a month or undated, and the data contract states these forms; exit 0, not misshaped.
- C4: check-data.py prints a TO FIX line for new editions and new-form profiles holding "Prepared by", a "<name> x Claude" signature line or the level word "Medium", reading the banned words from the file that owns them; exit 0, not misshaped; Tier keeps today's reporting.
- C5: Old-form content is never failed by the new checks: on an old-form profile and old editions, check-data.py exits with the same code and the same problem lines as main's script.
- C6: templates/page-kit/kit.js, when the page opens, turns every link in the content (outside .hdr) whose href holds a "[... page address]" placeholder, in any case, into plain text that keeps its words, so a reader never meets a dead link; links with real addresses ("https://...", "#...") are untouched. scripts/check-pages.py's default mode behaves exactly as on main.
- C7: the data contract or operating-rules names the new data checks and the TO FIX lines; the weekly and monthly skills put each TO FIX line in the improvement matrix at the end of the run (M15), never as a stop; the Never stored table's "Write instead" cells hold one idea per sentence ("Medium is never a level. Write Moderate.").
- C8: On a page built from the page kit, a header link whose href holds a "[... page address]" placeholder is not shown, and Copy link is not shown while data-address holds a placeholder, through the page's own script at open (templates/page-kit/kit.js), with no over-hiding once every address is written.
- C9: every TO FIX line check-data prints is in plain words: a full stop at the end, no "ISO", no semicolon joining two sentences, no second idea glued on after a comma, a fix named, the profile or edition named, and no line printed twice.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | fixtures/data/new-profile.md (new-form table: a full Signal row, an Acquisition row with no Threat, two old rows with empty Threat, Story, Read and Title) exits 0 with no TO FIX line; with a complete older-dated new row 2026-08-20 added below the old rows it exits 0, no TO FIX line, and no line names an old row. One planted row at the top of the table per data folder: empty Read (2026-12-10), empty Title (2026-12-11), empty Threat on a Signal row (2026-12-09) and on an Event row (2026-12-07); each exits 0 with no MISSHAPED, MISSING or STOP line and a TO FIX line holding sorrel, the row's date and the column's name. The 2026-08-20 row below the old rows with an empty Threat: the same, no old row named. fixtures/data/upgraded-profile.md (old table widened, Grade kept) with its only new row 2026-12-03 lacking Read: exit 0, not misshaped, a TO FIX line naming claimwise, the row and Read, no old row named. fixtures/data/working-record-profile.md (the table as `### 📒 Signal history` inside the Working record, widened, Grade kept) exits 0 with no TO FIX line with its complete new row 2026-12-03; with that row's Read emptied: exit 0, not misshaped, a TO FIX line naming claimwise, 2026-12-03 and Read, no old row named. |
| C2 | test_C2.py | The fixture (one complete Reality check item, one old prose item) exits 0 with no TO FIX line. Eight planted items, each lacking one of title "?", body, Verdict, Origin, Certainty, Sources, Read, Dated: exit 0, no MISSHAPED, MISSING or STOP line, and per item a TO FIX line holding sorrel, its title and the missing part ("?" or question; body or found; else the part's name). |
| C3 | test_C3.py | docs/data-contract.md has a line holding Dated, undated and a month form. The fixture, with Dated 2026-12-08, 2026-11 and undated, exits 0 with no TO FIX line. Five planted Reality check items dated October 2026, 2026/10/19, 19 Oct 2026, Q4 2026, "page modified 2026-10-01": exit 0, not misshaped, a TO FIX line per item holding sorrel, its title and Dated. |
| C4 | test_C4.py | The new-form profile and the new edition (outputs/weekly/2026-12-14-weekly-3.md) exit 0 with no TO FIX line; the profile with Tier keys exits 0 with a RENAME line naming Tier; the profile with the words in old lines only (a "Last scan: ... x Claude" footer, a Prepared by line under What they are, Medium 3/5 in the old prose item) exits 0 naming no word on a MISSHAPED, detail or TO FIX line; "The Sorrel x Claude connector shipped the same week." in the new item body and the edition body, and a complete new row "They shipped the Sorrel x Claude connector", exit 0 naming no signature. Eight planted faults, each exit 0, no MISSHAPED, MISSING or STOP line, and a TO FIX line naming the file and the fault: edition with Prepared by, edition with Medium 3/5, flash edition 2026-12-11 with a signature line, the weekly edition ending "*Last scan: December 14, 2026 · Tamsin Vell x Claude*"; in the profile's new What changed item a signature line, Threat: Medium 3/5, a Prepared by line; a new Signal history row with Medium 3/5 as Threat. language-guidelines or the contract bans Medium and names Prepared by. In a temp copy of the repo with "Prepared by" and "Medium" swapped for "Readied by" and "Middling" in every .md file, the copy's script exits 0 with no TO FIX line naming the old words on an edition holding them, and exits 0 with a TO FIX line naming each new word. |
| C5 | test_C5.py | Old-form folder: fixtures/data/old-profile.md (Tier keys, five-column table with Grade, prose Reality check item, Medium 3/5, signature line), old weekly 2026-11-23 and old flash 2026-11-20 (Prepared by, Medium, signature). Main's copied script exits 0 (precondition); the PR's script exits the same, prints the same problem lines, and prints no TO FIX line. The same folder with fixtures/data/upgraded-profile.md in place of the old profile (table widened as the template says, Grade kept, one complete new row 2026-12-03, "Last scan: ... Tamsin Vell x Claude" footer and Medium 3/5 kept) exits with the same code as before the upgrade, and no MISSHAPED, detail or TO FIX line names claimwise. Guard: adding the new-form profile with an empty-Read new row exits 0 (changed with the TO FIX behaviour) with a TO FIX line naming sorrel, 2026-12-10 and Read, and no MISSHAPED, detail or TO FIX line names the old files. |
| C6 | test_C6.py | kit.js has a step that runs at open, selects links, reads the raw href, turns a placeholder link into plain text keeping its words, with a test matching every placeholder form in any case and with an anchor ("[Profiles Page Address]#inkhaus", "[STORIES PAGE ADDRESS]#evidence-vaults") and no real address. On fixtures/pages/content-links.html with the kit inlined, its selectors reach the item, table row, story and previous-digest placeholder links, and no test of the step matches "#three-things-to-remember", an https profiles address with #sorrel or the source link. check-pages.py and main's copy (fixtures/main/check-pages.py.txt, ae3de73) give the same exit code and output on: no argument (docs/), every fixtures/pages page, content-links and run-shape with the kit inlined, a run-shape page with a bare "High 4" (R4 fault), two pages at once, and --view week-2026-12-14. |
| C7 | test_C7.py | A line of docs/data-contract.md or rules/operating-rules.md holds check-data and three of: Signal history, Threat, Origin, Certainty, Dated, Prepared by, signature, Medium; a line of either names TO FIX. skills/weekly-digest/SKILL.md and skills/monthly-reality-check/SKILL.md each have a line holding TO FIX, improvement and matrix. Every "Write instead" cell of the Never stored table in rules/language-guidelines.md ends with a full stop, holds no semicolon, glues no idea on after a comma (", write"), and starts each sentence with a capital; the Medium row says "Write Moderate". |
| C8 | test_C8.py | kit.js has a header step and a Copy link step that run at open, hide, and test the raw href or data-address with a test matching every placeholder form in any case ("[Profiles Page Address]", "[STORIES PAGE ADDRESS]") and no real address; a hidden-attribute hide is backed by a winning `[hidden]{display:none}` rule in kit.css and each page's styles. Every docs/examples/*-page.html carries kit.js as it is (no other script unhides), has no inline display, visibility or on* in .hdr, has a Copy link control and a data-address; with every placeholder replaced, nothing in .hdr is marked hidden and no step test matches a header href or the data-address. (The `--published` run is no longer part of C8; the published-hidden fixtures stay in fixtures/pages for C6's default-mode comparison.) |
| C9 | test_C9.py | One data folder holds every kind of new-content fault: in sorrel, new rows lacking Read (2026-12-10), Title (2026-12-11) and Threat (2026-12-09), a new row with Medium 3/5 (2026-12-05), items lacking Verdict and Sources, Dated "last autumn" and "October 2026", a Prepared by line and a signature line in the new item; the weekly edition 2026-12-14-weekly-3 with Prepared by, Medium 3/5 and a Last scan signature. Exit 0, not misshaped; each planted row date and item title is on a TO FIX line naming sorrel (the Medium row by its date or its line number), the edition is named; every TO FIX line names sorrel or the edition, ends with a full stop, holds no ISO, no semicolon and no ", write"-style glued idea outside quotes, names a fix (Write, Remove, Add, Use, must and the like), and none is printed twice. |

## Correction 2026-12-20: Talk or Implement on every row

The ticket every-row-talk-implement makes Talk or Implement required on every
Signal history row, corporate events included: a new row with an empty
Talk/Implement cell is a TO FIX line, and an old row with one is listed on a
`TO GRADE` line (upkeep: exit code unchanged, never MISSHAPED). Two things
here encoded the old rule and are corrected, without changing what is
protected:
- fixtures/data/new-profile.md has a new Acquisition row 2026-12-02 (Read and
  Title filled) with an empty Talk/Implement cell, used as clean by C1 to C4.
  Those four tests now grade it `🔧 Implement` in memory (clean_profile, the
  Threat stays empty, so the "a corporate event keeps an empty Threat" case is
  kept). The fixture file itself is left as it is, so C5 to C9 and the
  fixtures stay byte-identical to main and still count as unchanged for the
  tests-PR gate.
- C1's "no line names an old row" (upgraded-profile.md, old Funding row
  2026-09-15 with no Talk or Implement) now allows a line that starts with
  TO GRADE. Any other line naming an old row (TO FIX, MISSHAPED, MISSING,
  STOP, a detail line) still fails. C1 does not require the TO GRADE line:
  the ticket's own tests (every-row-talk-implement) own that.
Run with these tests: C1 to C9 pass on main ede2929 and on the build
build/every-row-talk-implement.

## Result on main (9acfe8a), after the TO FIX change

Run on main 9acfe8a after C1 to C5, C7 were rewritten for TO FIX lines and
C9 was added. Every test fails.

| Test | Result | Why |
|---|---|---|
| test_C1.py | FAIL | No TO FIX line exists. The empty Title row is a MISSHAPED detail line with exit 1; the other planted rows pass silently. |
| test_C2.py | FAIL | Missing parts are MISSHAPED detail lines with exit 1 (some not reported at all), never TO FIX lines. |
| test_C3.py | FAIL | The contract states no Dated forms; bad Dated values pass, no TO FIX line. |
| test_C4.py | FAIL | No edition, new item or new row is checked for the words; no owning file bans Medium. |
| test_C5.py | FAIL | The comparison and the upgrade pass; the guard finds no TO FIX line for the empty-Read row. |
| test_C6.py | FAIL | Unchanged: kit.js turns no placeholder content link into text. |
| test_C7.py | FAIL | No doc line names the data checks or TO FIX; neither skill names TO FIX with the improvement matrix; the Medium cell reads "Medium is never a level, write Moderate" (no full stop, two ideas glued). |
| test_C8.py | FAIL | Unchanged: no step hides placeholder header links or Copy link at open. |
| test_C9.py | FAIL | Every fault is a MISSHAPED detail line with exit 1; no TO FIX line. |

## Result on the build branch stored-content-checks (7ddf422), before the TO FIX change

Run on the build's head 7ddf422 (merged with main, release 2.18.0), which
predates the lane owner's TO FIX change.

| Test | Result | Why |
|---|---|---|
| test_C1.py | FAIL | Every planted row is a `- sorrel.md (Signal history ...: a new row needs an ISO Read date)` detail line under MISSHAPED Competitor Profiles, exit 1. No TO FIX line. The clean cases pass. |
| test_C2.py | FAIL | Every missing part is reported, but as MISSHAPED detail lines with exit 1. |
| test_C3.py | FAIL | Every bad Dated value is reported, but as MISSHAPED detail lines with exit 1; the contract line passes. |
| test_C4.py | FAIL | Every planted word is reported, but as MISSHAPED detail lines with exit 1 (Weekly digest, Flash report, Competitor Profiles). The clean, Tier, old-lines and in-sentence cases pass. |
| test_C5.py | FAIL | The comparison and the upgrade pass; the guard exits 1 with no TO FIX line. |
| test_C6.py | PASS | |
| test_C7.py | FAIL | The data-checks doc line passes. No doc line names TO FIX; neither skill names TO FIX with the improvement matrix; the Medium Write instead cell is "Medium is never a level, write Moderate". |
| test_C8.py | PASS | |
| test_C9.py | FAIL | Exit 1, MISSHAPED, no TO FIX line. Its detail lines also say "ISO" ("needs an ISO Read date", "is not an ISO date, a month or undated") and join with a semicolon ("on line 3; Nothing. ..."). |

Positive paths checked once with a throwaway wrapper around the build's
script (not committed) that printed its detail lines as `TO FIX` lines and
exited 0: C1 to C5 passed, C9 failed only on the glued
"Medium is never a level, write Moderate" cell text, as it should.

## Result on main (ae3de73), before the build (superseded: before the TO FIX change)

Every test was run again on main ae3de73 after the published mode was
dropped (C1, C4, C6, C7 rewritten, C8's part 6 removed); all fail.

| Test | Result | Why |
|---|---|---|
| test_C1.py | FAIL | Rows 2026-12-10 (no Read), 2026-12-09 and 2026-12-07 (no Threat), the older-dated row 2026-08-20 with no Threat, the widened table's row 2026-12-03 with no Read, and the `### 📒 Signal history` row 2026-12-03 with no Read pass silently, exit 0. The empty Title row is already reported; the clean cases pass. |
| test_C2.py | FAIL | Items lacking Origin, Certainty, Sources or Dated are not reported; the item lacking Read is counted as old. Title "?", body and Verdict are already reported. |
| test_C3.py | FAIL | The contract states no Dated forms; every bad Dated value passes, exit 0. |
| test_C4.py | FAIL | No edition, new item or new row is checked for Prepared by, a signature or Medium (all eight exit 0); no owning file bans Medium; the swap finds nothing. The clean, in-sentence "x Claude", old-lines and Tier cases pass. |
| test_C5.py | FAIL | The comparison and the upgraded profile pass (main against itself); the guard fails: the empty-Read new row is not reported. |
| test_C6.py | FAIL | kit.js has no step turning placeholder content links into text at open. The default-mode comparison passes (main against itself). |
| test_C7.py | FAIL | The data-checks doc line does not exist. |
| test_C8.py | FAIL | kit.js has no step hiding placeholder header links or Copy link at open; the profiles and stories pages carry no data-address. Run again after part 6 was removed: still FAIL. |

## Result on the build branch stored-content-checks (5623790) (superseded: before the TO FIX change)

| Test | Result | Why |
|---|---|---|
| test_C1.py | FAIL | A `### 📒 Signal history` table is not read: its new row 2026-12-03 with no Read passes, exit 0. Every `##` table case passes. |
| test_C2.py | PASS | |
| test_C3.py | PASS | |
| test_C4.py | FAIL | The signature rule matches " x Claude" anywhere: "The Sorrel x Claude connector shipped the same week." in a new item and "They shipped the Sorrel x Claude connector" in a new row are failed as signature lines, exit 1. The planted faults, the Last scan form included, are reported. |
| test_C5.py | PASS | |
| test_C6.py | FAIL | kit.js hides only .hdr links and the sharing actions; no step turns content links holding a placeholder into text. Default mode matches main on every case. |
| test_C7.py | PASS | |
| test_C8.py | PASS | Run again after part 6 (the `check-pages --published` run) was removed on the lane owner's word: PASS. It no longer depends on the flag, so the build may drop it. |
