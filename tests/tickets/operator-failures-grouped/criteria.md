# operator-failures-grouped: Failure messages to the operator group by reason

Written by the test writer from the ticket's brief and criteria only, before
the build. The operator gets a short failure readout they can scan, one line
per reason, instead of one line per source that failed the same way. Today
rule M3 (rules/language-guidelines.md) asks for "One line each", and the
profile-setup gate asks for "One line per source not read". The reader-facing
rule (ticket gap-lines-grouped) already groups gap lines by reason; the
operator form reuses its shape so the two agree.

Run a test as `python3 -I -B tests/tickets/operator-failures-grouped/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network, no browser. Tests read files in
<pr_root>; C2 writes captures to a temp folder outside <pr_root> and removes
them. Every name used is invented (Groundline world).

Reading chosen (the interface contract the tests are written against):
- **Grouped form, the reader's shape.** An operator failure line opens with
  a failure label (Not read, Not reached, Not scanned, Could not be read,
  Stopped early, Not confirmed, Missing, Failed). Failures sharing a reason
  are one line, `<Label>, <reason>: <A>, <B>[, <C>...].`, as in the reader's
  `Not scanned, no web search this run: A, B, C.`; for example
  `Not read, the site blocks automated reading: Sorrel newsroom, Brandsure blog.`
  A single failure keeps `<Label>: <source>, <reason>.` Two lines share a
  reason when their label is the same and their reasons are the same words,
  case and punctuation aside.
- **Where the rule is written.** Rule M3 (the paragraph opening `**M3.`, up
  to the next blank line) and the profile-setup gate's placeholder line
  citing M3 (or the text after its template, up to the next heading) each
  show a grouped example and name the reason; neither says "One line each"
  or "one line per source". The status block section of
  templates/operator-message-blocks.md names the reason too.
- **Every place that lists failures** is a line in a message template (a
  fenced block) in skills/**/*.md or templates/operator-message-blocks.md
  that opens with Not read or Not reached (today: the status block, the
  weekly full readout, the mission result), or that gives one source and its
  reason on a line of its own (`[Source]: [the reason ...]`, today the weekly
  stop message). Each Not read / Not reached line has a grouped alternative
  (reason between the label and the colon; alternatives split on " | ",
  `<Label>: none` aside), and no per-source reason line remains. No file
  under rules/, skills/ or templates/ says "one line per source".
- **The check** is scripts/check-messages.py, run on a capture as in
  docs/checks.md. Within one message, two failure lines (outside code
  fences) sharing label and reason fail it, exit 1, with a FAIL line naming
  M3; one grouped line plus lines with other reasons passes. Its self-test
  gains a fail case whose expect.txt names M3.
- Not asserted: failure lines inside fenced code in a capture, lines that
  open with no failure label (such as `Sorrel newsroom: blocked`), the same
  reason under two different labels, and source order. Whether a live run
  writes the grouped readout is C3, left to the kit.

- C1: Sources that failed for the same reason share one line in every operator message that lists failures, naming each source.
- C2: A check fails a message that repeats the same reason on two lines.
- C3: A live run on real data with several unread sources shows the grouped readout. [kit]

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | Rule M3 and the profile-setup M3 placeholder show a grouped example, name the reason and drop "One line each" / "one line per source"; the status block's Not read line is grouped by reason; every Not read / Not reached line in a message template under skills/ or in operator-message-blocks.md is grouped, and no `[Source]: [the reason ...]` line remains; no rules/, skills/ or templates/ file says "one line per source". |
| C2 | test_C2.py | check-messages fails (exit 1, FAIL line naming M3) captures with two single-form lines sharing a reason, a grouped and a single line sharing one, and two lines whose reasons differ only in case and period; it passes a grouped line with a line of another reason, and a grouped line alone; its self-test has an M3 fail case. |
| C3 | none, [kit] | Needs a live run on real data with several unread sources; left to the test kit. |
