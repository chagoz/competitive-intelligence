Ticket: Stories page counts and wording match its stored stories

# stories-counts-match: Stories page counts and wording match its stored stories

Written by the test writer from the ticket's brief and criteria only, before
the build. A reader of the Stories page sees the same number of signals in a
story's count, its strip and its list, in reader words, and new editions
write dates one way only.

Cause found: a story's signal count on the Stories page comes from the step
count on its `Story: [name]` rows in the Evidence Registry (Notes "Steps N,
first [date]"), while its strip and signal list come from the Signal history
rows on each competitor's profile whose Story cell carries the name
(templates/story-template.md, "What the Stories page draws from it").
Nothing checked that the rows cover the steps: a story said "8 signals" and
showed none, and the run wrote a system sentence on the page. The two need
not be equal: several rows about one happening keep the same story name and
count as one step (rules/analysis-rules.md §2.10, "One happening is one
step"; skills/weekly-digest/SKILL.md Step 7), so correct data can hold more
named rows than steps. The fault is fewer named rows than steps: the story
claims steps the page cannot show. Separately, older editions wrote dates
month first; the template writes the day first, unchecked.

Run a test as `python3 -I -B tests/tickets/stories-counts-match/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network, no browser. Every script a test runs is
<pr_root>'s own copy, started as `python3 -I -B` with <pr_root> as the
working folder. The tests write only to a temp folder outside <pr_root>,
removed after. Data folders are built by harness.py in that temp folder,
never copied from <pr_root>; the only <pr_root> files copied are the three
example pages C2 names, at test time. Every name is invented (Groundline
world, docs/examples/).

Reading chosen (the interface contract the tests are written against):
- **check-data.py.** `python3 scripts/check-data.py <data folder>
  [configuration.md] [--contract <data-contract.md>]`, run with
  `--contract <pr_root>/docs/data-contract.md`. A data folder holds every
  file store with its header row, the five outputs folders and `stories/`.
- **Counts (C1).** For each `Story: [name]` row in evidence-registry.csv
  (Source type `System check`, Notes "Steps N, first [date]"), let R be the
  number of Signal history rows on `profiles/<company id>.md` whose Story
  cell is exactly the name, plus such rows in
  `archive/profiles/<company id>.md` (as scripts/archive-data.py writes it)
  when that file exists. A table with no Story column counts 0. The Company
  cell is matched to the profile file name case-insensitively. When R < N,
  the output holds one line whose state word is `TO LINK` (at the start of
  the line, or of a detail line `- TO LINK ...`), naming the story, the
  company id, N and R (each number standing alone, not inside a date). This
  is not a stop: the Stories store line (`<STATE> Stories: ...`) is not
  `MISSHAPED` because of it and, the folder being otherwise well shaped, the
  exit code is 0. When R >= N, no TO LINK line names that story and company,
  Stories reads OK and the exit code is 0. A `Story:` row for a company with
  no profile file is not judged by this rule.
- **Never on a page (C2).** `rules/language-guidelines.md` gets a table under
  a heading `### Never on a page`, in the row shape of `### Never stored`
  (| `phrase` | kind | Write instead |), listing at least `Signal history
  row`, `Story cell` and `Evidence Registry`. `python3
  scripts/check-pages.py <page.html>` gets rule R8: the visible text of a
  page holds none of those phrases, matched case-insensitively as whole
  words. A failure prints a line naming R8 (at its start, or after check-pages'
  `FAIL <page>: ` prefix) that quotes the phrase, and the exit code is
  non-zero. The example Stories, digest and profiles pages in docs/examples/,
  unchanged, give no R8 line.
- **Month-first dates (C3).** The `### Never stored` table gets a row of
  kind `date` for the month-first date form. check-data.py prints a `TO FIX`
  line for a new edition (an `outputs/` file whose name starts with a date on
  or after the contract's new-editions date, read here from the contract as
  check-data's `new_editions_from` reads it) that writes a date such as
  "October 20, 2026"; the line holds the date found and the fix form "20
  October 2026". An edition older than that date keeps its words: no TO FIX
  line. "20 October 2026" gives no TO FIX line.
- Not asserted: the exact wording of the TO LINK line or of the R8 and TO FIX
  lines beyond what is named above, how a run links the missing rows, other
  month spellings or date forms, the live Stories page (C4), and the Stories
  page template's signal count (the rows it draws plus the moved rows it
  names, not Steps), which is template text.

- C1: check-data gives a TO LINK line, without stopping, for a story whose step count in the Evidence Registry is more than the Signal history rows (archived ones included) that carry its name, and none for a story whose rows cover its steps, more rows included.
- C2: check-pages fails a page whose visible text holds a phrase listed under Never on a page, and the example pages pass it.
- C3: check-data gives a TO FIX line for a new edition that writes a date month first, and none for an older edition or a day-first date.
- C4: The next real run's Stories page shows the same number of signals in each story's count, strip and list, in reader words. [kit]

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | Rows cover steps: inkhaus (new-form, nine columns) has three rows whose Story cell is "Label checks without asking suppliers", one whose cell is only "Label checks", one of another story and one with none, and Steps 3; labeltrust has a `Story:` row (Steps 2) and no profile: Stories reads OK, exit 0, no TO LINK line names the story with inkhaus or labeltrust. Fewer rows, new form: the same profile with Steps 5: one TO LINK line naming the story, inkhaus, 5 and 3; Stories not MISSHAPED; exit 0. Fewer rows, old form: claimwise with no Story column and Steps 8: one TO LINK line naming the story, claimwise, 8 and 0; Stories not MISSHAPED; exit 0. Company id case: the registry writes Inkhaus, the file is profiles/inkhaus.md, 3 rows and Steps 4: one TO LINK line naming the story, inkhaus, 4 and 3; Stories not MISSHAPED; exit 0. Archive: sorrel has two linked rows live and three in archive/profiles/sorrel.md (plus one of another story): Steps 5 passes (OK, exit 0, no TO LINK line); Steps 2 (five rows, several of one happening) passes the same way. |
| C2 | test_C2.py | language-guidelines.md has `### Never on a page` with rows for `Signal history row`, `Story cell` and `Evidence Registry`. A temp copy of docs/examples/groundline-stories-page.html with `<p>No Signal history row carries this story in its Story cell.</p>` added just inside its first story view gives an R8 line quoting "Signal history row" or "Story cell", exit non-zero; the same with "Its steps come from the evidence registry." (lower case) gives an R8 line quoting it, exit non-zero. Temp copies of the unchanged example Stories, digest and profiles pages give no R8 line. |
| C3 | test_C3.py | The `### Never stored` table has a row of kind `date`. One data folder per edition: a weekly edition named with the contract's new-editions date writing "October 20, 2026" gets a TO FIX line holding "October 20, 2026" and "20 October 2026"; an edition 35 days older writing the same gets no TO FIX line; a new edition 7 days later writing "20 October 2026" gets no TO FIX line. |
| C4 | none | Left to the real run ([kit]). |

## Result on main (d6594c7)

| Test | Result | Why |
|---|---|---|
| test_C1.py | FAIL | check-data does not compare a story's step count with its Signal history rows: the three fewer-rows folders (inkhaus Steps 5, claimwise Steps 8, Inkhaus Steps 4) print "OK Stories", exit 0 and give no TO LINK line. The folders whose rows cover their steps pass. |
| test_C2.py | FAIL | language-guidelines.md has no `### Never on a page`; check-pages has no R8 and passes the Stories page with the system sentence (exit 0). The unchanged examples give no R8 line. |
| test_C3.py | FAIL | The Never stored table has no `date` row; check-data prints no TO FIX line for "October 20, 2026" in a new edition. |

Positive paths checked once on a throwaway copy of main (not committed): C1
with a TO LINK detail line under the Stories line in check_stories (R < N,
company matched to the file name case aside, archive counted, not a stop)
passed; mutations of that copy (equality instead of R < N, the archive not
counted, the company matched case-sensitively, TO LINK making Stories
MISSHAPED, TO LINK making the exit code 1) each made test_C1.py fail. C2 and
C3 were checked earlier on a throwaway copy with a `date` kind in
word_faults, the two tables and an R8 rule in check-pages: both passed, and
mutations (R8 matched case-sensitively, the fix written month first) each
made the matching test fail.
