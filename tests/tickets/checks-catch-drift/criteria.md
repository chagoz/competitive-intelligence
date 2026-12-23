# checks-catch-drift: Checks catch a worded message, a mark or a rule line that drifts

Written by the test writer from the ticket's value and acceptance criteria,
before the build. A worded message, a Talk or Implement mark or a rule line
that drifts fails a check before release, instead of reaching an operator.
Today each of these can drift unseen: the first-digest capture's
already-shared result (Message 5) drops the ⚠️ line of the one worded result
and names no template; a one-line worded message (no bold title) cannot be
named in a capture; a template change is checked against no capture unless the
capture changed too; no check counts M16's 80 words; parity passes a digest
page that drops or flips a lone Talk or Implement mark; and a rule line passes
whatever its id.

Run a test as `python3 -I -B tests/tickets/checks-catch-drift/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network, no browser. Every script a test runs is
<pr_root>'s own copy (or a copy of <pr_root>), started as `python3 -I -B`.
Captures, event files, changed-file lists and repo copies are written to a
temp folder outside <pr_root>, removed at the end; nothing in <pr_root> is
written. Every name, link and number is invented (Groundline, Cyclometric,
Inkhaus, Claimwise, Sorrel, digest #7, pages.example.com).

Reading chosen (the interface contract the tests are written against):
- **Captures and named templates** stay as message-check-report set them: a
  message starts at a heading beginning "Message" or a `<!-- Message ... -->`
  comment, and may name its worded message at its end, `template: <path>,
  <title>`. A FAIL line of check-messages is an output line holding `FAIL`
  (the `[ ]` checklist aside); a pass is exit 0 with no FAIL line.
- **The already-shared result (C1).** In
  `tests/captures/first-digest-result-first.md`, the message whose heading
  says the page is "already shared" names a template. Its file holds a
  fenced block with that title (as below) that has no ⚠️ line: a worded
  message of its own, not the ⚠️ block with a line left out. Its title and
  where it lives are the builder's (a second "Digest #[N] is ready." block
  next to the first is fine: a message fits when it fits one block of that
  title). The capture passes; the same with a paragraph added fails naming
  M18.
- **Naming a one-line worded message (C2), the first-words form.** `<title>`
  names a fenced block when the block's first non-blank line, emoji, `*`,
  `_` and outer spaces set aside and case ignored, equals `<title>` **or
  begins with it**, followed by a space, a punctuation mark or the line's
  end. The tests name a one-line message by the words of its first line
  before its first `[placeholder]` or sentence end, at most six words and at
  least three: `template: rules/operating-rules.md, Here is your`. The
  existing full-title form keeps working. A message whose heading names a
  template opens with that template's own first line, so it is not held to
  M1's bold first line (M1 still applies to a message naming no template).
  The blocks tested, found by a phrase they hold: the one-off format
  hand-over (rules/operating-rules.md, "one-time copy"), the edition already
  on the page (rules/operating-rules.md, "already on your page"), the short
  message's Fixed shape (templates/slack-message-template.md, first line
  "Competitive Intelligence Digest #[N]"), and, while it is there, the
  already-shared share line (skills/weekly-digest/SKILL.md, first line "Your
  editions live in"). Filled, each passes; with a sentence added after its
  first line, or a paragraph of two sentences added at the end, each fails
  naming M18. A placeholder stands for text that ends no sentence inside it
  unless its own words end a sentence (a `.`, `!` or `?` followed by a space
  or the placeholder's end): a dot inside a file name, as in "[💬 Line to us,
  in the intent set in configuration.md, or nothing]", ends no sentence, so
  that placeholder stands for one sentence at most.
- **A changed template (C3).** `scripts/run-checks.py --base <b> --pr <p>
  --changed <list>` runs check-messages on every capture under
  `tests/captures/` that names a template file in the changed list, not only
  on changed captures (checking every capture on every run is fine too).
  When one fails, a FAIL line, or one of the `     |` output lines under it,
  names the capture's file name. The test edits, in a copy of <pr_root>,
  every block titled as the capture's first named template (one line added
  after the title line) and lists only that template file as changed.
- **M16, 80 words (C4).** check-messages fails a short message over 80
  words with a FAIL line naming M16. Words: every whitespace-separated token
  holding a letter or a digit, in the message's lines after the existing
  removals (reviewer notes, operator replies, fenced blocks such as a
  ready-to-paste post), the bold first line included. Lines quoted from the
  operator's files are Markdown quote lines, starting with `>`, and are not
  counted. The pick sheet is not counted: a message whose heading holds
  "pick sheet" (case aside); recognising it by its content as well is fine.
  80 words passes, 81 fails.
- **A lone Talk or Implement mark (C5).** `python3 -I -B
  skills/weekly-digest/digest_check.py parity <source> --rendered <page>
  --view <view key>` on the Groundline example
  (docs/examples/groundline-weekly-digest.md against
  docs/examples/groundline-digest-page.html, the view holding the
  Cyclometric entry) exits 1 when the page drops the Cyclometric entry's
  lone mark (its `class="meta"` element, which holds only Talk or
  Implement), when the page draws the other mark, and when the source
  carries the other mark on its lone mark line; the unchanged example passes.
  The script embedded in skills/weekly-digest/SKILL.md (the ```python block
  under `## Check script`) stays identical to digest_check.py.
