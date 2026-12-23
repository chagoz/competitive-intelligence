# unconfirmed-rows-grouped: Other competitors we could not confirm share one line

Written by the test writer from the ticket's brief and criteria only, before
the build. When a run cannot read several direct competitors, readers see
one row naming them under Other competitors, instead of one row each
repeating that a source could not be read.

Run a test as `python3 -I -B tests/tickets/unconfirmed-rows-grouped/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network, no browser. Tests read files in
<pr_root>; C1 and C2 write planted copies to a temp folder outside
<pr_root> and remove them. Every name used is invented (Groundline world).

Reading chosen (the interface contract the tests are written against):
- **Stored form.** The row keeps its shape, `*<names> · Unconfirmed ·
  <note>*` (a closing backslash on every row but the last), with two or
  more names separated by ", " in `competitor-list.md` order, and one note
  for the shared reason, such as `*Fernwood Advisory, Verdant · Unconfirmed
  · Their sites could not be read, so quiet is not confirmed.*`. Two
  Unconfirmed rows share a reason when their notes read the same words
  (case and punctuation aside); such rows are one row. A Quiet row keeps
  its own last-signal date and names one competitor. Quiet rows still come
  first.
- **Drawn form.** The Claude page draws the grouped row as one L2 row in
  `table.tb.cmp`: its first cell holds each name as a semibold `a.cn` link
  to that competitor's own profile anchor (`#<slug>`: the name lowercased,
  each run of other characters one hyphen, so Halden & Moor is
  `#halden-moor`), separated by ", " and nothing else; then Unconfirmed
  with the alert icon; then the note. The Notion and file read layers draw
  the stored row as is (templates/read-layer-adapters.md already says so;
  C1 only checks it still does). "Every page kind" is read as every read
  layer drawing a weekly edition; no other template has Other competitors.
- **Where the rule is written.** templates/digest-template-structure.md,
  its `**Other competitors.**` paragraph (up to the next bold-titled
  paragraph or heading): a grouped example (placeholder names allowed), the
  word "reason", and a single-name Quiet row still shown. docs/design-system.md,
  its L2 row: the words "reason" and "profile" (each name links to its own
  profile).
- **Stored check.** `digest_check.py payload` takes a grouped Unconfirmed
  row, and two Unconfirmed rows with different notes; it fails two
  Unconfirmed rows with the same note, and a Quiet row naming two
  competitors.
- **Parity** is run as named: `python3 -I -B
  skills/weekly-digest/digest_check.py parity <md> --rendered <page> --view
  <key>`; a pass is exit 0 with a PASS line. The planted copies change only
  the grouped row's name cell on the page: last name dropped, the invented
  "Quillmere" added after the last name, or the first name swapped for it
  (a planted name is a `.cn` link to its own anchor, like its siblings).
- **Example.** docs/examples/groundline-weekly-digest.md and
  docs/examples/groundline-digest-page.html (its weekly view) show one
  grouped Unconfirmed row with two or more names, none named in another
  row; the page draws as many rows as are stored.
- Not asserted: that a live run writes the grouped row (only a run shows
  that), or the order of names against a real competitor list.

- C1: Unconfirmed competitors that share a reason are stored and drawn as one row or line naming them, on every page kind: the rule is written in templates/digest-template-structure.md and docs/design-system.md, the read layers draw the stored form as is, and the stored check takes the grouped row and fails two Unconfirmed rows sharing a reason.
- C2: The page check (digest_check.py parity) reads the grouped row back and fails if a name is dropped, added or swapped.
- C3: The example weekly digest (stored and page) shows a grouped Unconfirmed row naming two or more competitors, each a `.cn` link to its own profile.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | The Other competitors paragraph of digest-template-structure.md shows a grouped Unconfirmed example, names the reason and keeps a single-name Quiet row; the L2 row of design-system.md names the reason and the profile link; read-layer-adapters.md still draws Other competitors as stored. `digest_check.py payload` on the weekly example with its rows replaced passes a grouped Unconfirmed row and two Unconfirmed rows with different notes, and fails two Unconfirmed rows with the same note and a grouped Quiet row. |
| C2 | test_C2.py | Parity passes on an unmodified copy of the weekly page; it fails with the grouped row's last name dropped, "Quillmere" added, or the first name swapped for it. |
| C3 | test_C3.py | The stored example holds a grouped Unconfirmed row (2+ names), no other Unconfirmed row with its note, no name twice, Quiet rows single; the page draws it once with the same names in order, each `a.cn` to `#<slug>`, Unconfirmed with the alert icon, the same note; row counts match; payload passes. |
