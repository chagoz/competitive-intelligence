# skill-points-to-digest: Every skill run before the data folder exists says how to get out

Written by the test writer from the ticket's brief and criteria only, before
the build. Since 2.17.0 the weekly digest builds a missing data folder on one
yes (skills/weekly-digest/SKILL.md, Step 5.2). The monthly reality check, the
competitive mission and the competitor profile setup still stop on a data
folder that does not resolve and only name the field in configuration.md and
the value tried, with no next step. After the ticket each one stops with one
message that tells the person to write `run competitive digest`, which builds
the folder.

Run a test as `python3 -I -B tests/tickets/skill-points-to-digest/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network. Tests read files in <pr_root>; C2 writes
one capture to a temp folder outside <pr_root> and removes it.

Reading chosen (the interface contract the tests are written against):
- **Rules, not wording.** The builder phrases the rule and the message
  freely; tests look for the parts of the rule.
- **The stop passage.** In each of the three skills, a unit (paragraph, list
  item or table row) naming the data folder (or `competitive-intelligence/`)
  and an absence (missing, does not exist, does not resolve, not there, not
  built, never built, not found, absent). Its region is that unit plus the
  next four units of its section, fenced blocks included. One region must
  hold a stop word (not negated) and `run competitive digest` in backticks
  (not negated).
- **One message.** The region leads to one message: a fenced block in the
  region holding `run competitive digest`, or, when the passage names a file
  (`operating-rules.md`, `operator-message-blocks.md`, `weekly-digest` and
  the like), a fenced block in that file holding `run competitive digest`
  and the data folder. So the message may be written once in a shared place
  and cited from each skill.
- **The skill never builds.** Only the weekly digest builds the folder. No
  sentence of the region holds a build word (build, create and forms, not
  negated) and "folder" without naming the digest.
- **No old dead end.** No sentence still says, for a missing data folder,
  stop and name the field or the exact value tried, unless the same
  sentence names the digest. A path or a Notion title that does not resolve
  may keep that rule.
- **What must stay true.** A misshaped store is not sent to the digest (the
  digest would stop on it too): no sentence pairs misshaped (missing a
  column, wrong shape) with `run competitive digest` not negated. Each
  skill still says what a misshaped store stops (misshaped with a stop word
  or `operating-rules.md` §11). A missing setup document needs no special
  message in these skills: `run competitive digest` then stops and sends
  the person to setup, so weekly-digest must still say that (checked in C1).
- **C2, static.** Each message found is written alone into a capture and
  run through scripts/check-messages.py (exit 0); every emoji in it has a
  row under THE EMOJI SYSTEM (rules/language-guidelines.md), read with the
  script's own emoji list; its first line is bold and names the data
  folder (M1); it holds `run competitive digest` in backticks. The cold
  read (a stranger reads the message alone and knows what to write next)
  is a review step done by a person or an agent on the build pull request,
  not faked here.
- **C3, the FAQ.** docs/faq.md, Something broke: one row whose problem cell
  names the data folder and an absence (or can't find), not "exists", and
  whose fix cell says to write `run competitive digest`; no such row sends
  the person to setup again. The existing row on a conversation outside
  the project may stay.
- **Live run.** C4 is the ticket's test section: one live run per skill on
  the real test dataset with the data folder removed. Only the kit can run
  it.
- Not asserted: the message's wording, title emoji choice among listed
  ones, whether it has options, what a scheduled run does, and the docs
  beyond the FAQ row.

- C1: Run first with no data folder, the monthly reality check, a mission and a new competitor profile each stop with one message that says what to do next: write `run competitive digest`.
- C2: That message follows the operator message rules and passes a cold read.
- C3: Docs read back: the FAQ row on a missing data folder says the same.
- C4: One live run per skill (monthly reality check, mission, competitor profile setup) on the real test dataset with the data folder removed stops with that message and no other. [kit]

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | In each of the three skills, a stop passage on a missing data folder stops and points to `run competitive digest`, leads to one message (fenced block, local or in a file it names), never builds the folder itself, keeps no "name the field" dead end for the data folder, never sends a misshaped store to the digest, and still says what a misshaped store stops. The weekly digest still sends a missing setup document to setup. |
| C2 | test_C2.py | Each message found passes scripts/check-messages.py, uses only listed emoji, opens with a bold line naming the data folder and holds `run competitive digest` in backticks. Cold read: review step. |
| C3 | test_C3.py | The FAQ's Something broke table has a row on a missing data folder whose fix says to write `run competitive digest`, and no such row sends the person to setup again. |
