# message-check-report: The message check catches a reply that reports what the run did

Written by the test writer from the ticket's brief and criteria only, before
the build. A message that carries Claude's own report around it fails
before release, instead of reaching an operator. On 15 December a profiles
Share this page once message reached an operator with two report paragraphs
around it ("I checked the published page against the profile file, and
they match", "I changed it to a full stop"), and `scripts/check-messages.py`
passed it: its narration pattern only looks at the start of a line, and it
does not know which worded message a capture was meant to show.

Run a test as `python3 -I -B tests/tickets/message-check-report/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network. Each test runs `python3 -I -B
<pr_root>/scripts/check-messages.py <capture>` with <pr_root> as the working
folder, on the captures under `fixtures/`, read in place; C3 also writes two
captures to a temp folder outside <pr_root>, removed at the end. Nothing in
<pr_root> is written. Every name, link and number is invented (Groundline,
Cyclometric, digest #7, pages.example.com).

Reading chosen (the interface contract the tests are written against):
- **A capture** is the existing form: each message starts with a heading
  beginning "Message" (`## Message 1`) or an HTML comment
  (`<!-- Message 1 -->`).
- **Naming the template (new).** A Message heading or comment may name the
  worded message it shows, at its end: `template: <path>, <title>`, as in
  `## Message 1, template: rules/operating-rules.md, Share this page once`
  or `<!-- Message 1, template: <path>, <title> -->`. `<path>` runs to the
  first comma and is relative to the repo root (the folder holding the
  check's `scripts/`). `<title>` runs to the end of the heading (or to
  `-->`). The template is a fenced block in that file whose first non-blank
  line, with `*`, `_`, emoji and outer spaces set aside, equals `<title>`
  (case ignored). When several blocks in the file have that title (the
  three Share this page once blocks), the message fits when it fits one of
  them. A heading with no `template:` names no template.
- **Fitting the template.** A paragraph is a run of non-blank lines between
  blank lines, its lines trimmed and joined with one space, after the
  check's existing removal of reviewer notes and operator replies. Each
  message paragraph must equal a paragraph of the template, where a
  placeholder `[...]` in the template stands for any text of one character
  or more (a markdown link's text, such as `[Read more]`, may stay as
  written). A template paragraph may be left out (templates leave lines out
  by case). A paragraph that is a single link, a bare URL or `[text](url)`,
  is allowed anywhere: it is the link a message hands over. Any other
  paragraph fails, with a FAIL line naming M18 (`rules/language-guidelines.md`
  M18: nothing before or after a worded message).
- **A report sentence.** A sentence in which the system says in the first
  person what it did, such as "I checked", "I changed", "I made sure", fails
  wherever it sits: after another sentence on its line, in a list item, in
  an italic line. Its FAIL line names M8 or M18. Lines the skills and rules
  word in the first person, about what comes next, still pass: "Say
  **update** and I'll walk you through it." (`rules/operating-rules.md`,
  Update available), and option labels such as "I shared it" or "I'll send
  it". Sentences about a competitor ("Groundline changed its pricing page")
  and instructions ("Make sure the page is shared") pass.
- **A FAIL line** is an output line holding `FAIL`; a pass is exit 0 with
  no FAIL line.
- Not asserted: the wording of a FAIL line beyond its rule; what the check
  does when the named file or title cannot be found; a word count for
  replies with no worded text (M18's 80 words); the skills mode.

- C1: The 15 Dec screenshot text fails the check.
- C2: A sentence saying what the system did (I checked, I changed, I made sure) fails anywhere in a message, while worded lines such as "I'll walk you through it" still pass.
- C3: A paragraph outside the named template fails when the capture names its template.

## Fixtures

- `fixtures/screenshot-2026-12-15.md`: the screenshot's text, names, link
  and numbers invented, its shape kept: the improvised profiles Share this
  page once message (title, share paragraph, link, ℹ️ line), then a
  paragraph ending "I checked the published page against the profile file,
  and they match." and one with "I changed it to a full stop". No template
  named. `screenshot-2026-12-15-template.md` is the same text under
  `## Message 1, template: rules/operating-rules.md, Share this page once`.
- `fixtures/c2/`: `fail-*.md` and `pass-*.md`, one message each.
- `fixtures/c3/template.md`: two invented worded messages, "🔗 Your
  Groundline profile is live" and "📭 No edition this week". `fail-*.md`
  and `pass-*.md` name the first as
  `tests/tickets/message-check-report/fixtures/c3/template.md, Your Groundline profile is live`.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | Both screenshot fixtures, with and without the template named, exit 1 with a FAIL line naming M8 or M18. |
| C2 | test_C2.py | Each c2 fail case exits 1 naming M8 or M18: "I checked" after another sentence, "I changed" after a colon, "I made sure" after a comma, "I checked" in a list item and in the italic ℹ️ line. Each pass case exits 0: the update line ending "I'll walk you through it.", the labels "I shared it" and "I'll send it", third-person and instruction sentences. |
| C3 | test_C3.py | Each c3 fail case exits 1 naming M18: an extra paragraph at the end, after the title, between paragraphs, under a comment heading; a paragraph of the other block; a paragraph with a sentence added; the real profiles share message with its first paragraph reworded. Each pass case exits 0: filled, re-wrapped, with a lone link, with a paragraph left out, and the extra paragraph with no template named. The real profiles Share this page once block, filled, passes under its named template and fails with one paragraph added. |
