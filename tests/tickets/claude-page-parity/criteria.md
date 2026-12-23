# claude-page-parity: A run can publish to a Claude page and pass its page check

Written by the test writer from the ticket's brief and criteria only, before
the build. The problem: the run's parity check,
`python3 skills/weekly-digest/digest_check.py parity <stored source> --rendered <published page> --view <view key>`,
fails on every Claude page since the page design system. On those pages
section titles are eyebrows (`<p class="eyebrow">`), not headings, emoji are
not shown, and threat scores are drawn as words such as "High threat 4"
instead of "🔴 High 4/5". On main,
`python3 skills/weekly-digest/digest_check.py parity docs/examples/groundline-weekly-digest.md --rendered docs/examples/groundline-digest-page.html --view week-2026-11-30`
prints FAIL. The fix must make the check read a Claude page as the design
system draws it, while still catching a page that drops or changes content,
and what readers see must not change. The builder may fix the check, the
page, or both; the tests judge outcomes, not the approach.

Run a test as
`python3 -I -B tests/tickets/claude-page-parity/test_Cn.py <pr_root>`
(exit 0 pass, 1 fail). harness.py is shared code, not a test. Standard
library only, no network, no browser. The tests read files in <pr_root>;
C3, C6, C7 and C9 to C20 write their planted copies to a temp folder outside <pr_root> and
remove them. C9 to C20 read their stored source and page from `fixtures/`
beside the tests (the test folder's own copy, not <pr_root>'s), so a build
cannot change what they judge.

Reading chosen (the assumptions the tests make):
- **The parity check** is run exactly as the brief names it, from
  <pr_root>: `python3 -I -B skills/weekly-digest/digest_check.py parity
  <source> --rendered <page> --view <key>`. A pass is exit 0 with a PASS
  line; anything else is a fail.
- **A view** is the element carrying `data-view="<key>"`. The home view is
  the one carrying `data-default`. The profile views are the other views of
  `docs/examples/groundline-profiles-page.html`.
- **The stored Groundline profiles** are not in the repo yet; the build adds
  them as `docs/examples/groundline-profiles/<competitor identifier>.md`, one
  per profile view, named by the view's `data-view` key (inkhaus,
  claimwise, ...).
- **A planted change** edits the exact markup of one element of a copy of
  the page, located with html.parser (see test_C3.py for each case). A
  section is a `<section>` or an element with class `sec`; an item is an
  `<article>` or an element with class `it`; both are found by the text they
  hold, so a builder may change class names as long as the reader's text
  stays.
- **Visible text** (C4) is the stored page's text: script, style and svg
  content and comments dropped, every tag a word break, entities decoded,
  whitespace collapsed, hidden views kept, and any plugin version (`N.N.N`,
  with or without `v`) read as `vX`, so a version bump alone is not a
  content change. The fingerprints are the sha256 of that text, taken from
  main at the commit where these tests were written. A builder who moves
  reader words out of the stored page into the page's script changes this
  text and fails C4.
