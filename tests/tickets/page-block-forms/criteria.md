# page-block-forms: Every page block has one stored form and one way to draw it

Written by the test writer from the ticket's brief and criteria only, before
the build. Five page blocks get one stored form and one drawn form from
existing kit components (flash What users actually say, monthly Stories that
built, monthly Who owns whom, profile Bets reading, monthly Theme Watch), and
five system rules become written and checked. Run a test as
`python3 -I -B tests/tickets/page-block-forms/test_Cn.py <pr_root>` (exit 0
pass, 1 fail). harness.py is shared code, not a test. Standard library only,
no network, no browser. The tests read files in <pr_root>; C7 writes its
planted page copies to a temp folder outside <pr_root> and removes them.
C6_faults reads its pages from `fixtures/check-pages/` beside the tests (the
test folder's own copy, not <pr_root>'s), so a build cannot change what it
judges. Every name in the fixtures is invented (Groundline world).

Reading chosen (the interface contract the tests are written against):
- **New example pages**, fully fictional Groundline data:
  `docs/examples/groundline-flash-page.html` with its stored source
  `docs/examples/groundline-flash-report.md`, and
  `docs/examples/groundline-monthly-page.html` with
  `docs/examples/groundline-monthly-review.md`. The monthly holds Stories that
  built, Who owns whom (at least one change) and Theme Watch (at least one
  active theme with a score, at least one quiet theme). The flash holds What
  users actually say with at least one quote. At least one profile view of
  `docs/examples/groundline-profiles-page.html` carries a Bets reading, its
  stored source being `docs/examples/groundline-profiles/<view key>.md`.
- **Views.** A view is an element with `data-view`. The edition view of the
  flash or monthly page is its outermost view without `data-default` (when
  there are several, the one whose `data-kind` or key starts with flash or
  month). Profile views are the views of the profiles page without
  `data-default`.
- **Blocks.** A block title is an element of class eyebrow or lab, or a
  summary, h2 or h3, not inside an item (article or class `it`), a callout
  (`.fu`), a table, a tooltip (`.pop`), the rail, the header, a back link or
  the footer. A block is what follows its title in document order up to the
  next block title. So a block may sit in its own section, under a label, or
  inside the Working record toggle.
- **Stored parts** are matched loosely: words compared in lower case with
  markdown marks, quotes and punctuation dropped; a date compared only as
  "holds a date". A stored part is a `##` section or a bold line standing
  alone, up to the next heading or divider.
- **Parity** is run as the contract names it, from <pr_root>:
  `python3 -I -B skills/weekly-digest/digest_check.py parity <stored.md>
  --rendered <page.html> --view <key>`; a pass is exit 0 with a PASS line.
  Parity on Claude pages also needs the open ticket claude-page-parity; C7
  only asserts the outcome.
- **The page check** is `scripts/check-pages.py <page.html> ...`: exit 0 when
  every page holds R1 to R4, 1 otherwise, one line per fault starting with
  FAIL and naming the rule (R1..R4); with no argument it checks every .html
  under docs/. scripts/run-checks.py names it.