- **Real rule ids (C6).** `python3 scripts/pr-context.py rules <event
  file> <changed file>` (operator-text-rule-lines' contract) also fails,
  exit 1 with a FAIL line holding the id, any rule line whose id is not a
  real writing rule. Real: an id rules/language-guidelines.md defines as a
  bold `**<id>.` at the start of a line (M1 to M18, U1 to U3 today), or the
  title of one of its headings (such as `Sentence shape`), case aside; an
  id listing several with commas (`M8, U1`) is real when each is. No
  operator text changed stays green whatever the lines.
- Not asserted: the title and wording of the already-shared worded message;
  the wording of any FAIL line beyond the rule or name it holds; how table
  rows, option lines and grouped failure lines (M3) count toward M16 (the
  fixtures hold none; the real capture and the check's own pass cases must
  still pass); the order of run-checks' lines; how the parity check tells a
  dropped mark from a flipped one.

- C1: A message that reports a page was already shared fits a worded message of its own, and the check passes it; one paragraph added fails.
- C2: Every one-line worded message can be named in a capture, and the check holds a capture to it.
- C3: A change to a worded message fails any capture that no longer fits it, even when the capture itself did not change.
- C4: A short message over 80 words fails the message check, quoted lines and the pick sheet aside.
- C5: A digest page that drops or flips a lone Talk or Implement mark fails the page parity check.
- C6: A rule line that names no real writing rule fails the rule-lines check.

## Fixtures

- `fixtures/c4/`: one message each, otherwise clean on main's count checks.
  `fail-81-words.md` (81 words), `fail-over-80-two-paragraphs.md` (79 plus a
  22-word paragraph), `fail-quote-unmarked.md` (57 words plus the 40 quoted
  words as a plain paragraph); `pass-79-words.md`, `pass-80-words.md`,
  `pass-quoted-lines.md` (57 words plus a 40-word `>` line),
  `pass-ready-to-paste-post.md` (53 words plus a fenced 55-word post),
  `pass-pick-sheet.md` (a pick sheet of four candidates, well over 80 words).
  test_C4.py checks each fixture's own count before running the check.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | The capture's already-shared message names a template; its file holds a block of that title with no ⚠️ line; the capture passes; a copy with one paragraph added to that message fails naming M18. |
| C2 | test_C2.py | For each one-line worded message (Word-file hand-over, already on your page, the short message's Fixed shape, and the SKILL.md share line while present): a capture naming it by its first words, filled, passes; with a sentence added after the first line, and with a paragraph added, it fails naming M18. |
| C3 | test_C3.py | On a copy of <pr_root>, run-checks with only the named template file changed: unchanged, no FAIL line names the capture; with a line added after the title of each block of that title, exit 1 and a FAIL line (or its output lines) names first-digest-result-first.md. |
| C4 | test_C4.py | The c4 fail fixtures exit 1 naming M16; the pass fixtures (79, 80, a `>` quote, a fenced post, a pick sheet) exit 0. |
| C5 | test_C5.py | Parity passes the unchanged Groundline example; fails with Cyclometric's lone meta mark removed, with it flipped on the page, and with it flipped in the source; SKILL.md's embedded check script equals digest_check.py. |
| C6 | test_C6.py | `looks good`, `M99`, `U7`, `M8` beside `M99`, and `M8, M99` pass lines are red naming the unknown id; `M8`, `U3`, `` `M1` ``, `Sentence shape`, `M8, U1` and `m8` are green; `looks good` on a scripts/-only change is green. |

## Result on main (1ae39a7)

| Test | Result | Why |
|---|---|---|
| test_C1.py | FAIL | Message 5's heading names no template, and with a paragraph added the capture still passes. |
| test_C2.py | FAIL | A title must equal the whole first line, so "Here is your" names no block ("the named template is not found"); each filled message also fails M1 on its first line. |
| test_C3.py | FAIL | run-checks checks only changed captures: "PASS check-messages: no capture changed", result green, though the capture no longer fits its template. |
| test_C4.py | FAIL | No word count: the 81-word, 101-word and 97-word messages pass. |
| test_C5.py | FAIL | Parity passes the page with Cyclometric's mark removed, flipped on the page, and flipped in the source. The SKILL.md copy already matches. |
| test_C6.py | FAIL | Every rule line counts whatever its id: `looks good`, `M99`, `U7` and `M8, M99` pass lines are green. The green cases already pass. |
