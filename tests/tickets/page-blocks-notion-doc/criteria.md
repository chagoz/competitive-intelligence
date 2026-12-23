# page-blocks-notion-doc: The five new page blocks read well in Notion and in a Claude doc

Written by the test writer from the ticket's criteria and the agreed mapping
(page-blocks-notion-doc mapping, 14 Dec 2026), before the build. The five
page blocks (flash What users actually say; monthly Stories that built, Who
owns whom and Theme Watch; profile Bets reading) are drawn "As stored" on
Notion and on a Claude Doc today. Each gets a Notion form and a Claude Doc
form made only from pieces the read layer guide already holds, and the
parity check reads those forms back so a dropped row, quote, score or tag
fails. Run a test as
`python3 -I -B tests/tickets/page-blocks-notion-doc/test_Cn.py <pr_root>`
(exit 0 pass, 1 fail). harness.py is shared code, not a test. Standard
library only, no network. The tests read files in <pr_root>; C3 and C4 read
their stored editions and renders from `fixtures/` beside the tests (the test
folder's own copy, not <pr_root>'s), so a build cannot change what it
judges, and write their planted copies to a temp folder outside <pr_root>.
Every name in the fixtures is invented (Groundline world).

Reading chosen (the interface contract the tests are written against):
- **The guide** is `templates/read-layer-adapters.md`, its elements table
  (header Element, Claude Doc, Claude Artifact, Notion, File; columns found
  by title). The five blocks may keep one shared row or get a row each. A
  form is read per block: a cell that names several blocks is split at the
  block names; a block's form on one layer that opens (after the block's
  name) with "As Claude Doc", "As Notion", "Same as Claude Doc", "Same as
  Notion" or plain "Same" takes the other layer's form plus its own words
  (the mapping writes "Same, note in italic").
- **A piece of the guide** is a name standing as the Element of a row other
  than the five blocks' (Item, Title-pair, Table, Blue callout, Grey italic
  line, Quote block, Toggle and so on); the generic Link and Divider rows do
  not count. Each block must also name the piece the mapping gives it, in
  any wording that holds the word: an item for What users actually say,
  Theme Watch and Bets reading; a table for Stories that built; a
  title-pair for Who owns whom (or a bold part then a line break).
  "No new design" is read as: no color="..." value and no hex colour that
  the guide's other rows do not already write on that layer, and no callout
  or span tag (or any other tag) on a layer whose other rows write none.
  Structural tags of pieces the guide already holds (br, p, table, tr, td,
  th, toggle, blockquote and the like) are allowed on both layers. Words a form takes
  from the other layer are checked on the layer that wrote them.
- **Parity** is run as the skills name it today, from <pr_root>:
  `python3 -I -B skills/weekly-digest/digest_check.py parity <stored>
  --rendered <render>`, with `--fields <properties.json>` for a profile. No
  new flag: the read layer is told from the render itself. A pass is exit 0
  with a PASS line; a fail is exit 1 with a FAIL line.
- **A Notion render** is the page body as the Notion API returns it
  (enhanced markdown: `<span color="gray">` with the words in italic inside
  it, per the guide's Grey italic line row, for every grey line: subtitle,
  meta lines, Activity lines, source lines, the quiet and gap lines, the
  Bets reading Read line, the Stories that built second line; `<callout ...>`, `<table>` with
  `<tr>`/`<td>`, `<br>`, `<p />`, `<toggle>`); the page title is a property,
  not body text. **A Claude doc render** is the doc exported as Markdown:
  bold section titles, grey parts in italic, tables as pipe tables with
  `<br>` inside a cell, a one-cell table for the blue callout (its colour is
  not in the export), the doc title not in the body.
