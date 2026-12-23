# thin-week-short-edition: A thin week gives a short edition, an empty week is skipped

Written by the test writer from the ticket's brief and criteria only, before
the build. A week with one or two candidates runs a short edition with what
passed, a week with none is skipped, and the cause is named on the line
under the question, with no option marked. (The first criteria marked a
suggested option by the cause; the owner's decision in setup-asks-only,
2.36.0, is that no option carries a mark, and the tests were corrected.)

Run a test as `python3 -I -B tests/tickets/thin-week-short-edition/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network. Tests read files in <pr_root>; C1, C3
and C4 run the pull request's `skills/weekly-digest/digest_check.py` on
planted sheets and digests written to a temp folder outside <pr_root>, then
removed. Every name used is invented (Groundline world).

Reading chosen (the interface contract the tests are written against, from
the brief's chosen forms):
- **Candidates** are the lettered candidates on the sheet (`**A. claim**`).
  Thin week: 1 or 2. Empty week: 0.
- **Where the rules are written.** Steps 9 and 10 of
  `skills/weekly-digest/SKILL.md` (from `### Step 9` to Phase 2) hold, bold
  marks aside: the thin titles `Two signals for digest #[N].` and `One
  signal for digest #[N].`; the words "one or two" (or "1 or 2", "fewer
  than three") for the thin week; the thin question in a fenced block
  that follows the decision block of `templates/operator-message-blocks.md`
  section 3 and rule M10 (`rules/language-guidelines.md`, Part 4), and
  never the word three; and a prose paragraph that names the cause (the
  market, and setup or search) and says no option is marked. Steps 9-10 also show or state the singular question `Keep
  this one for digest #[N]?` for one candidate, and a paragraph says the
  options continue the candidates' letters: with two candidates they are
  C and D, with one they are B and C (rule M12, a code has one meaning).
  Somewhere in the skill, a fenced block holds the "Fix, then search again"
  follow-up (below). Phase 1 holds the empty-week message in a fenced block in
  the same decision-block form, a paragraph saying a skip writes only the
  run record (it names the run record and a hub row, post options or no
  edition), and a paragraph saying no option is marked in the empty week.
  No option mark such as `(suggested)` is left in Steps 9-10 or Phase 1.
  Neither Steps 9-10 nor Phase 1 holds the old labels `A short edition
  with these [n]` or `Fix it, then scan this week again`. Step 10's gate
  paragraph (the one saying the gate closes) names the thin sheet and its
  set (`[n]`, answer A or short edition).
- **The two blocks, line by line** (bold marks as shown). The thin
  question:

  ```
  **🎯 Keep these [n] for digest #[N]?**
  [One line: Quiet market. | The cause, in a few words.]

  - **[next letter].** Short edition
  - **[letter after].** Fix, then search again

  *No answer: nothing is written. We wait for your reply.*
  ```

  The candidates keep their letters (A, B); the options continue after
  the last one (two candidates: C and D; one candidate: B and C), so no
  reply points to both a candidate and an option (M12). With one
  candidate the question reads `**🎯 Keep this one for digest #[N]?**`.

  The empty-week message:

  ```
  **📭 No edition this week.**
  Nothing new was worth sharing, [start date] to [end date]. [The market was quiet. | The cause, in a few words.]

  - **A.** Skip this week
  - **B.** [Search again | Fix, then search again]

  *No answer: no edition is written. We wait for your reply.*

  Details: reply "details" for [what the readout holds].
  ```

  The "Fix, then search again" follow-up, in either week, non-blank lines
  exactly:

  ```
  **🩹 [The fix, in a few words, such as: Add a page where Claimwise posts dated news, such as their blog].**
  [How to do it, such as: Send us the link, or reply "done" once it's in your competitor list.]
  Once we have it, we search [start date] to [end date] again.
  Or reply "skip" to skip this week.

  *No answer: we don't search again until you reply.*
  ```

  In each: the bold question line first, then one context line (the
  empty week's opens `Nothing new was worth sharing` and says `The market was quiet.`;
  the thin question says `Quiet market`),
  exactly these two options (lettered as shown), each line opening with `- `, labels of
  five words or fewer (each alternative of the empty week's B), the cause on the context line and never inside a
  label, no option carrying a mark such as ` *(suggested)*` (M10), the
  silence line as shown, which says what waits (M11), and in the empty
  week the Details line (opening `Details: reply "details" for `) last (M6,
  so the failures behind it can be read, M3). No block holds an em dash.
- **Rule M17.** In `rules/language-guidelines.md`, Part 4, rule M17 has a
  line saying a thin-week sheet (one or two candidates) shows every
  candidate in full.
- **Template.** `templates/digest-template-structure.md` shows the headings
  `## 🎯 Two things to remember`, `## 🎯 One thing to remember` and `##
  🎯 Three things to remember`, and no longer says "Not two" or that
  Section 2 "is exactly three items and is called" Three things.
- **Thin sheet as planted.** Title `**🎯 Two signals for digest #12.**`
  (or One signal), the unchanged health line (`2 signals found, 1 December
  to 7 December. Weak run: a quiet market.`), each candidate with its six
  fields, dividers between them, then the brief's question with [n] written
  as a digit and the options lettered after the candidates. Two
  candidates (A, B): `**🎯 Keep these 2 for digest #12?**`, the context
  line `Quiet market.`, `- **C.** Short edition`, `- **D.** Fix, then
  search again`. One candidate (A): `**🎯 Keep this one for digest #12?**`,
  `2 groups not read.`, `- **B.** Short edition`, `- **C.** Fix, then search
  again`. Then `*No answer: nothing is written. We wait for your reply.*`,
  with no option marked, and the
  Details line. The `- **C.**` style option lines are answer options, not
  candidates.
- **Checks.** `digest_check.py sheet <file>` passes a 2-candidate and a
  1-candidate thin sheet and a 3-candidate sheet in the pick form; it fails
  a thin sheet asking "Which three" and "Reply with three letters", a 1- or
  2-candidate sheet opening `Pick three signals to lead digest #12.`, and a
  3-candidate sheet with the thin title, a 2-candidate thin sheet whose
  options are lettered A and B (they clash with the candidates), and a
  2-candidate thin sheet asking `Keep this one` (accepted only with one
  candidate). `digest_check.py payload <file>`,
  run on the weekly example `docs/examples/groundline-weekly-digest.md`
  with its lead section retitled and cut to its first items, passes a
  title word that matches the item count (One 1, Two 2, Three 3) and fails
  Three with 2, Two with 3 and One with 2. An item is a line opening with
  `**` in the section.
- **Docs.** `docs/using-the-system.md`: one heading-to-heading section
  names the thin week, the short edition, the empty week (no signal, zero
  signals, no edition or nothing passed) and skipping; every sentence that
  says the system logs reactions also says "automated".
  `docs/setup-guide.md`, Getting updates: a paragraph names the weekly
  digest, "after", and the improvements message (or the suggestions).
- Not asserted: that a live run counts its candidates right or names the
  right cause (only a run shows that), or the exact wording of the
  sentences around the forms.

- C1: On a week with one or two candidates, every candidate is shown in full (M17) and the operator is asked, in a decision block that follows the message rules (M10, M12), to keep those [n] (`Keep these 2`, or `Keep this one` for one) for a short edition or to fix and scan the week again, never to pick three, the options lettered after the candidates (two candidates: `- **C.** Short edition`, `- **D.** Fix, then search again`; one: `- **B.** Short edition`, `- **C.** Fix, then search again`), with the cause on the context line and no option marked (owner's decision, setup-asks-only).
- C2: On a week with no candidate, no edition is written: the operator gets one message, a decision block that follows the message rules (M10, M11, M6), to skip the week (`- **A.** Skip this week`) or fix and scan it again (`- **B.** [Search again | Fix, then search again]`), saying what waits on silence and ending on the Details line, with no option marked, and skipping writes only the run record. Choosing "Fix, then search again" gets one fixed follow-up block (`**🩹 [The fix, in a few words, ...].**`) that says what silence does.
- C3: A short edition holds exactly the kept items under a section titled by their count (One thing / Two things to remember), and the gate closes on that set.
- C4: The checks catch a regression: the sheet check fails a thin sheet that asks for three letters, opens "Pick three" or marks an option, and the payload check fails a section title whose count word does not match its items.
- C5: An operator reading docs/using-the-system.md learns what happens in a thin week and an empty week, and the docs no longer say the weekly run opens with the update line or that the system logs reactions after you post.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | Steps 9 and 10 of the weekly skill name the thin week, hold the thin titles, the singular `Keep this one for digest #[N]?`, and the thin question as the decision block above (`**🎯 Keep these [n] for digest #[N]?**`, a context line, `- **[next letter].** Short edition`, `- **[letter after].** Fix, then search again`, the silence line) in a fenced block that never says three, a paragraph naming C and D (two candidates) and B and C (one), drop the old labels, mark no option, and a paragraph names the cause and says no option is marked. Rule M17 says a thin-week sheet (one or two candidates) shows every candidate in full. The sheet check passes a 2-candidate thin sheet (`Keep these 2`, `- **C.** Short edition`, `- **D.** Fix, then search again`, `Quiet market.`) and a 1-candidate one (`Keep this one`, `- **B.** Short edition`, `- **C.** Fix, then search again`, `2 groups not read.`), no option marked. |
| C2 | test_C2.py | Phase 1 of the weekly skill holds the empty-week message as the decision block above (`**📭 No edition this week.**`, a context line opening `Nothing new was worth sharing`, `The market was quiet.`, `- **A.** Skip this week`, `- **B.** [Search again | Fix, then search again]`, `*No answer: no edition is written. We wait for your reply.*`, then a line opening `Details: reply "details" for ` last, no three, no option marked), drops the old labels, a paragraph saying a skip writes only the run record, and a paragraph saying no option is marked in the empty week. The skill holds the fenced follow-up `**🩹 [The fix, in a few words, such as: Add a page where Claimwise posts dated news, such as their blog].**` / `[How to do it, such as: Send us the link, or reply "done" once it's in your competitor list.]` / `Once we have it, we search [start date] to [end date] again.` / `Or reply "skip" to skip this week.` / `*No answer: we don't search again until you reply.*`. |
| C3 | test_C3.py | The template shows the One, Two and Three headings and drops "Not two" and "exactly three items"; Step 10's gate closes on the thin set; the payload check passes the example with three items and planted Two with two and One with one. |
| C4 | test_C4.py | The sheet check passes 2- and 1-candidate thin sheets (options C and D, B and C) and a 3-candidate pick sheet, and fails a thin sheet asking for three letters, 2- and 1-candidate sheets opening "Pick three", a 3-candidate sheet with the thin title, a 2-candidate thin sheet with options lettered A and B, a 2-candidate thin sheet asking "Keep this one", and a 2-candidate thin sheet with `Short edition *(suggested)*`. The payload check passes Two with two items and fails Three with two, Two with three and One with two. |
| C5 | test_C5.py | docs/using-the-system.md has one section on the thin and the empty week and no sentence saying the system logs reactions unless posting is automated; docs/setup-guide.md, Getting updates, says the weekly digest shows the update line after the digest, in the improvements message. |
