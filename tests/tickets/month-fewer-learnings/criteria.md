# month-fewer-learnings: A month with fewer than three learnings reads clearly

Written by the test writer from the ticket and the owner's decisions, before
the build. The number of things to remember is a variable that follows the
month: the monthly review's lead heading follows the count of learnings
confirmed at the gate, a thin month can close the gate and produce a review,
and nothing is padded to three. With one learning (option A, chosen by the
owner) the finding is shown once, in full, inside One thing to remember, with
no Key learnings section repeating it. The grey line under the heading still
says why: confirmed at the editorial gate, with its date.

Run a test as `python3 -I -B tests/tickets/month-fewer-learnings/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network. The tests read files in <pr_root>; C1 and
C2 run the pull request's `skills/monthly-reality-check/monthly_check.py` on
fixture pages from `fixtures/` beside the tests (the test folder's own copy,
not <pr_root>'s), each copied to a temp folder outside <pr_root> and removed
after. Every name in the fixtures is invented (Groundline world).

Reading chosen (the interface contract the tests are written against):
- **Lead headings.** `## 🎯 One thing to remember`, `## 🎯 Two things to
  remember`, and for three learnings `## 🎯 The three things`, as today.
- **A key learning section** is an H2 `## [emoji] [the finding, as a
  sentence]` between the lead section and `## 🌐 What changed in the
  category`, as in `docs/examples/groundline-monthly-review.md`.
- **The check.** A monthly page check exists: `monthly_check.py`. It is
  run as `monthly_check.py <page>`, with no flags, and must carry the
  heading-follows-count rule and the one-learning rule, so a repeat is
  caught by a script rather than by reading. The fixtures: `one-clean.md`
  (One thing to remember: the grey gate line, then the learning in full,
  bold thesis, marks, prose, source block and What's for us, then the
  market lens), `one-repeated.md` (the same learning repeated word for word
  in its own key learning section), `one-summary-then-section.md` (a
  one-line numbered summary under One thing to remember and the full
  learning in its own key learning section, the three-learning shape
  applied to one), `three-clean.md` (today's shape: The three things,
  three numbered items, three key learning sections), `three-example.md` (a copy of main's
  `docs/examples/groundline-monthly-review.md`, The three things over three
  numbered items), `three-titled-two-items.md` (The three things over two
  numbered items), `one-titled-two-items.md` (One thing to remember over two
  numbered items), `one-summary-only.md` (One thing to remember holding only
  a one-line numbered summary, the learning never shown in full, no key
  learning section) and `one-summary-then-full-in-lead.md` (the one-line
  numbered summary and then the full learning, both inside One thing to
  remember).
- **Two learnings.** The owner decided the heading (Two things to remember)
  and the grey line, not the body. The tests assert only those for two:
  the template names the heading, and the grey line stands at every count.
  Whether two learnings keep today's shape (numbered items, then a key
  learning section each) or are shown in full like one is left to the
  build; no fixture with two learnings under Two things to remember is
  judged.
- **Wording.** Rule text is read for its meaning with tolerant patterns
  (marks and case ignored), never one exact sentence. The skill is read
  only where it demands three today: the paragraph holding "the gate closes
  on", the gate block after it up to the paragraph starting "**Ask at most
  one question", and Phase 2's Step 1 heading with its first paragraph
  (today "restate the confirmed three"). In those places no bare "three" or
  "3" may remain once the allowed phrases are taken out ("three or fewer",
  "fewer than three", "up to three", "at most three", "no more than three",
  "one to three", "1 to 3", "one, two or three", "however many"), and none
  of "never fewer", "not fewer", "at least three", "always three" may
  appear.
- Not asserted: the monthly skill's Phase 2 wording beyond Step 1, the HTML page, the
  read-layer forms, or that a live run counts its learnings right.

- C1: The monthly review's lead section heading follows the count of confirmed learnings: One thing to remember, Two things to remember, or The three things (unchanged for three). The template names the three headings, its Section 2 names the one- and two-learning ones and says the section is never padded to three, and it no longer says "exactly three" or "not two" (Section 2 and the pre-flight). The monthly skill no longer says "exactly three learnings", the paragraph that closes the gate lets a thin month close it with fewer than three, and neither that paragraph, the gate protocol after it, nor Phase 2's Step 1 still demands three. The monthly check passes a one-learning page and today's three-learning pages, and fails a heading over the wrong number of items.
- C2: With one learning, the finding appears once, in full (bold thesis, prose, source block), inside the One thing to remember section, and no key learning section repeats it. The monthly check passes the clean one-learning page and today's three-learning page, and fails a one-learning page whose finding is repeated in its own section, word for word or after a one-line summary, or shown only as a one-line summary, or as a summary and then in full in the same section. The template states the rule in one paragraph.
- C3: The grey line under the lead heading still says why (confirmed at the editorial gate, with its date) at every count: the template's Section 2 names the three headings and states that the grey confirmed-at-the-gate line stands under the heading whatever the count.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | The template names One thing to remember, Two things to remember and 🎯 The three things (with the emoji, so the Section 2 title alone does not count), Section 2 names the first two and says it is never padded (pad, fill, invent or stretch), and neither "exactly three" nor "not two" remains. SKILL.md has no "exactly three learnings"; its "the gate closes on" paragraph holds a variable count ([n], fewer, three or fewer, one to three, up to three, however many); and that paragraph, the gate block up to "**Ask at most one question", and Phase 2's Step 1 heading and first paragraph hold no bare three (the no-bare-three rule above). `monthly_check.py` passes `one-clean.md`, `three-clean.md` and `three-example.md`, and fails `three-titled-two-items.md` and `one-titled-two-items.md`. |
| C2 | test_C2.py | `monthly_check.py` passes `one-clean.md` and `three-clean.md`, and fails `one-repeated.md`, `one-summary-then-section.md`, `one-summary-only.md` and `one-summary-then-full-in-lead.md`. One template paragraph names the one-learning case, says it is shown in full, and says it is not repeated (once, not repeated, no key learning, no separate). |
| C3 | test_C3.py | Template Section 2 names the three headings (🎯 The three things with the emoji), and its paragraph on the grey line (grey or subtitle, confirmed, gate, date) says it stands at every count (every count, whatever the count, one, two or three, whichever, every heading, always and the like). |