- **Reader text** (C6) is the words a reader reads in the content the
  stored source carries: an item's title (a lead pick, a signal such as This
  week in AI or Regulation watch, an opportunity, a pulse entry) and its body
  sentences, the watch list lines, and on a profile its Open questions lines
  and its quote. A planted text change edits only those words inside the
  markup of the element that holds them, found by the text it holds (an
  item as in C3, a title as the innermost element inside an item whose text
  is the title, a watch list row as the innermost element in the view holding
  the competitor's name and its line), so sections, items, scores and marks
  stay and only the words differ. Page chrome the source does not carry
  (rail links, section subtitles such as "What we do not know yet.", source
  and date lines, the Copy buttons) is not reader text here and is not
  planted. A lead pick title is changed in its item only; the rail keeps its
  copy, as a page that got one item wrong would.
- **Not planted in C6**, on purpose: What's for us and OKR lines, closing
  lines, the follow-up tracker line, the Other competitors rows and the
  profile facts list (their wording is formatted or merged by the page, such
  as a dropped emoji or a field label, so a single word test there would
  test a reading of the format the brief does not fix; a builder may cover
  them anyway); a changed Open questions line (only a dropped one is
  planted, as the criterion names; each stored profile that has Open
  questions holds a single line); and the profiles home view (it has no
  stored source).

- C1: The parity check passes on docs/examples/groundline-digest-page.html for view week-2026-11-30 against docs/examples/groundline-weekly-digest.md.
- C2: The parity check passes on docs/examples/groundline-profiles-page.html for each profile view against the stored profile it was built from: docs/examples/groundline-profiles/ exists and holds a file <view key>.md for every profile view on the page (every view other than the home, the one with data-default), and parity with --view <key> passes for each.
- C3: The parity check still fails a Claude page that drops a section, drops an item, or changes a threat score or a Talk/Implement mark, on the edition view of the example digest page and on a profile view of the example profiles page, while the unmodified copies of both pages pass.
- C4: What readers see on the three example pages (digest, profiles, stories) is unchanged by the build: the sha256 of each page's normalized visible text equals the fingerprint taken from main when these tests were written. A deliberate change to what the example pages say must come with a corrected test.
- C5: A live run on the real test dataset publishes an edition to a Claude page and the parity check passes on it. [kit]
- C6: The parity check also fails a Claude page whose reader text differs from the stored source: a dropped or changed sentence in an item's text, a dropped or changed item title (lead pick, signal, opportunity), a dropped opportunity, a dropped watch list line, a dropped Open questions line or a changed quote on a profile, on the edition view of the example digest page and on a profile view of the example profiles page, while the unmodified copies still pass.
- C7: The parity check fails a Claude page that adds reader text the stored source does not hold: an added sentence in an item's text, an added item (signal, opportunity or watch list line), an added Open questions line on a profile, on the edition view of the example digest page and on a profile view of the example profiles page, while the unmodified copies pass.
- C8: On the example profiles page, every profile point that stores a Dated part shows that date in its source line, linked source or not.
- C9: A monthly review drawn on a Claude page passes parity when its stored edition opens with the legend line in the form of language-guidelines.md Part 1 (`*🗣️ Talk (announced, not shipped) · 🔧 Implement (verified, shipped) · 🔴 High (4-5) · 🟡 Moderate (3) · ⚪ Low (1-2)*`): the page's side-rail key stands in for it, so the legend is not required as page text, while the opening's other sentences still are.
- C10: A monthly review drawn on a Claude page passes parity with its Working record drawn as `<details>` titled in `<summary>` (design-system.md I4 and reuse map; read-layer-adapters.md Toggle row), and the Working record's content is still compared as reader text: a dropped, changed or added sentence inside that toggle fails. An item's Details toggle (summary "Details") still holds only its source line's words: a sentence added there fails.
- C11: A flash report drawn on a Claude page passes parity with its conditional Regulation watch and What is hot elsewhere sections drawn as items (I1) and their grey lines as C6, and a dropped or added sentence, a changed title, a dropped or added item, or a dropped grey line in those sections fails.
- C12: A monthly review drawn on a Claude page passes parity with its Theme Watch matrix drawn as the L5 table (`table.tb.clm`, Heating with the up arrow) inside the Working record toggle and Who owns whom as a T4 label and a C6 grey line, and a dropped, changed or added row of the matrix, or a dropped or changed Who owns whom line, fails.
- C13: A competitor profile drawn on a Claude page passes parity with its Tracked Employees field drawn as an L6 facts row, and a dropped row, or a dropped, changed or added name in it, fails.
- C14: A quiet weekly digest drawn on a Claude page passes parity with every section that found nothing written as its grey line (This week in AI, Regulation watch with a gap line) and Competitor pulse holding only Other competitors, all Quiet, and a dropped, changed or added grey line or Other competitors row fails.
- C15: A competitor profile still in the old store form (not yet moved to the item shape: Tier fields, sections under their old names with stored subtitles, chip backticks, dates written "October 5, 2026", old four-column tables, old verdicts as quote blocks, raw `<aside>` callouts, and the Working record and Signal history below level 2) passes parity when drawn on a Claude page as the page kit draws it, with its Working record at either old heading level.
- C16: On an old-form profile drawn on a Claude page, the parity check still fails a page that drops, changes or adds a sentence (in a section, a callout or the positioning quote block), drops or changes a table row, changes an old verdict's mark or words, or changes a date.
- C17: On an old-form profile drawn on a Claude page, the parity check fails a page that shows Working record content: its Open questions, its Signal history (also inside a Working record toggle), its callouts or its previous changelog points.
- C18: The parity check fails the wrong pages a looser reading let pass, each for its own cause: on an old-form profile, a reader heading whose title only holds the words Signal history or Working record is still compared (the correct pair passes, and the page dropping that heading's item, its verdict and the two callouts after it fails); in a kit table, a changed header cell, a changed threat mark in a cell, or words shifted from one cell to another in a row fails; and a stored table the page leaves out fails even when its cells' words stand elsewhere on the page in order (the same table drawn as a table passes).
- C19: The parity check fails the wrong pages a second review found passing, each for its own cause: a kit table whose header row is not the stored one (kit header words in another arrangement, fewer header cells than the rows hold, or no header at all) fails; a row whose cells are split otherwise than the stored cells, every word kept in order (more cells, or fewer with a reading moved into another cell), fails; on an old-form profile, a reader heading whose title starts with the words Working record is still compared (the correct pair passes, and the page dropping that heading's item, its verdict and the two callouts after it fails); and a stored table with a header row and no body rows that the page leaves out fails.
- C20: The parity check fails a kit header or the L5 join on a table they do not belong to: a stored table drawn under another component's kit header (L1 or L4) instead of its stored header fails; the L5 header "What they say | Talk or Implement" and the L5 join (name or date and text in one first cell) over a stored table whose last column is not Talk or Implement fail; a table that is not L5 with its first stored cells joined into one page cell fails; while a flash vocabulary table whose last column is Talk or Implement, drawn as L5 under the kit header with its first cells joined, passes.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | Parity on `docs/examples/groundline-digest-page.html --view week-2026-11-30` against `docs/examples/groundline-weekly-digest.md` exits 0 with PASS. |
| C2 | test_C2.py | The profiles page has at least one profile view; `docs/examples/groundline-profiles/` exists; for each profile view key, `<key>.md` exists there and parity with `--view <key>` against it exits 0 with PASS. |
| C3 | test_C3.py | Baselines: an unmodified temp copy of the digest page passes for week-2026-11-30, and of the profiles page for inkhaus against `docs/examples/groundline-profiles/inkhaus.md`. Then each planted change makes parity fail: on the edition view, (1) the Regulation watch section removed, (2) the item "Claimwise shipped 12 national ECGT transpositions" removed, (3) the Cyclometric pulse item removed, (4) the first "High threat 5" changed to "High threat 3", (5) the first "Low threat 2" changed to "Low threat 1", (6) the first Talk mark swapped for Implement (label, icon references, classes and emoji inside the element whose own text is the mark), (7) the first Implement mark swapped for Talk; on profile view inkhaus, (8) the What they actually do section removed, (9) the first "High threat 5" inside a section (not the header) changed to "High threat 3". |
| C4 | test_C4.py | Precondition: C1's parity run passes (see below). Then the sha256 of each example page's visible text (digest, profiles, stories) equals the fingerprint stored in the test; the profiles page may also match it once the dates C8 adds on unlinked-source lines are removed and the approved page-block-forms changes are undone (the claimwise Bets reading section and its rail link removed, two decision titles mapped back; see the corrections below); on each page the header's removed Download PDF and share menu labels are mapped back around its one Copy link (header-claude-menu correction, 15 Dec 2026); on the digest and profiles pages the Cyclometric corporate event's approved Talk mark and wording are mapped back to the old text (every-row-talk-implement correction). |
| C5 | none, [kit] | Needs a live run on the real test dataset; left to the test kit. |
| C6 | test_C6.py | Baselines as in C3 (unmodified copies pass for week-2026-11-30 and for inkhaus). Then each planted text change makes parity fail: on the edition view, (1) "battleground" changed to "sideshow" in lead pick 2's body, (2) the sentence "It places claim checking at the point of creation, not after review." dropped from lead pick 1, (3) the sentence "No other regulation changed on paper this window." dropped from the Regulation watch signal, (4) "German" changed to "French" in the Sorrel pulse item's body, (5) lead pick 3's title changed ("still with no date" to "still with a date"), (6) the This week in AI signal's title changed ("announced" to "shipped"), (7) the Sales point opportunity's title changed ("lives" to "ends"), (8) the Content angle opportunity "Get ahead on national ECGT coverage" removed, (9) the Sorrel watch list row removed; on profile view inkhaus, (10) the Open questions line removed, (11) the quote "design that is ready to publish" changed to "... ready to print", (12) "review" changed to "legal" in the Claim Check announced item's body. |
| C7 | test_C7.py | Baselines as in C3. Then each planted addition (nothing dropped or changed; invented Groundline-style words added to a copy) makes parity fail: on the edition view, (1) "Pricing has not been announced." added to lead pick 1's body, (2) "It also opened a support desk in Munich." added to the Sorrel pulse item's body, (3) "A second role was posted in Austria." added to the Sorrel pulse bullet, (4) a new This week in AI signal "Claimwise added AI claim summaries on 26 November" (a copy of the existing signal's markup with new title and body), (5) a new opportunity "Publish a buyer's guide to evidence vaults" (copy of the Content angle one), (6) a new watch list row LabelTrust / "Whether retailers start building on the registry API." (copy of the Inkhaus row); on profile view inkhaus, (7) a new Open questions line "Whether Claim Check will be priced per seat or per claim.", (8) "A public beta is planned for the spring." added to the Claim Check announced item's body, (9) a new What changed item "Template library refreshed" (copy of Claim Check announced). |
| C8 | test_C8.py | For every profile view, every point of `docs/examples/groundline-profiles/<key>.md` holding `- Dated: YYYY-MM-DD` is located on the page by its text (section whose text starts with the stored section name; innermost element there holding the title, origin and first source name; its source line is the innermost element in it holding origin and source name), and the source line's text, tooltips included, shows that date in any reasonable form (25 Nov 2026, 25 November 2026, Nov 25, 2026, 2026-11-25, 25/11/2026), a "Read" date not counting. Fails today on sorrel's "Head of Legal Content role posted in Germany" (Sources: Sorrel careers page, no link, Dated: 2026-11-25). |
| C9 | test_C9.py | Fixtures beside the test: `fixtures/monthly-review-2026-11.md` (a stored monthly review in the Groundline world, opening with the Part 1 legend line) and `fixtures/monthly-page.html` (its page, one view `month-2026-11`, drawn as the page kit draws a monthly view, with no legend line). Precondition: the stored edition holds the legend line and the page's view text holds neither "announced, not shipped" nor "verified, shipped". Then, on temp copies: (1) the fixture pair passes parity `--view month-2026-11`; (2) the pair with the Working record cut from both sides passes, so the legend is judged alone; (3) the page copy with the lede sentence "Every direct competitor's release notes were read this run." dropped fails. |
| C10 | test_C10.py | Same fixtures. On the page the Working record is `<details class="dt"><summary>Working record, November 2026</summary>` with labels as `<p class="lab">`, sentences as `<p>` and the Theme Watch table; in the source a bold line, then bold labels ending in a backslash and their sentences. The first key learning carries an item Details toggle (`<summary>Details</summary>`) holding its source line. On temp copies: (1) the fixture pair passes; (2) the pair with the opening legend line removed from the source passes, so the Working record is judged alone. Then, source unchanged, each planted page change fails: (3) "One named Claimwise and its national coverage, the other gave no competitor." dropped from the Working record; (4) "Two deals were lost in November." changed to "Four deals ..."; (5) "A third deal is still open with Brandsure." added in the Working record; (6) `<p>Both studios work for the same retail client.</p>` added inside the item Details toggle. Planted cases are run and reported even when a baseline fails. |
| C11 | test_C11.py | Fixtures `fixtures/flash-report-2026-12-09.md` (an invented Groundline flash report holding Three things to remember, Regulation watch, What is hot elsewhere and Open questions, in the stored forms of flash-report-template.md and digest-template-structure.md; it passes payload mode) and `fixtures/flash-page.html` (view `flash-2026-12-09-who-checks-claims-before-a-designer-publishes`, the two sections as I1 items, grey lines as C6). On temp copies: (1) the pair passes. Then, source unchanged, each planted page change fails: (2) "Both name design files and packaging artwork as in scope." dropped from the Regulation watch item; (3) the grey line "Nothing new on the Green Claims Directive." removed; (4) the What is hot elsewhere item "LabelTrust named a retail partner for its registry" removed; (5) the title "Sorrel opened its evidence vault to agencies" changed to "... to brands"; (6) "It also opened a help desk for agencies." added to the Sorrel item; (7) a new item "Fernwood Advisory launched a claims audit service" (title and body) added. |
| C12 | test_C12.py | Fixtures `fixtures/monthly-theme-watch-2026-11.md` and `fixtures/monthly-theme-watch-page.html`: the C9/C10 pair with a block-two ("Not ours: ...") row added to the Theme Watch matrix, and the page's matrix drawn as `<table class="tb clm">` with each Heating cell as `<span class="gw">` and the up arrow, inside the Working record `<details>`. Preconditions check both. On temp copies: (1) the pair passes. Then, source unchanged, each planted page change fails: (2) the Theme Watch row "Evidence trail" removed; (3) "Claimwise lists 15 transpositions" changed to "18"; (4) a row "Supplier proof / Nothing this cycle / Unchanged / ⚪ Quiet" added; (5) the Who owns whom grey line removed, its label kept; (6) its "this month" changed to "this quarter". |
| C13 | test_C13.py | Fixtures `fixtures/profile-sorrel.md` (the example Sorrel profile with `"Tracked Employees": "Ines Holloway, Teo Brandt"`, two invented names, added to its frontmatter) and `fixtures/profile-page.html` (a home view and the example sorrel view with `<dt>Tracked employees</dt><dd>Ines Holloway, Teo Brandt</dd>` added after Evidence in `dl.facts`). On temp copies: (1) the pair passes `--view sorrel`. Then each planted page change fails: (2) the row removed; (3) "Ines Holloway" dropped; (4) "Teo Brandt" changed to "Teo Brand"; (5) ", Mara Quist" added. |
| C14 | test_C14.py | Fixtures `fixtures/quiet-weekly-digest.md` (an invented quiet week: This week in AI only "*Nothing new on AI claim checks or AI design assistants.*", Regulation watch only a grey line and a "Could not be read:" gap line, Competitor pulse only `**Other competitors**` and three Quiet rows; it passes payload mode) and `fixtures/quiet-week-page.html` (view `week-2026-12-14`, grey lines as C6, the rows as L2 `table.tb.cmp` under a T4 label). On temp copies: (1) the pair passes. Then each planted page change fails: (2) the This week in AI grey line removed; (3) "the Green Claims Directive" changed to "CSRD" in the Regulation watch grey line; (4) the gap line removed; (5) the Sorrel row removed; (6) the Claimwise note's "1 December" changed to "2 December"; (7) a row "Halden & Moor · Quiet · Last signal 30 September 2026." added; (8) a grey line "Nothing new on AI pricing." added to This week in AI. |
| C15 | test_C15.py | Fixtures `fixtures/old-form-profile-claimwise.md` (an invented Groundline profile of Claimwise in the old store form; see the note below for what it holds) and `fixtures/old-form-profile-page.html` (a home view and view `claimwise`, drawn as the note below says). Preconditions check that the stored profile holds the old forms (Tier fields, At a glance and Latest moves, two `> **Verdict: ...**` blocks and no `- Verdict:` part, three raw `<aside>` callouts, a bold "October 5, 2026." date, chip backticks, the Working record at level 4 with Signal history at level 3, last in the file) and that the view shows no Working record words. On temp copies: (1) the pair passes `--view claimwise`; (2) the pair with `#### **Working record: ` raised to `### ` and `### 📒 Signal history` to `## ` passes, the page unchanged. |
| C16 | test_C16.py | Same fixtures. (1) The pair passes. Then, the stored profile unchanged, each planted page edit fails: (2) "A buyer with five markets signs off five times." dropped; (3) "packaging agencies" changed to "print agencies" in a Latest moves point; (4) "A pricing change is expected in January." added in Bets reading; (5) the What they actually do row "Two job posts for legal content editors in Germany" removed; (6) "Each market has its own rule page" changed to "Each market shares one rule page" in a claims table cell; (7) "Verdict: 🔧 Implement, and it is a different moment from ours." changed to "Verdict: 🗣️ Talk, ..."; (8) "Implement on the rules" changed to "Implement on the markets" in the other verdict; (9) a Latest moves point's "October 5, 2026." changed to "October 6, 2026."; (10) "since September 10, 2026." changed to "since September 12, 2026." in a Reality check sentence; (11) "We cover four." changed to "We cover six." in Do not fight here; (12) "market coverage" changed to "pricing" in the positioning quote block. |
| C17 | test_C17.py | Same fixtures. (1) The pair passes. Then, the stored profile unchanged, each block added to a copy of the page after Do not fight here fails: (2) the Working record's two Open questions lines as a C5 section; (3) a `<details class="dt"><summary>Working record</summary>` toggle holding the Signal history table; (4) the Working record's "So what for us" callout as a C1 box titled What's for us; (5) the Working record's previous changelog point "August 2026, the review queue added a second approver." and its text as a paragraph. |
| C18 | test_C18.py | Fixtures: the C15/C16 old-form pair, the C12 monthly Theme Watch pair and the C11 flash pair; each unmodified pair passes first. (1) The old-form pair with the gap `### Where the claim is checked` retitled `### Where the claim is checked, per its Signal history` on both sides (page `<h3>` the same) passes; (2) that pair with, on the page, that gap's heading, text and verdict and the Where we win and Do not fight here sections removed fails; (3) and (4) as (1) and (2) with the title `..., in its Working record`. On the monthly page: (5) `<th>Since last cycle</th>` changed to `<th>Since last cycle (we lead every theme)</th>` fails; (6) the Reading cell `🔴 The check moved into the editor` changed to `⚪ ...` fails; (7) `<td>National coverage</td><td>Claimwise lists 15 transpositions, 24 November</td>` changed to `<td>National coverage Claimwise</td><td>lists 15 transpositions, 24 November</td>` fails. On the flash pair, a table `\| Company \| What opened \|` with rows Sorrel / evidence vault and LabelTrust / registry added to the stored report after the LabelTrust item: (8) the page with it drawn as `<table class="tb">` after the LabelTrust item passes; (9) the page unchanged (those words all stand in its item text, in order) fails. |
| C19 | test_C19.py | Fixtures: the C12 monthly Theme Watch pair, the C15/C16 old-form pair and the C11 flash pair; each unmodified pair passes first. On the monthly page, each planted change fails: the Theme Watch `<thead>` row replaced by (1) `Story \| Signals \| Status \| Threat`, (2) `Competitor \| Threat \| Status \| Group`, (3) `Threat \| Status` (two header cells over four-cell rows); (4) the `<thead>` removed; (5) the National coverage row drawn as `<td>National coverage Claimwise</td><td>lists 15 transpositions,</td><td>24 November</td>` and its last two cells (five cells); (6) the Evidence trail row as five cells, `Nothing this cycle` split into `Nothing` and `this cycle`; (7) the Evidence trail row as three cells, `<td>Unchanged ⚪ Quiet</td>` for its last two. On the old-form pair: (8) the gap `### Where the claim is checked` retitled `### Working record of the board` on both sides (page `<h3>` the same) passes; (9) that pair with, on the page, that gap's heading, text and verdict and the Where we win and Do not fight here sections removed fails. On the flash pair: (10) `\| Company \| What opened \|` and `\|---\|---\|` (a header row, no body rows) added to the stored report after the LabelTrust item, the page unchanged, fails. |
| C20 | test_C20.py | Fixtures: the C12 monthly Theme Watch pair, the C15/C16 old-form pair and the C11 flash pair; each unmodified pair passes first. Each planted change fails: (1) the Theme Watch `<thead>` row replaced by the L4 header `Competitor \| Threat \| Signals \| Over time`; (2) replaced by the L1 header `Competitor \| Threat \| Group \| Latest signal`; (3) the old-form What they claim table (four columns, `class="tb"`) given the L1 header; (4) the Theme Watch table drawn as `<table class="tb clm">` under the L5 header `What they say \| Talk or Implement`, each row's first three cells joined (`<span class="d0">Theme</span>` and the next two), its Reading cell second; (5) a table `\| Company \| What they call it \| First seen \|` (rows Inkhaus and Claimwise, last column a date) added to the flash report before Regulation watch and drawn as in case 8, the date in the right cell; (6) the old-form What they claim rows with their first two cells joined into one page cell, under the stored header; (7) the Theme Watch table drawn as `class="tb"` with each row's first two cells joined, under the stored header. Control (8) must pass: `## 🗣️ The vocabulary` with `\| Company \| What they call it \| Talk or Implement \|` (Inkhaus / Claim Check, a check while you type / 🗣️ Talk; Claimwise / Pre-publish check / 🔧 Implement) added to the flash report before Regulation watch, and on the page a section with eyebrow The vocabulary holding `<table class="tb clm">` under the L5 header, each first cell `<span class="d0">Name</span>Text`, each second cell the Talk or Implement mark as the profile pages draw it. |

C4 alone would pass on main as it is today, since the build has not touched
the pages yet. Its precondition, that C1's parity run passes, makes it fail
until the check reads a Claude page, so every test here fails first. After
the build it guards that the fix did not change what readers see.

**Correction of C4 for C8 (a deliberate visible change the owner approved).**
C8 was added after a page bug was found: on the profiles page a point whose
source has no link never shows its stored Dated date, while a linked source
shows it in a tooltip ("Dated 25 Nov 2026"). Fixing it adds words to what
readers see on the profiles page, so the profiles page fingerprint taken
from main can no longer match. This is a correction of a test for a
deliberate visible change the owner approved, not a loosening of C4: the
profiles page may differ from its old fingerprint only by those added
dates. Rule (test_C4.py): if the page's visible text does not hash to the
old fingerprint, then for every stored point with a Dated part and an
unlinked source, its source line is located as C8 locates it, and in that
line's visible text one occurrence of the stored date (any form C8 reads,
not a Read date), with an optional "Dated"/"Dated:" label, an optional
bracket pair and one optional separator before it (· • | , ; : – — -), is
removed; the page's visible text with only those lines so reduced must hash
to the old fingerprint. A date added anywhere else, any extra word, or any
other change still fails. The digest and stories fingerprints are unchanged.

**Correction of C4 for page-block-forms (a deliberate visible change the
owner approved).** The page-block-forms ticket adds a Bets reading section
to the claimwise view of the profiles page (`<section class="sec"
id="claimwise--bets-reading">`: eyebrow Bets reading, its subtitle and one
item) with its rail link `<a data-to="claimwise--bets-reading">Bets
reading</a>`, and words two decision titles with "threat": "Claimwise stays
at High 4" became "Claimwise stays at High threat 4", and "Threat raised
from Low 2 to High 5" became "Threat raised from Low threat 2 to High threat
5". Its story icons are svg, which visible text already drops. Rule
(test_C4.py), on top of the date rule: if the profiles page does not hash to
the old fingerprint as it is, that section and that rail link are removed
from the claimwise view, each only if present once, the section only if its
visible text hashes to the approved text (pinned in the test) and the link
only if it reads "Bets reading"; the date rule then runs on what is left,
and one occurrence of each reworded title is mapped back to its old words.
The result must hash to the old fingerprint. A Bets reading section with
other words, a second section or link, any other rewording, or any other
change still fails.

**Correction of C4 for header-claude-menu (15 Dec 2026, a deliberate
visible change the owner approved).** The header-claude-menu ticket removes
the header's Download PDF icon and share menu (O4) from every page: Claude's
own ••• menu next to the page name holds Share and Export. What readers see
loses the header's "Download PDF" tooltip and the menu's "Send by email",
"Post to Slack" and "Copy the page text"; Copy link stays. Rule
(test_C4.py), on each of the three pages, before the other corrections: if
the page does not hash to its old fingerprint as it is, it must hold exactly
one header (`.hdr`); when the header's visible text holds none of those four
labels, it must hold "Copy link" exactly once, and that occurrence is mapped
back to "Download PDF Copy link Send by email Post to Slack Copy the page
text" (the old order). The other corrections then run as before, and the
result must hash to the old fingerprint. Any other change in the header (a
word added, dropped or moved, a second or no Copy link) or anywhere on the
page still fails. The fingerprints themselves are unchanged.

**Correction of C4 for every-row-talk-implement (a deliberate visible
change the owner approved).** Rule rules/analysis-rules.md §2.5 now gives
every signal a Talk or Implement mark, corporate events included, and words
the unscored event as a company change. On the digest page the Cyclometric
pulse entry gains a Talk mark on its meta line and its bullet opens
"Company change, no threat score:" (was "Corporate event, not scored:"); on
the profiles page the Cyclometric item ends "Talk: announced, not yet
working. Company change, no threat score." (was "Corporate event, not
scored."). Rule (test_C4.py), after the other corrections: on the digest
page the visible text "Cyclometric Talk Cyclometric was active in this
window. It mainly talked about packaging claims. Company change, no threat
score: on 26 November" is mapped back to the same text without "Talk" and
with "Corporate event, not scored:"; on the profiles page "from Cyclometric
LCA results on packaging. Talk: announced, not yet working. Company change,
no threat score. Read 30 Nov 2026" is mapped back to "from Cyclometric LCA
results on packaging. Corporate event, not scored. Read 30 Nov 2026". Each
mapping applies only when its text occurs, and fails if it occurs more than
once. The result must hash to the old fingerprint, so another mark (such as
Implement), other words, a half change, or any other change on the page
still fails. The fingerprints themselves are unchanged.

**C9 and C10 (added after a live run on 13 December 2026).** A correct
monthly review published to a Claude page was stopped by parity for two
faults in the check, not the page: the opening legend line was reported as
reader text missing, though the page's key stands in for it, and the
Working record, drawn as a details toggle, was read as an item's note, so
its sentences were reported as words in the page's own parts. C9 and C10
use a small invented monthly review of the same shape, not the run's
output. Each also runs a variant with the other fault's part removed, so
each criterion fails on its own cause before the build.

**C11 to C14 (added on 13 December 2026 from the coverage map of the page
check runs).** The parity check had only been proven on the page shapes the
runs and the example pages hold. C11 to C14 cover the gap shapes a page can
hold and no passing page held yet: a flash report's conditional sections, the
monthly Theme Watch matrix as the L5 table and Who owns whom as its grey line,
a profile's tracked employees as a facts row, and a quiet weekly edition. Each
uses an invented fixture in the Groundline world, written in the stored forms
the templates give and drawn as docs/design-system.md sections 4 to 6,
templates/page-kit/snippets.html and templates/read-layer-adapters.md say.

Left out on purpose, because the method does not say how they are stored or
drawn, so a fixture would have to invent the form it then judges:
- Flash, What users actually say as T5 quotes: neither flash-report-template.md
  nor the Stored forms of digest-template-structure.md give a stored form for a
  user's quote and who said it; the only stored quote form is a profile's
  positioning block (`- Quote:`).
- Monthly, Stories that built as an L3 table: the template stores one line per
  story (company, story name, step count, this month's step), while L3 draws a
  one line, a signal count, a months strip and a status the stored line does
  not hold, and no rule says which stored words fill which column.
- Monthly, Who owns whom as an I1 item: the template stores one line per change
  (date, new owner or name, source), while an I1 item always has a title and
  no rule says which words are the title.
- Profile, Bets reading as I1 with tags in the meta line: the item's parts
  (competitor-profile-template.md, The item; data-contract.md, Items in files)
  have no part for evidence class, conviction or distance, and the I2 meta line
  holds only Talk or Implement, threat and story.

**C15 to C17 (added on 13 December 2026 after a live run).** A run published
nine competitor profiles still in the old store form to a Claude profiles page
on 13 December 2026, and parity failed all nine, each time for faults in the
check, not the page. The method lets a profile stay in the old form until a run
writes a new item into a section (`templates/competitor-profile-template.md`,
Moving to the item shape, section by section; `rules/operating-rules.md` section
9, Old names after an update), so operators' stores are in that form today.
C15 to C17 use one invented profile of the same shape in the Groundline world,
not the run's output.

What the stored profile holds: frontmatter with `"Tier": 1` and `"Tier
rationale"`; `## 🧭 At a glance` with two title-pairs (bold title line, its text
on the next line); `## 📍 Latest moves` with its stored italic subtitle, two
points each led by a bold date ("**October 5, 2026.**") and closed by chip
backticks and a link, and an italic closing line; `## 🗺️ Bets reading` with
title-pairs, chip backticks after two titles; `## 🗣️ What they claim` with the
positioning quote block (`> **Positioning**`, its lines, a closing `> `), an
italic note and an old claims table; `## 🔧 What they actually do` with an old
evidence table (chips, links joined by " · ", dates); `## 🤷 Reality check`
with two gap headings at level 3, a sources line of chips and links joined by
" · ", and old verdicts as `> **Verdict: ...**` with one text line; two raw
`<aside>` callouts, Where we win (opening 🏆, an OKR line) and Do not fight
here (opening ⚠️), bold point titles; then `#### **Working record: ...**` to
the end of the file, holding `### 📒 Signal history` (Grade column), an older
claims table, a previous changelog point, a 💡 "So what for us" callout, bold
Open questions with two lines, a ✏️ correction line and a last-scan line.

Reading chosen for the page (the method's words, and where it had to choose):
- The view's top draws the fields as the example profiles page does (meta line,
  Last scan, L6 facts); the old Tier is read as the group (Why direct holds the
  Tier rationale) (`docs/data-contract.md`, Renamed fields).
- Each `## ` section is T1 under the name the store uses (operating-rules.md
  section 9: headings stay in the store's form until the rename). Its stored
  italic subtitle is drawn as the T1 subtitle (`p.sub`) in its stored words;
  other italic lines as C6 grey lines (adapters, Grey italic line).
- Title-pairs as `<p><strong>title</strong><br>text</p>`; a chip as its words
  as text, emoji kept; links as `<a>` (adapters, Title-pair, Chip in a
  competitor profile, Link).
- The positioning block and each old verdict as `<blockquote><p><strong>title
  </strong><br>text</p></blockquote>` (adapters, Quote block with a
  title-pair, "an old reality-check verdict").
- Old tables as `<table class="tb">` with their header row and every stored
  row, cells as stored with chip backticks removed (adapters, Table, and chips
  in old tables' cells as text). L5 holds two columns, so it does not apply.
- Gap headings as `<h3>` (adapters, reality-check gap heading).
- A Latest moves point and the Reality check sources line are drawn as one
  paragraph in their stored order, chips as text: they have no Read date, so
  the I3 source line does not fit them. No planted case touches the sources
  line (adapters: the reality-check sources line is not compared).
- The two `<aside>` callouts as C2 and C3, as on the example profiles page:
  `section.sec` holding `div.fu.win`, then `section.sec.join` holding
  `div.fu.nof`, their bold titles as the box label, each bold point title as
  `p.lab` and its text as `p`, the OKR line as `span.okr` (adapters, OKR tag
  inside a callout); the emoji line is not drawn.
- The Working record is not drawn, whatever its heading level (adapters,
  Working record: Claude Artifact, not drawn). A Working record toggle is the
  Notion form, so on a Claude page it is Working record content shown (C17).

Left out of the fixture on purpose, because the method does not say how a page
draws them, so a fixture would invent the form it then judges:
- At a glance holding more than What they are and Where you meet them: an
  inline "**Deals lost to them:**" line with its deal-count note, and The real
  threat (`docs/design-system.md` section 8: deals lost and the real threat are
  not drawn yet). Whether an old At a glance, the old name of What they are, is
  drawn as the T2 lede instead of a section is not said either; the fixture
  keeps it a section, as the store names it and as the live run drew it.
- An `<aside>` callout's own italic subtitle line ("*Where do we have the
  edge?*"): C2 and C3 have no subtitle.
- A 💡 `<aside>` callout outside the Working record (such as one inside Bets
  reading with its own bold title): C1 has one label, What's for us, and no
  rule maps another title to it.
- Old fields with no facts row named for them, such as LinkedIn.

**C18 (added on 13 December 2026 after an independent review of the build).**
The review found wrong pages that passed parity on the builder's head
(d02016c): the check cut a stored profile from any heading whose title held
the words Signal history or Working record to the next level 2 heading, so a
reader item so titled, and everything after it, was not compared; a kit
table's header row was not compared; marks were taken out of table cells
before comparing; a row was compared as its words with the cell borders
dropped; and a stored table the page did not draw as a table passed when its
cells' words stood anywhere on the page in order. C18 plants one case for
each on the existing Groundline fixtures. Cases 1, 3 and 8 are controls: each
must pass, so a planted case fails for its own cause, not for the fixture.

A kit table whose header is the kit's own fixed header, not a stored header
row, must still pass. C2 covers it: every profile view of the example
profiles page draws What they claim as L5 under "What they say | Talk or
Implement", a header no stored profile holds. No case puts the L5 header over
a stored table with a different header row: L5 has two columns, and no rule
says how a stored four-column table would be drawn under it, so a fixture
would invent the form it then judges.

**C19 (added on 13 December 2026 after a second review of the build).** A
second review found wrong pages that still passed parity on the builder's head
(13bd460): a kit table's header row was not compared with the stored header
row, so the kit's own header words in another arrangement, a header with fewer
cells than the rows, or no header at all passed; a row was compared as its
words, so the same words split into more or fewer cells than the stored ones
passed; a reader heading whose title starts with the words Working record was
read as the Working record, so it and everything after it were not compared;
and a stored table with a header row and no body rows was not looked for on
the page. C19 plants one case for each on the existing Groundline fixtures.
Case 8 is a control: it must pass, so case 9 fails for its own cause, not for
the fixture. The kit's fixed L5 header over a stored table that has no header
of its own still passes: C2 covers it, as C18 says.

**C20 (added on 13 December 2026 after a third review of the build).** A
third review found wrong pages that still passed parity on the builder's head
(9c1a634): a kit header row from another component (L1, L4) was accepted
over any stored table of the same width, so a Theme Watch matrix or an
old-form claims table under a competitor table's header passed; and the L5
join (the date or name and the text in one first cell) was allowed in any
table, so a table whose last column is not Talk or Implement drawn as L5
passed. The reading chosen: the kit's L5 header and its join belong to a
table drawn as `table.tb.clm` whose stored last column is Talk or Implement
(design-system.md L5: the right column is Talk or Implement; its uses
include the flash vocabulary map); any other stored table keeps its stored
header and its stored cells. No rule names a stored table that L1 or L4 is
drawn from, so no case accepts them over a stored table. Case 8 is the
control for cases 4 and 5: the same drawing over a vocabulary table whose
last column is Talk or Implement passes, so they fail for their own cause.
The profiles' L5 claims tables are covered by C2. The vocabulary tables of
cases 5 and 8 are built by the test on copies; the fixtures are unchanged.
