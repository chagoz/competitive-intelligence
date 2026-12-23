# gap-lines-grouped: Gap lines with the same reason become one line

Written by the test writer from the ticket's brief and criteria only, before
the build. A gap line is the grey line a run writes when it could not do
something; it opens with one of five words and a colon (Not scanned, Stopped
early, Could not be read, Not confirmed, Missing). Gap lines that share their
opening word and their reason inside one block become one line naming what
was missed, such as:

    Not scanned, no web search this run: Approval workflow, Evidence trail, Pricing.

Run a test as `python3 -I -B tests/tickets/gap-lines-grouped/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network, no browser. Tests read files in
<pr_root>; C1 and C5 write planted copies to a temp folder outside <pr_root>
and remove them. Every name used is invented (Groundline world).

Reading chosen (the interface contract the tests are written against):
- **Grouped form.** `<Word>, <reason>: <A>, <B>[, <C>...].`: the opening
  word, a comma, the reason, a colon, two or more names separated by ", ",
  one final period. A single gap keeps its form `<Word>: <what>`; for an
  unread theme `<Word>: <theme>, <reason>.`, its reason being what follows
  the first ", ". Two lines "share a reason" when their opening word is the
  same and their reasons are the same words (case and punctuation aside).
- **Where the rule is written.** templates/digest-template-structure.md, its
  `**Gap line.**` paragraph (up to the next bold-titled paragraph or
  heading); rules/language-guidelines.md, its Gap lines section; a line of
  docs/design-system.md naming the gap line; each shows a grouped example
  (placeholder names allowed). The first two also name the reason.
- **Stored check.** `digest_check.py payload` takes a grouped gap line as a
  gap line (it opens with a gap word, then a comma, reason and colon) and
  still rejects a gap line with no colon.
- **Monthly Theme Watch, stored.** The table is the first markdown table of
  docs/examples/groundline-monthly-review.md whose first column title holds
  Theme. No row holds a gap word after the theme cell. The unread themes'
  gap lines are the grey italic lines (`*...*`) right under the table, blank
  lines skipped, up to the first other line; one line per opening word and
  reason, no theme both a row and a gap, none named twice.
- **Monthly Theme Watch, drawn.** In the edition view of
  docs/examples/groundline-monthly-page.html (the outermost element with
  data-view and no data-default), the block titled Theme Watch (today the
  label "Theme Watch activity matrix" in the Working record; a block runs to
  the next eyebrow, label, summary, h2 or h3 outside items). Its gap lines
  are the `p.gl` outside items that use `#i-alert`; they read the same words
  as the stored lines, in the same order, one each.
- **Monthly template.** Its Theme Watch part (every `##` section whose title
  holds Theme Watch) shows a grouped example, says the gap lines sit under
  (below, after) the table or matrix, and no longer says "gap line in
  Activity".
- **Parity** is run as named: `python3 -I -B
  skills/weekly-digest/digest_check.py parity <md> --rendered <page> --view
  <key>`; a pass is exit 0 with a PASS line. The planted copies change only
  the first grouped grey line with the alert icon in Theme Watch: last name
  dropped (with two names, the line left becomes the single form), the
  invented "Packaging claims" added, the first name replaced by it, or the
  line split into one single-form line per name.
- Not asserted: that a run never writes two same-reason lines (only a live
  run shows that: C3, [kit]), or that names follow about-us.md order.

- C1: Gap lines in one block that share their opening word and reason are written once as `<Opening word>, <reason>: <A>, <B>, <C>.`, names in the run's order, comma separated, one final period; a single gap keeps its usual form. The rule is written in templates/digest-template-structure.md (Gap line), rules/language-guidelines.md (Gap lines) and docs/design-system.md, and the stored check takes the grouped form.
- C2: Monthly Theme Watch: unread themes are no longer rows of the stored table; they are stored as gap lines right under it, grouped by reason (one theme alone: `Not scanned: <theme>, <reason>.`), and the Claude page draws the same grey lines with the alert icon inside the Theme Watch block. templates/monthly-review-template.md writes the rule.
- C3: A live monthly run without web search shows one gap line for the unread themes, not one per theme. [kit]
- C4: The Groundline monthly example (stored review and page) shows a grouped gap line for at least two unread themes sharing a reason.
- C5: The page check (digest_check.py parity) passes on the monthly example and fails when a name is dropped from, added to or changed in the grouped line on the page, or when the line is split back into separate lines while the stored review holds one.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | The Gap line paragraph of digest-template-structure.md and the Gap lines section of language-guidelines.md each show a grouped example and name the reason; a line of design-system.md naming the gap shows a grouped example. `digest_check.py payload` passes the weekly example with `*Not scanned, no web search this run: Brandsure, Sorrel.*` added to Regulation watch, and fails it with the colon dropped. |
| C2 | test_C2.py | The stored Theme Watch table has no gap row; at least one gap line sits right under it, each grouped or single, no two sharing word and reason, no theme both row and gap or named twice. The page's Theme Watch block draws exactly those lines, same words and order, as `p.gl` with `#i-alert`. The monthly template's Theme Watch part shows a grouped example, puts the lines under the table, and drops "gap line in Activity". |
| C3 | none, [kit] | Needs a live run without web search on real data; left to the test kit. |
| C4 | test_C4.py | A grouped line with two or more unread themes (none a table row) sits under the stored table; the page draws it once, same word, reason and names in order, with the alert icon; `digest_check.py payload` passes on the stored review. |
| C5 | test_C5.py | Parity passes on an unmodified copy of the monthly page; it fails with the grouped line's last name dropped, "Packaging claims" added, the first name replaced, or the line split into one single-form line per name. |
