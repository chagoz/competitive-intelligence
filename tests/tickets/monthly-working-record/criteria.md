# monthly-working-record: The monthly Working record reads plainly

Written by the test writer from the ticket and the owner's decision (option
A, approved draft), before the build. The Working record stays on the
reader's page, the last part of the monthly review (template Section 7), but
it is rewritten for readers: every item is a bold title on its own line, then
one or two plain lines; three parts are renamed; and no method-only words are
left in it. The other parts keep their names and take the item shape where
they list items.

Run a test as `python3 -I -B tests/tickets/monthly-working-record/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network. The tests read files in <pr_root>; C1 and
C3 run the pull request's `skills/monthly-reality-check/monthly_check.py` on
pages from `fixtures/` beside the tests (the test folder's own copy, not
<pr_root>'s), or on the pull request's Groundline example, each written to a
temp folder outside <pr_root> and removed after. Every name in the fixtures
is invented (Groundline world). This ticket sits on top of month-fewer-learnings,
so the fixtures are that ticket's clean pages with a full Working record.

Reading chosen (the interface contract the tests are written against):
- **The renamed parts.** "Not kept this month" (was "Candidates not
  selected"), "Dates to read with care" (was "Date traps found"), "What this
  month did not read" (was "Coverage gaps"). Kept as they are: Lost deals in
  the period, Direct competitors to recheck, Theme Watch activity matrix,
  Follow-ups closed, Registry and record corrections.
- **The stored shape**, as the fixtures write it, inside the toggle that
  starts at `**Working record, [month]**` and ends at the next `---`: a
  part's name is a bold line standing alone in its paragraph; each item
  under it is its own paragraph, a bold title line ending in a line break
  (`**Title**\`), then one or two plain lines (the file form of the
  title-pair in `read-layer-adapters.md`). Every part name stands alone,
  with no exemption: a part that holds one sentence (Lost deals in the
  period in the fixtures) is still its name alone, then one title + line
  pair. No item is a bullet. The Theme Watch table and its grey gap line
  are as today.
- **What the check fails.** A renamed part's name with its items joined
  under it by line breaks (today's paragraph shape); two titled items in one
  paragraph; a bold title followed by more than two lines (items joined
  under a kept part's label); a part name followed in its paragraph by
  item lines with no bold titles (`**Follow-ups closed**\` then two plain
  lines); items written as `- **Title**: line` bullets; an old part name
  standing as a part name, bold or as a heading (`#### Candidates not
  selected`); and any word on the method list. An old name inside a grey sentence (the
  month-fewer-learnings placeholder line) is not a part name and passes.
- **The method list**, small and tolerant, matched with marks and case
  ignored: "For:", "Against:" (also "**Against**:", the colon outside the
  bold), "topic pass" (also "topic-pass", and in a title line),
  "identity look-back" (also "lookback", "look back"), "standing evidence". "for" and "against" as
  ordinary words are fine.
- **The example.** `docs/examples/groundline-monthly-review.md` holds
  Candidates not selected (with For/Against) and Coverage gaps today, so it
  must be rewritten, every part name in its Working record a bold line alone
  in its paragraph; its Claude page `groundline-monthly-page.html`, drawn
  from it, must follow, its Working record naming Not kept this month and
  What this month did not read.
- **Read layers.** `read-layer-adapters.md` and `docs/design-system.md` draw
  the Working record as a toggle (I4) and the title-pair generically; neither
  describes its inner parts, so the test only asserts neither names an old
  part.
- Not asserted: which parts are present in a given month, how an empty part
  is written, the order of the parts, the Notion or Claude doc drawing, or
  that a live run writes plain words.

- C1: Every item in the Working record is a bold title on its own line, then one or two plain lines. The template's Section 7 states this item shape. The monthly check fails a review whose Working record joins several items in one paragraph with line breaks (today's shape, under old or new names, or under a kept part's label), joins two titled items in one paragraph, or uses an old part name, and passes a review in the new shape with three learnings or with one, a placeholder Working record, and the Groundline example once rewritten.
- C2: The three parts are renamed: Not kept this month, Dates to read with care, What this month did not read. The template's Section 7 and the monthly skill use the new names and not the old ones, rules/language-guidelines.md records the new names, and the Groundline example and its Claude page carry them and no old name; the read-layer files name no old part.
- C3: The Working record is in plain words: the monthly check fails a Working record with "For:" or "Against:" labels or a method word on the list (topic pass, identity look-back, standing evidence), and the template's Section 7 asks for plain words and holds no instruction that produces them (no "for and against"); the Groundline example and its Claude page hold none of them in their Working record.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | Template Section 7 has a paragraph naming "bold", "title" and the line count (one or two, at most two and the like). `monthly_check.py` passes `wr-three-clean.md`, `wr-one-clean.md` and `wr-placeholder.md`, fails `wr-today.md`, `wr-dense-new-names.md`, `wr-items-joined.md`, `wr-kept-part-dense.md`, and `wr-three-clean.md` with each renamed part given back its old name, with `**Not kept this month**` swapped for `#### Candidates not selected`, with Follow-ups closed as `**Follow-ups closed**\` then two untitled item lines, and with the Not kept this month items as `- **Title**: line` bullets. The Groundline example passes the check, its Working record has no old part name, and every part name in it is a bold line alone in its paragraph. |
| C2 | test_C2.py | Template Section 7 names the three new names and the template no old one; SKILL.md names the three new names, has no "candidates not selected" or "date traps found", and no paragraph on the working record names "coverage gaps"; language-guidelines.md names the three new names; the example's Working record and the Claude page's `id="working-record"` block name Not kept this month and What this month did not read, and the example and its Claude page hold no old name; read-layer-adapters.md and design-system.md hold no old name. |
| C3 | test_C3.py | `monthly_check.py` passes `wr-three-clean.md` and fails `wr-today.md` and `wr-three-clean.md` with one plain line rewritten to hold "For: ... Against:", "Against:", "**Against**:", "topic pass", "topic-pass", "identity look-back", "identity lookback" or "standing evidence", and with an item's title line holding "topic pass". Template Section 7 holds none of the list nor "for and against", and says plain (or method words, words to avoid, avoid list). The example's and its Claude page's Working record hold no word on the list. |

## Follow-up after build

`tests/tickets/month-fewer-learnings/fixtures/three-example.md` is a copy of
the old Groundline example (its Working record holds Candidates not selected
and Coverage gaps). Once this ticket's build rewrites
`docs/examples/groundline-monthly-review.md`, that fixture must be replaced
by a copy of the rewritten example in an after-build test fix, so the new
Working record rule in `monthly_check.py` does not fail it. No assertion in
month-fewer-learnings' tests changes.
