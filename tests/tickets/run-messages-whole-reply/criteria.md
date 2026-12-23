# run-messages-whole-reply: Run messages carry nothing but the message

Superseded by reply-rule-in-system

The reply rule no longer lives in a `CLAUDE.md` the runs write: it is the
skill `skills/reply-rule` (tests/tickets/reply-rule-in-system). test_C1.py,
which locked the CLAUDE.md design, now asserts nothing and passes;
test_C3.py keeps only its M4 part and test_C4.py only its changelog
check; test_C2.py (the profiles page's Share this page once message) and
harness.py are unchanged. The reading
below is the 2.34.0 contract, kept for the record.

Written by the test writer from the ticket's brief and criteria only, before
the build. The operator reads only the message the run was designed to show:
Claude stops adding its own report around a worded message ("I checked the
page and it matches", what it did). The fix is a section in the project's
`CLAUDE.md` file, which Claude reads as standing instructions in every
conversation. Every run makes sure that section is there, with no step for
the operator. The profiles page's "Share this page once" message gets its own
words.

Run a test as `python3 -I -B tests/tickets/run-messages-whole-reply/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network, no browser. Tests only read files in
<pr_root> and run its `scripts/check-messages.py`; nothing is written.

Reading chosen (the interface contract the tests are written against):
- **A fenced block** is the lines between an opening fence (three or more
  backticks or tildes, an info string allowed) and the matching closing
  fence. Its first line and second line are its first two lines that are not
  blank.
- **The template.** `templates/claude-md-reply-rule.md` holds a fenced block
  whose first line is exactly `## How you reply to me` and whose second line
  is an HTML comment (`<!-- ... -->`) containing `reply rule v` followed by
  a number, such as `<!-- reply rule v1 -->`. In that block: a line with the
  words "whole reply" (the worded message is the whole reply); the text
  "80 words"; a line containing "I checked" (the line forbidding telling what
  was done or checked); a line that starts with "Why:" once leading spaces,
  list dashes, quote marks and `*`/`_` emphasis are set aside.
- **One owner.** The words after "Why:" on that line (compared as lowercase
  words, punctuation and markdown set aside, at least four words) appear in
  no file under `rules/`, `templates/` or `skills/` other than the template.
- **A paragraph** in `rules/operating-rules.md` starts at a line opening
  with its bold title (such as `**Reply rule.**`) and runs to the next line
  opening with another bold title ending in a period (`**...**.` form, such
  as `**Adding an edition on a Claude Artifact.**`) or the next heading.
  Section 11 is the lines between the heading starting `## 11.` and the
  heading starting `## 12.`; section 12 runs from `## 12.` to the next `## `
  heading.
- **The Reply rule paragraph** (section 11) contains `CLAUDE.md` and
  `templates/claude-md-reply-rule.md`; says the file is created when missing
  and the section added when missing (the words "creat...", "add..." and one
  of "missing", "absent", "does not exist", "has no", "lacks", "not there");
  contains "never" (nothing else in the file is changed); and contains "M4"
  or "no message".
- **Which runs check.** Section 12's `**Which runs check.**` paragraph
  contains "Reply rule".
- **The share messages.** Section 11 holds at least two fenced blocks whose
  first line is `**📤 Share this page once**`. One contains "edition". Another
  contains "competitor profile" and "select ••• next to its name, then
  Share", its last non-blank line starts with "ℹ️" and contains "You never
  share it again.", and nowhere contains the word "edition" or "editions"
  (any case). The message check is run as `python3 -I -B
  scripts/check-messages.py --skills <pr_root>` and must exit 0.
- **The message rules.** In `rules/language-guidelines.md`, Part 4 is the
  lines from the heading starting `## PART 4` to the next `## ` heading or
  the end. A rule there is its line starting `**Mn.` with the lines after it
  up to the next `**M` rule line or heading. The M18 rule contains
  `CLAUDE.md` and `templates/claude-md-reply-rule.md`. The M4 rule's first
  line (its run-log-only list) contains the word "passed".
- **The guide.** In `docs/using-the-system.md`, a section is a heading with
  the lines after it up to the next heading. Some section contains
  `CLAUDE.md` and in that same section: a word starting "add" (the system
  adds it), a word starting "edit", "change" or "write" (the operator may
  edit), and one of "around", "rest", "else", "own", "other" (around the
  section). The changelog check is run as `python3 -I -B
  scripts/check-messages.py --changelog <pr_root>` and must exit 0.
- Not asserted: that a live run writes the section into a real `CLAUDE.md`
  (only a run shows that), or that Claude then keeps its replies to the
  message (only a conversation shows that).

- C1: The reply rule has one owner and every run puts it in place: templates/claude-md-reply-rule.md holds the CLAUDE.md section as a fenced block (heading, versioned marker, the worded message is the whole reply, 80 words, no telling what was done or checked, a Why line); rules/operating-rules.md section 11 has a Reply rule paragraph saying every run creates the file or adds the section when missing, never changes anything else in it, and shows nothing in a message; section 12's Which runs check names the Reply rule; the block's Why line is written in the template only.
- C2: The profiles page has its own worded Share this page once message in rules/operating-rules.md section 11, beside the editions one, with no word "edition", and `scripts/check-messages.py --skills` passes.
- C3: The message rules name the reply rule: rules/language-guidelines.md Part 4 has M18 naming `CLAUDE.md` and pointing to `templates/claude-md-reply-rule.md`; M4's run-log-only list includes checks that passed.
- C4: docs/using-the-system.md says the system adds a section to `CLAUDE.md` and the operator may edit around it; `scripts/check-messages.py --changelog` passes.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | Superseded: asserts nothing, passes. Was: the template's fenced block opens with `## How you reply to me` and a `reply rule v<n>` comment, and holds "whole reply", "80 words", an "I checked" line and a Why line; section 11 has a Reply rule paragraph naming `CLAUDE.md` and the template, creating the file or adding the section when missing, "never", and M4 or "no message"; section 12's Which runs check names the Reply rule; the Why line's words appear in no other file under rules/, templates/, skills/. |
| C2 | test_C2.py | Section 11 holds two Share this page once blocks: one with "edition", one with "competitor profile", "select ••• next to its name, then Share", a last "ℹ️" line with "You never share it again." and no word "edition"; `check-messages.py --skills` exits 0. |
| C3 | test_C3.py | The M4 rule line contains "passed". (The M18 part is superseded.) |
| C4 | test_C4.py | `check-messages.py --changelog` exits 0. (The guide part is superseded.) Was also: a section of using-the-system.md names `CLAUDE.md`, says the system adds it and the operator may edit around it; `check-messages.py --changelog` exits 0. |