- **The rules, as this test reads them** (harness.rule_faults, used on every
  example page besides the builder's script): R1, the element just before a
  table (a p.sub skipped; through a wrapper the table opens) is never class
  lab. R2, every th, summary, eyebrow or label whose text starts with Story
  or Stories (header, rail, back link, footer, legend, tooltips left out)
  holds `#i-story`. R3, the first cell of each body row of a table of class
  cmp, sty, cis2 or hub (or whose first column title is Competitor, Story or
  Company) holds a `.cn`, as does a watch list row's name. R4, in every meta
  line the parts run Talk or Implement, then the threat, then the rest; and
  every level in the page text reads "<Level> threat <n>" (no bare "High
  threat", no "High 4" or "High 4/5", no Medium, no cell or span holding only
  High, Moderate or Low). Counts are not levels: the H2 edition rows (`.rk`),
  the L7 threat summary (`.risk`), the rail key and tooltip headers (`.pop
  small`, "November 2026 · 2 High threat") are left out of R4.
- **R5** is a method rule: a line of rules/analysis-rules.md or
  templates/monthly-review-template.md names Talk, Implement, signals that
  agree and mixed ones.
- **Theme Watch stored rows.** In the first table of the monthly review whose
  first column title holds Theme: a gap row has a cell opening with a gap
  word; a quiet row's Activity cell opens with "Nothing"; any other row is
  active and stores its score ("n/5", "threat n" or "<Level> n") and, when
  its signals agree, Talk or Implement; "New signal" replaces "No earlier
  edition".

- C1: Flash What users actually say: per competitor one item (I1) with title, our summary, optionally one reviewer sentence as a quote (T5) with a grey line saying where it was said, then the source line; the stored form keeps the quote and where-said as parts of the item; no verbatim sentence, no quote.
- C2: Monthly Stories that built is drawn as the stories table (L3, `table.tb.sty`) whose Story column title carries the story icon; under each story name the latest step, then "N competitors" with a tooltip of their names; then Signals (the step count) and Status. No date under the name, no Competitors column.
- C3: Monthly Who owns whom is drawn as compact rows (L2, `table.tb.cmp`): company name `.cn`, status word (New owner, Bought, Renamed), grey note with the date; nothing changed is one grey line (C6).
- C4: Profile Bets reading is one item whose tags sit in its meta line, with What it means for us drawn as the What's for us callout (C1, `.fu`) with its own label.
- C5: Monthly Theme Watch is one item per active theme (title the theme, meta line Talk or Implement if the row has it, then "<Level> threat <n>", then "New signal" when new, the reading as body, "Activity this cycle" as an L6 facts row); quiet themes share one grey line; a theme not read gets the gap line; the stored table says "New signal" (not "No earlier edition") and every row stores its threat score and its Talk or Implement.
- C6: The five system rules (R1 table titles as eyebrows, R2 the story icon on every block listing stories, R3 a competitor name standing alone is `.cn`, R4 meta order and "<Level> threat <n>" never mixed, R5 grouped signals take Talk or Implement only when all agree) hold on every example page, are written in docs/design-system.md, and an automatic check fails a page that breaks any of them.
- C7: The page check (digest_check.py parity) passes on example pages drawn in the new forms and fails a page that drops or changes these blocks.
- C8: A live monthly and flash run on the real test dataset writes these blocks in the new forms. [kit]

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | In the flash page's edition view, the What users actually say block holds items, each with a title and a source line. Every blockquote.q sits inside an item, at least one exists, at most one per item, after the title; the next element is p.qn holding a date; the source line comes after it; no p.qn without a quote. The stored section of groundline-flash-report.md holds each item title, and each quote and where-said line (date left out) inside that item's span. templates/flash-report-template.md has a paragraph on What users actually say naming the quote, where, and no quote without a verbatim sentence. |
| C2 | test_C2.py | The monthly page's Stories that built block holds `table.tb.sty`; first column title Story with `#i-story`; Signals and Status columns; no Competitors column. Each row: story name `.cn`, a latest step, then "N competitors" whose tooltip names exactly N; no date in the first cell outside the tooltip; Signals a number stored with the story name in the stored Stories that built part; Status not empty. The monthly template's Stories that built paragraph names the latest step and competitors. |
| C3 | test_C3.py | The Who owns whom block holds `table.tb.cmp` with at least one row of three cells: `.cn` name, status exactly New owner, Bought or Renamed, a grey (class g) note with a date; each name in the stored Who owns whom part. The monthly template's Who owns whom paragraph names the three status words and the grey line. |
| C4 | test_C4.py | At least one profile view has a Bets reading block holding exactly one item with a title, a meta line of at least two parts (the tags), and after it a `.fu` callout labelled "What it means for us" with text. groundline-profiles/<key>.md has a Bets reading section storing that label, the title and each tag. The profile template's Bets reading paragraph names What it means for us and the meta line. |
| C5 | test_C5.py | The stored Theme Watch table has an active and a quiet row, every active row stores a score. The Theme Watch block holds one item per active row (title the theme); each meta line is exactly [Talk or Implement if stored] + "<band> threat <stored n>" + ["New signal" if stored]; a body paragraph; `dl.facts` with "Activity this cycle" and a value. One grey line outside the items names every quiet theme; a gap row's theme is on an alert grey line. The monthly template says New signal, not No earlier edition, and its Theme Watch sections name the score and Talk or Implement. |
| C6 | test_C6_doc.py | docs/design-system.md writes R1 to R5 (keywords per rule on one line each, see the test); its block map rows name Flash What users say I1 and T5, Monthly Stories that built L3, Who owns whom L2 (not I1), Profile Bets reading I1 and C1, Monthly Theme Watch I1, L6 and C6 (not L5); R5 is stated in rules/analysis-rules.md or the monthly template; scripts/run-checks.py names check-pages.py. |
| C6 | test_C6_pages.py | Every .html under docs/, the new flash and monthly pages included, has no fault by this test's own reading of R1 to R4; `scripts/check-pages.py <page>` exits 0 on each, and with no argument exits 0, with no FAIL line. On main the digest page titles Other competitors with p.lab, the stories and profiles pages' Story columns and Stories sections lack the icon, and two Decided callouts write "High 4" and "Low 2 to High 5". |
| C6 | test_C6_faults.py | Fixtures `fixtures/check-pages/`: clean.html (holds every rule) exits 0 with no FAIL line; each fault file exits 1 and prints a FAIL line naming its rule: r1-table-title-label, r2-story-column-no-icon, r2-stories-title-no-icon, r3-compact-row-bare-name, r3-story-cell-bare-name, r4-threat-before-talk, r4-new-signal-before-threat, r4-bare-high, r4-mixed-levels, r4-level-without-threat-word; clean plus a fault file together exit 1. Precondition: this test's own reading agrees with each fixture. |
| C7 | test_C7.py | Parity passes on unmodified copies of the flash, monthly and Bets reading profile pairs. Then it fails on each planted copy: flash, first quote removed, its last word changed, its where-said line removed; monthly, first Stories that built row removed, a Competitors column added, a date added under a story name, first Who owns whom row removed, its status word changed, first Theme Watch item removed, its score changed, the quiet grey line removed; profile, the Bets reading item removed, a sentence added to What it means for us. |
| C8 | none, [kit] | Needs a live run on the real test dataset; left to the test kit. |
