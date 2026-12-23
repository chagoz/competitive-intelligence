# reply-rule-in-system: The reply rule lives inside the system

Written by the test writer from the ticket's brief and criteria only, before
the build. Version 2.34.0 put the reply rule (the worded message is the whole
reply; with none, answer first, at most three lines, 80 words; never say what
was done or checked; "details" to see it) into a `CLAUDE.md` that setup and
every run write into the operator's project. On the 22 Dec runs the app
stored that file as "/CLAUDE.md" or "claude/CLAUDE.md", and no documentation
says a Claude app project reads `CLAUDE.md`. The rule moves into the plugin
as a skill, `skills/reply-rule`, whose description Claude sees in every
conversation where the plugin is installed. No run or setup writes
`CLAUDE.md` any more.

Run a test as `python3 -I -B tests/tickets/reply-rule-in-system/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network, no browser. Tests only read files in
<pr_root>; nothing is written.

Reading chosen (the interface contract the tests are written against):
- **The skill's frontmatter** is the block between a first line `---` and
  the next line `---`. A field is `key: value`; a value may be plain,
  double- or single-quoted (YAML escapes read), continued on indented lines,
  or a `>` / `|` block. The body is everything after the closing `---`.
- **The description carries the rule**: it holds "every reply", "operator",
  "run or not", "whole reply", "answer first" or "answer on the first line",
  "at most three lines", "80 words", "I checked" and "details" (words
  matched case aside, except "80 words" and "I checked", matched exactly),
  and is at most 1024 characters.
- **The body repeats the rule**: it holds "whole reply", "80 words", "I
  checked", "details", and a line that starts with "Why:" once leading
  spaces, list dashes, quote marks and `*`/`_` emphasis are set aside.
- **One owner.** The words after "Why:" on that line (compared as lowercase
  words, punctuation and markdown set aside, at least four words) appear in
  no file under `rules/`, `skills/`, `templates/` or `docs/` other than
  `skills/reply-rule/SKILL.md` and `docs/history.md`.
- **A sentence** is a piece of a line split after ".", "!" or "?" followed
  by a space. **Tells something to be written**: a sentence naming
  `CLAUDE.md` that holds a write verb (write, wrote, written, create, update,
  "up to date", "in place", add, put, replace, in any form) and no negation
  word (no, not, never, nothing, none, "n't", earlier, "as it is"). Any
  sentence naming "reply rule" together with "in place" also counts, with no
  negation allowed (the 2.34.0 update-check sentences).
- **A paragraph** in `rules/operating-rules.md` starts at a line opening
  with its bold title (such as `**Reply rule.**`) and runs to the next line
  opening with another bold title ending in a period, or the next heading.
  Section 11 is the lines from the heading starting `## 11.` to the next
  `## ` heading; section 12 likewise from `## 12.`.
- **The Reply rule paragraph** names `skills/reply-rule`, holds "no file"
  (the system writes no file for it), and has one sentence holding
  `CLAUDE.md`, "earlier" and "as it is" (a `CLAUDE.md` an earlier version
  wrote is left as it is).
- **M18** is, in `rules/language-guidelines.md` Part 4 (from the heading
  starting `## PART 4` to the next `## ` heading), the line starting
  `**M18.` with the lines after it up to the next `**M` line or heading.
- **The guide's old section**: a heading of any level in
  `docs/using-the-system.md` whose text is "Why is there a CLAUDE.md file
  in my project?", case aside.
- Not asserted: that Claude, in a live conversation, follows the skill's
  description (only a conversation shows that), the skill's exact wording,
  or what CHANGELOG.md says.

- C1: A skill skills/reply-rule/SKILL.md (name reply-rule) carries the reply rule in its frontmatter description, at most 1024 characters: every reply to the operator, a run or not; worded text is the whole reply; answer first; at most three lines; 80 words; never say what was done or checked ("I checked"); "details". The body repeats it with a Why line written nowhere else under rules/, skills/, templates/ or docs/ (history.md aside).
- C2: No run or setup writes CLAUDE.md: templates/claude-md-reply-rule.md is gone and named nowhere; no sentence under skills/ or rules/ tells a run or setup to write, create or update CLAUDE.md or to put the reply rule in place; operating-rules.md section 11's Reply rule paragraph names skills/reply-rule, says the system writes no file for it, and says a CLAUDE.md an earlier version wrote is left as it is; section 12's Which runs check no longer mentions the reply rule.
- C3: M18 in rules/language-guidelines.md points to skills/reply-rule and no longer names CLAUDE.md.
- C4: docs/using-the-system.md has no section "Why is there a CLAUDE.md file in my project?", and no doc under docs/ other than history.md tells the operator the system adds a CLAUDE.md file.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | skills/reply-rule/SKILL.md has frontmatter name `reply-rule` and a description of at most 1024 characters holding "every reply", "operator", "run or not", "whole reply", answer first, "at most three lines", "80 words", "I checked", "details"; the body holds "whole reply", "80 words", "I checked", "details" and a Why line of four or more words, whose words are in no other file under rules/, skills/, templates/, docs/ (history.md aside). |
| C2 | test_C2.py | templates/claude-md-reply-rule.md is absent and no file under rules/, skills/, templates/, docs/ (history.md aside) names `claude-md-reply-rule`; no sentence under skills/ or rules/ tells CLAUDE.md to be written, or puts the reply rule in place; section 11's Reply rule paragraph names `skills/reply-rule`, holds "no file", and has a sentence with `CLAUDE.md`, "earlier", "as it is"; section 12's Which runs check holds no "reply rule". |
| C3 | test_C3.py | Part 4's M18 rule contains `skills/reply-rule` and not `CLAUDE.md`. |
| C4 | test_C4.py | using-the-system.md has no heading "Why is there a CLAUDE.md file in my project?"; no sentence in docs/ (history.md aside) names `CLAUDE.md` with a write verb and no negation. |

## Retiring run-messages-whole-reply

Its tests lock the CLAUDE.md design. The gate lets a test-writer pull request
change only one ticket folder and never remove a test that is on main, so its
retirement goes in a companion test-writer pull request on that folder: its
CLAUDE.md tests (C1, C3, C4) become superseded tests that pass, its C2 (the
profiles page's Share this page once message) and harness.py stay as they
are, and its criteria.md says "Superseded by reply-rule-in-system". No other
test under tests/ reads `templates/claude-md-reply-rule.md`.

## Result on main (09cc346)

| Test | Result | Why |
|---|---|---|
| test_C1.py | FAIL | skills/reply-rule/SKILL.md does not exist. |
| test_C2.py | FAIL | templates/claude-md-reply-rule.md exists and is named in operating-rules.md and language-guidelines.md; ci-system-setup step 6 puts the rule in CLAUDE.md, the update-check sentence of the four run skills and section 12's Which runs check put the reply rule in place, M18 says setup writes CLAUDE.md; the Reply rule paragraph names no skills/reply-rule, no "no file", nothing about an earlier CLAUDE.md. |
| test_C3.py | FAIL | M18 names CLAUDE.md and templates/claude-md-reply-rule.md, not skills/reply-rule. |
| test_C4.py | FAIL | using-the-system.md has the section "Why is there a CLAUDE.md file in my project?", which tells the operator to have Claude write into CLAUDE.md. |