- **Each block's correct render** follows the mapping, in the place the
  Claude page draws it (Theme Watch inside the Working record toggle, after
  its label). Choices the mapping leaves open, made here, each to confirm
  on the owner's rendered review (the fixtures change with them if she
  chooses otherwise):
  - Stories that built's second line joins the latest step and "N
    competitors: names" with " · ", as the Claude page does; the names are
    comma separated; "1 competitor" for one. To confirm on the owner's
    rendered review.
  - Theme Watch's meta line keeps the markers as text with the level in
    words: `🔧 Implement · 🔴 High threat 4`, then `New signal` when new; a
    row with no Talk or Implement opens on the threat. Since last cycle
    (Heating, Cooling, Unchanged) is kept on the Activity line as
    "· Since last cycle: Heating", so no stored word is lost (to confirm on
    the owner's rendered review). The quiet line and the gap line are grey
    italic lines.
  - Who owns whom: the bold company and status, `<br>`, then the grey note
    in one paragraph (Title-pair), `<p />` between changes on Notion.
  - Bets reading's source line is `Read 2026-11-28`, after the callout. To
    confirm on the owner's rendered review.
  - Every grey line is italic on both layers (Grey italic line row), the
    meta lines included, though the Item row says only "in grey". To confirm
    on the owner's rendered review.
  - The profile fixture stores no Threat score (an existing gap: a Notion
    threat select reads "🔴 High 4", which `--fields` does not match to "4"
    today; not this ticket's). A Claude doc has no profile field form yet
    (guide: Not built yet), so the doc run passes the same `--fields`.

**C4 reading** (added 14 Dec 2026, the owner's decision after the live
publish of 14 Dec showed that the C3 fixtures are not what Notion and a
Claude doc return, so parity failed on all six real returns, also outside
the five blocks). The C4 fixtures are in `fixtures/c4/`: one stored file,
one Notion return and one Claude doc return each for a flash report, a
monthly review and a profile, whole pages (every section, not only the five
blocks), in the exact shape the live returns had, with every word replaced
by invented Groundline content. Parity is run as for C3. The test asserts
only pass and fail; how the check reads the shapes is the build's choice.
The C3 fixtures are left as they are: a reader can read both shapes (a
throwaway reader made C1, C3 and C4 pass together on the build branch), so
the two criteria do not contradict each other.

- **The Notion shape** (the page body as Notion's fetch returns it):
  `<b>` for bold; `<i><span color="gray">...</span></i>` for every grey
  line, split into several spans around each link (the link text in its
  own span) and around a line break (`<span color="gray"><br /></span>`);
  `<br />`; `\[` and `\]`; chips as `<code>`; `<callout icon=""
  color="blue_bg">` (Notion rejects `icon` with no value, so the render
  sends `icon=""`), `<callout icon="💚" color="green_bg">` and `<callout
  icon="⚠️" color="yellow_bg">`; every table returned as a pipe table
  (`| --- |`), its cells holding `<br />` and spans; `<toggle>`; `<p />`; a
  blank line between blocks, since Notion merges lines that have none into
  one paragraph joined by `<br />`; no page title in the body.
- **The Claude doc shape** (the Markdown export): the doc title as a `# `
  line, then a byline line `Dec 14, 2026 · @Groundline` (date and author,
  an invented handle here); section titles `## **...**`; a hard break as a
  trailing backslash; a source line's opening bracket as `&#91;` at the
  start of a line and `\[` inside an italic line; a quote block's
  continuation lines without `>`; each callout a one-cell table closed by
  `| --- |`, its paragraphs joined by spaces and a line break inside a
  paragraph written as `<br>`; no empty paragraph before section titles;
  the monthly Working record open after a divider; a profile with no
  Working record and no Signal history.
- **Stored files valid per the templates**: the monthly stores its unread
  Theme Watch themes as one gap line under the table, never as rows; the
  profile is a group 1 profile in the item shape (`scripts/check-data.py`
  prints nothing to fix on it), with its fields under the current names
  (Group, not Tier) and Latest signal graded as the Signal history cell
  writes it (`🔧 Implement`).
- **Profile fields**: `--fields` gets the Notion page properties built
  per the guide's Profile fields row: Threat score as the select `🔴 High
  4` (stored `4`), Group as `1 · Direct`, Talk/Implement and Latest signal
  graded as the select word (`Implement`), dates under the
  `date:<name>:start` keys. A Claude doc has no field form (Not built
  yet), so the doc run passes the same `--fields`, as C3 does. A Threat
  score select changed to `🟡 Moderate 3` must fail, on both runs.
- Format choices made here, each to confirm on the owner's rendered review
  (the fixtures change with them if she chooses otherwise):
  - Not seen live, so drawn from the guide and from the nearest live
    shape: What users actually say with quotes (the live flash held only
    its none line): the quote returned by Notion as `> "quote"<br />where
    line`, by the doc as `> "quote"\` then the where line without `>`;
    Stories that built (absent from the live monthly): a pipe table on
    Notion, the grey line in its Story cell as `<i><span
    color="gray">`; Who owns whom with changes (live: only its none line):
    the grey note split around its source link like the live source lines.
  - Profile items on both layers per the Item row: the title as a bold
    paragraph, the body, the meta line (Talk or Implement, the threat, then
    the story; grey italic on Notion, plain on the doc, as returned live),
    then the source line (origin and certainty as chips on Notion and as
    text on the doc, `Read <date>`, the link). A reality check item has no
    meta line and adds `Verdict: <verdict>` after its body, as live.
  - Each profile section's fixed subtitle is drawn as a grey line under
    its title, on both layers.
  - Where we win and Do not fight here are the green and yellow callouts,
    each holding its title in bold, its subtitle, then its items (bold
    title paragraph, body, source line, or `Read <date>` alone when the
    item has no source); on the doc the export joins them into one cell.
  - The flash and monthly What's for us: on Notion the blue callout with
    the OKR line in `<span color="blue">` after `<br />`; on the doc the
    one-cell table, the OKR line joined by a space, as live.
  - On Notion the profile's Signal history and Working record sit in the
    closed Working record toggle at the bottom (parity skips it).
- Not covered by C4: two shapes seen live only on old-form profiles, a
  callout item written as one paragraph (its bold title, `<br />`, then its
  body) and an OKR line inside the green callout. The C4 profile is in the
  item shape, so it holds neither; a reader that meets them is not tested
  here.

- C1: Each block has a Notion form and a Claude doc form, written in the read layer guide (templates/read-layer-adapters.md), built only from pieces already in that guide.
- C2: A monthly, flash and profile from the real test dataset, published to Notion and to a Claude doc, show the five blocks in that form. [kit]
- C3: The word-by-word page check (skills/weekly-digest/digest_check.py parity mode, --rendered) reads the five blocks back on Notion and Claude doc, so a dropped row, quote or score fails.
- C4: The page check passes on a whole page as Notion and Claude Docs really return it (monthly, flash and profile), and still fails when a row, quote or score is dropped.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | For each of the five blocks and each of Notion and Claude Doc, at least one row of the guide's elements table naming the block gives a form that (1) is not "As stored", "As File", "Not drawn" or "Not built yet"; (2) names at least one piece that stands as another row's Element (its words before "(" or ",", their first two words, or first and last word; Link and Divider left out), and the block's own piece: an item for What users actually say, Theme Watch and Bets reading, a table for Stories that built, a title-pair (or a bold part then a line break) for Who owns whom; (3) adds no color="..." value or hex colour the guide's other rows do not already write on that layer, no callout or span tag on a layer whose other rows write none, and no other tag that is neither structural (br, p, table, tr, td, th, toggle, blockquote and the like) nor already on that layer, its own words checked on its own layer when it inherits; (4) names a quote for What users actually say, and a callout or one-cell table for Bets reading. A form opening with "Same", "Same as Notion", "Same as Claude Doc", "As Notion" or "As Claude Doc" inherits the other layer's form. On main every block's Notion and Claude Doc cell is "As stored". |
| C2 | none, [kit] | Needs a live publish of a monthly, flash and profile from the real test dataset to Notion and a Claude doc; left to the test kit. |
| C3 | test_C3.py | Fixtures: a flash report, a monthly review and a profile, each with a correct Notion render and a correct Claude doc render. Each of the six correct renders passes parity. Then each planted change fails, on each layer: flash, a quote dropped, its words changed, its where-said line dropped, an item dropped, a summary sentence dropped, an item title changed, a source line dropped; monthly, a Stories that built row dropped, its signal count, status, a competitor name or its latest step changed; a Who owns whom row dropped, its status word or date changed; a Theme Watch item dropped, its score changed, Talk turned Implement, Implement dropped, New signal dropped, the quiet line dropped, a quiet theme dropped from it, a reading changed, the gap line dropped, its Since last cycle word changed (Heating to Cooling); a Who owns whom note's source link dropped; two Theme Watch items swapped; two Stories that built rows swapped; profile, a bet dropped, its distance changed, an evidence tag dropped, its What it means for us callout dropped or changed, its conviction changed, a How we know pair dropped, its Read date changed, the two bets swapped. On main the flash renders pass but none of their changes fail (reader text is not compared off a Claude page), and the monthly and profile correct renders fail (legend, score, table row and heading differences). |
| C4 | test_C4.py | Fixtures in fixtures/c4/: a flash report, a monthly review and a profile, each stored, with its whole page as Notion's fetch returns it and as a Claude doc's Markdown export returns it (shapes in C4 reading above), and the profile's Notion properties for --fields. Each of the six real-shape returns passes parity. Then each planted fault fails, on each layer: flash, a vocabulary table row dropped, a strategy table row dropped, a user quote dropped, a user quote's words changed, a score changed, a score dropped (a flash writes it at the end of the item's body), a What's for us callout's words changed, a What's for us callout dropped, a Talk tag turned Implement, a section dropped; monthly, a Stories that built row dropped, a Who owns whom change dropped, a Theme Watch item dropped, a key learning's score changed, a key learning's score dropped (its whole meta line), a key learning's Implement tag turned Talk, a Theme Watch Talk tag turned Implement, a What's for us callout's words changed, a What's for us callout dropped, a section dropped; profile, an item dropped, an item's score changed, an item's score dropped (its whole meta line), an item's Talk tag turned Implement, a reality check verdict turned Implement, a bet's evidence tag changed, a Where we win item dropped, the Where we win callout dropped, a section dropped, and the Threat score property changed (on both layers: the doc run gets the same --fields). Each planted edit must stand exactly once in its return, or the test fails as fixture drift. On main the flash Notion return passes but its dropped and changed quote and its changed What's for us words do not fail (main does not read the block off Notion, nor compare callout words); the flash doc return fails on legend lines (the byline) and table rows (the one-cell callouts); the monthly returns fail on legend lines, scores and table rows; the profile returns fail on section headings (items drawn as bold paragraphs, Where we win and Do not fight here as callouts), legend lines, scores (meta lines with no stored counterpart), callouts (the ✅ of chips) and the Threat score property (`🔴 High 4` against `4`), the doc also on table rows. |
