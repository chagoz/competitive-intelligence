# digest-store-format: The weekly digest stores each part in the one form its component shows

Written by the test writer from the ticket's brief and criteria only, before
the build. Goal: the stored digest (the plain Markdown file a run writes)
already holds each part in one fixed form, so a page shows it as it is and
never guesses by matching words. Run a test as
`python3 -I -B tests/tickets/digest-store-format/test_Cn.py <pr_root>` (exit 0
pass, 1 fail). harness.py is shared code, not a test. Standard library only,
no network: the tests read files in <pr_root>; only test_C10.py writes, into a
temp folder it makes and removes.

Reading chosen (the assumptions the tests make):
- **The files read:** `templates/digest-template-structure.md` (the
  template), `rules/language-guidelines.md`, `skills/weekly-digest/SKILL.md`,
  `skills/weekly-digest/digest_check.py` and the example stored digest
  `docs/examples/groundline-weekly-digest.md`. C1 reads every .md, .html and
  .txt file under `docs/`.
- **A section** of the example is the text under a `## ` heading up to the
  next level 1 or 2 heading, found by name with emoji and bold ignored. The
  Next week watch list also ends at the first divider or at the What's for us
  line, since the closing lines follow it.
- **A line stripped** has list, table and quote markers, bold, italic,
  backticks and emoji taken off. Table header rows and `|---|` rows are never
  content rows. A grey line is a line wholly in italic.
- **The page title** is the example's `# ` line that holds "Competitive
  Intelligence Digest". **The opening subtitle** is the first line under it
  that is not blank and not a divider.
- **An item title** is a `###` heading, the first bold span of a line opening
  with bold, or a numbered list line. Callout (quote) lines and grey lines are
  not titles.
- **Fixed words are strict, the wording around them is not.** Open, Closed,
  Quiet, Unconfirmed, the five gap openings, the three opportunity kinds and
  "Other competitors" must be written exactly, with their capital first
  letter. A template statement is found by its key words and a negation (no,
  not, never, without), not by a fixed sentence.

- C1: No document under docs/ (docs/history.md and CHANGELOG.md excepted) shows a person's signature stamp such as "[Your name] x Claude" or "Prepared by".
- C2: The opening subtitle of a weekly digest carries no emoji: digest-template-structure.md says so, and the opening subtitle of docs/examples/groundline-weekly-digest.md has none.
- C3: Item titles in a digest carry no number and no closing full stop: in the template's stated form and in every item title of the example digest (Three things to remember, This week in AI, Regulation watch, Opportunities).
- C4: Follow-up tracker rows are stored one row each, each opening with its status word for readers, Open or Closed, Open rows before Closed; no other status word (Still open, Escalating, Resolved, awaiting) is a reader status in the template or the example.
- C5: Quiet and unconfirmed competitors are stored at the end of Competitor pulse under the label "Other competitors", one row each: the name, the word Quiet or Unconfirmed, and a short note. Template and language-guidelines say so; the example digest shows at least one such row.
- C6: Every gap line is stored in one form, opening with one of: Not scanned, Stopped early, Could not be read, Not confirmed, Missing. The digest template and language-guidelines define this form.
- C7: Each opportunity stores its kind on its own line before its title, one of: Sales point, Content angle, Product signal. Template says so; every opportunity in the example has one.
- C8: Each Next week watch list row stores the competitor or topic as a bold title, with what to watch on its own line under it. Template says so; the example follows it.
- C9: The weekly page title stores no date: `Competitive Intelligence Digest #[N]` in the template, the skill and the example; a Flash Report title is `Flash Report: [the question]` with no date in the skill.
- C10: skills/weekly-digest/digest_check.py in payload mode exits 1 on a digest that breaks any of the forms in C2 to C9, and exits 0 on the example digest run as: python3 digest_check.py payload <example>. The SKILL.md copy and the .py file are identical.
- C11: A live weekly run on the real test dataset writes these forms. [kit]

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | No line of a .md, .html or .txt file under docs/ (docs/history.md skipped) holds "[Your name]", a name joined to Claude by "x" or "×" ("Someone x Claude"), or "Prepared by" (any case) that is not inside quotes or backticks. A quoted "Prepared by" is a rule naming the stamp and is allowed. |
| C2 | test_C2.py | The template has a line naming the opening subtitle (or opening line) with "emoji" and a negation, and no line naming it puts an emoji or "emoji" in it without a negation. The example's opening subtitle holds no emoji. |
| C3 | test_C3.py | One template paragraph or line names titles and says, with negations, no number (or "unnumbered") and no full stop (or period). In the example's four sections every item title has no leading number (after any emoji such as the flame) and no closing full stop; Three things to remember shows at least one title. |
| C4 | test_C4.py | Every content line of the example's Follow-up tracker (grey lines skipped) opens with Open or Closed, at least one row, no Open after a Closed; the section holds none of Still open, Escalating, Resolved, awaiting. The template has a line naming the tracker or a status with Open and Closed, and every template line holding one of the four old words also holds a negation. |
| C5 | test_C5.py | Template and language-guidelines each hold "Other competitors", "Quiet" and "Unconfirmed". The example's Competitor pulse has a line that is the label "Other competitors" (bold, italic, heading or a colon all fine), no heading after it, and every content line after it is a row holding Quiet or Unconfirmed with a name before and a note (three or more letters) after; at least one row. |
| C6 | test_C6.py | Template and language-guidelines each have one paragraph (a whole table or list counts as one) holding all five openings, exactly written, with "gap" in it or in the nearest heading above it. |
| C7 | test_C7.py | The template names Sales point, Content angle and Product signal. In the example's Opportunities every item title has, as the nearest non-blank line above it, a line that is exactly one kind (bold, italic or a colon allowed); at least one opportunity, as many kind lines as titles. |
| C8 | test_C8.py | One template paragraph or line names the watch list, "bold" and "own line" (or line under, line below, next line, under it, below it). In the example's watch list every content line is a title line wholly one bold span (a trailing backslash line break allowed) or the one watch line right after it, not opening with bold; at least one row. |
| C9 | test_C9.py | Template and SKILL.md hold `Competitive Intelligence Digest #[N]`, never followed by a separator and a date ([Date], a digit or a month name). The example's title line is "# Competitive Intelligence Digest #N" and nothing else. SKILL.md holds `Flash Report: [...]`, never followed by a date. |
| C10 | test_C10.py | The ```python block under "## Check script" in SKILL.md equals digest_check.py. Payload mode, with no other flag, exits 0 on the example. Thirteen fixtures built from the PR's example, one change each, all exit 1: emoji in the subtitle; a number on, and a full stop after, the first Three things title; "Still open" as a tracker status; a Closed row before an Open row; the Other competitors label removed; a row's Quiet or Unconfirmed replaced; a gap line in another form ("*Sorrel's careers page could not be read this week.*" at the end of Regulation watch); an opportunity's kind line removed, and replaced with an unknown kind; a watch list title joined with its watch line, and written without bold; a date added to the page title. A fixture the example gives no part for is a failure. |
| C11 | none, [kit] | Needs a live run on private data; left to the test kit. |
