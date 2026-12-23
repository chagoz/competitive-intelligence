# message-check-strict: a broken countable message rule in a skill or template blocks the merge

Written by the test writer from the ticket's brief and criteria only, before
the build. `scripts/check-messages.py` gains a skills mode that reads the
message blocks written in the skills and templates, and the label rule
(M10) and the code rule (M12) fail instead of warning, in both modes.

Run a test as `python3 -I -B tests/tickets/message-check-strict/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network. Every test works on copies of
<pr_root> in a temp folder outside <pr_root>, removed at the end; C6 and C7 also
runs the check on <pr_root> itself, read only. Every name used is invented
(Groundline world: Claimwise, Example Pay, Sample Group, Exemplo).

Reading chosen (the interface contract the tests are written against, from
the brief):
- **Skills mode** is `python3 <copy>/scripts/check-messages.py --skills
  <copy>`. Planted cases run on a copy with every `skills/*/SKILL.md` and
  `templates/*.md` removed, then `skills/x/SKILL.md` or `templates/x.md`
  planted, so only planted blocks count. A block is a fenced block holding
  an option line `**A.** label`, with or without a leading `- `.
- **Capture mode** is `python3 <copy>/scripts/check-messages.py
  <capture>` on a planted capture: `## Message 1`, a bold question, the
  options, a `*No answer: ...*` line.
- **A FAIL line** is an output line holding `FAIL`. In skills mode it names
  the file as `skills/x/SKILL.md` or `templates/x.md` and a line number from
  the fault block's opening fence to its closing fence (the option line,
  or the block). Where a rule is named in the brief (M10, M11, M12), the
  FAIL line holds it.
- **Method names** are read from the line holding `Method names allowed as
  labels:` in `rules/language-guidelines.md`. To plant a name, the test
  adds `Where buyers move next after the demo` to that line in the copy, in front of the
  first name and in the same form (same quoting, same separator).
- **run-checks** is run as the workflow runs it: `python3
  <base>/scripts/run-checks.py --base <base> --pr <pr> --changed <list>`.
  The skills line is a line starting `PASS` or `FAIL` that says "skill",
  apart from the capture line.
- **The emoji list** is every table row under the `THE EMOJI SYSTEM`
  heading of `rules/language-guidelines.md` whose first cell is an emoji.
  Emoji are compared without the variation selector U+FE0F. To plant one,
  the test adds a row under the separator of the first table there.
- **Changelog mode** is `python3 <copy>/scripts/check-messages.py
  --changelog <copy>`, reading `<copy>/CHANGELOG.md`. Its FAIL line names
  CHANGELOG.md, the headline's line number and the word "emoji".
- **Approved wording** (C6) is from the owner's drafts of 14 December.
  Example values (a topic name, a company name, a count) may be written
  as placeholders, so the tests assert only wording that is not an
  example value; "Follow Sample Group instead" may read "Follow
  [placeholder] instead". Text is compared with U+FE0F removed and a
  curly apostrophe read as straight.
- Not asserted: the wording of a FAIL line beyond file, line and rule; how
  the old lines are reworded or where their explanation goes; which
  script holds the method-name list reader.

- C1: `scripts/check-messages.py --skills <root>` checks every fenced block holding an option line in `<root>/skills/*/SKILL.md` and `<root>/templates/*.md`, prints one FAIL line per fault with file and line, and exits 1 on any fault, 0 when clean.
- C2: In skills mode and capture mode, M10 fails (exit 1) on an option label of more than five words (a placeholder in brackets counted as one word); a label of four or five words passes, and a colon in a label no longer fails. A label that is exactly a method name listed on the "Method names allowed as labels:" line of rules/language-guidelines.md, read from that file, may be longer; an unlisted one fails. No option carries a mark (owner's decision, setup-asks-only): a label marked `*(suggested)*` or `(suggested)` fails M10.
- C3: In skills mode, a block with options and no line starting `*No answer` fails (M11), and a block with a suggested mark fails (M10), one mark or more (owner's decision, setup-asks-only: no option carries a mark).
- C4: In skills mode and capture mode, M12 fails on a line holding a joint code such as 1A or 2B and no other word; a code with a label word on the same line passes.
- C5: scripts/run-checks.py runs the skills mode on the pull request's copy on every pull request, reports it on its own line, and a fault there makes the run red.
- C6: The repo passes skills mode; rules/language-guidelines.md's emoji tables list the eight new emoji with their meanings (📉 quiet market, 📭 no edition this week, 🩹 a fix you can make, 🧩 a missing piece, 🔗 sources and websites, 🎚️ tune a topic you watch, 🏷️ a company's name or owner changed, ✏️ a correction); the weekly-digest, competitive-mission and slack-message-template files hold the owner-approved title lines and answer labels of 14 December; the old labels "Track as one", "Merge them", "Widen the watch", "Keep it as is" and the old option lines (competitive-mission "Go without it ...: the report names the gap", weekly-digest "Use some: ...", the slack template intent options "Question (default): ...", "Who it touches: ...", "Action: ...", "None: ...") are gone; "What buyers will hear" stays as a listed method name; and the existing check-messages fixtures keep their results.
- C7: Emoji must be on the emoji list, read from the tables under THE EMOJI SYSTEM in rules/language-guidelines.md. Skills mode fails, with a FAIL line holding the word "emoji", when a message block's bold title line opens with an emoji that is not on the list, and passes when it is (an emoji planted in the copy's table passes). `scripts/check-messages.py --changelog <root>` (its own mode, not the skills mode) fails, with a FAIL line holding "emoji", when an update headline of `<root>/CHANGELOG.md` (`` `x.y.z` · date. **headline** ``) holds an emoji not on the list, and passes otherwise, the repo's own CHANGELOG.md included.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | A clean planted skill (dash options) and template (no dash) give exit 0 and no FAIL line. A skill with two fault blocks (7- and 6-word labels) and one clean block, and a template with one fault block (7-word label), give exit 1, exactly two FAIL lines naming skills/x/SKILL.md (one inside each fault block) and one naming templates/x.md (inside its block). |
| C2 | test_C2.py | Skills mode passes `Keep the old plan` (4 words), `Keep the plan for Claimwise` (5), `Keep [the competitor name] as it is` (5, placeholder one word) and `Go: now` (colon); it fails with M10 at the block `Keep the old plan for Claimwise` (6), `Keep [the competitor name] as it is now` (6), the unlisted `Where buyers move next after the demo` (7), which passes once listed, and `Keep the plan` marked `*(suggested)*` or `(suggested)`. Capture mode: the same with exit codes and an M10 FAIL line. |
| C3 | test_C3.py | A block with no No answer line fails with M11, a block with two suggested marks or with one fails with M10, the same block with no mark and a No answer line passes. |
| C4 | test_C4.py | Skills mode fails with M12 at the block on a line `1A, 2B.` and on a line `2B`, and passes `1A keeps Claimwise, 2B drops Example Pay`; capture mode fails `1A, 2B.` with M12 and passes the labelled line. |
| C5 | test_C5.py | run-checks on a clean copy prints a PASS line for the skills mode; on a copy with a planted 6-word label it exits 1 with a FAIL line saying "skill" whose output names x/SKILL.md, whether the changed list holds the skill or only docs/checks.md. |
| C6 | test_C6.py | Skills mode on the repo exits 0 with no FAIL line; the emoji tables have rows for 📉 📭 🩹 🧩 🔗 🎚️ 🏷️ ✏️ whose Means cell holds their meaning's key words; the weekly skill, mission skill and slack template hold the approved strings listed in the test (such as "📉 Your market has been quiet for", "Follow Sample Group instead", "Follow both as one company", "✏️ We renamed two labels", "Refocus the", "Suggest a replacement for", "you never picked it to lead your digest", "📭 No edition this week", "🩹 [The fix", "🧩 We can't fully compare you with", "How should your weekly team post end?"); "Track as one", "Merge them", "Widen the watch", "Keep it as is" and the six old option labels are gone; `What buyers will hear` stays an option in the weekly skill and is on the method-name line; every check-messages fail case exits 1 with its expect.txt text and every pass case exits 0. |
| C7 | test_C7.py | Skills mode fails a block titled `**🦄 ...**` with a FAIL line naming skills/x/SKILL.md, "emoji" and a line in the block, passes `**🗺️ ...**`, and passes 🦄 once planted in the copy's emoji table. `--changelog <copy>` fails a planted headline holding 🦄 (at its start or inside) with a FAIL line naming CHANGELOG.md, "emoji" and its line, passes 🧭, passes 🦄 in the text after a clean headline, passes 🦄 once planted, and passes on the repo's own CHANGELOG.md. |
