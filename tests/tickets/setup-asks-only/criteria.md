# setup-asks-only: Setup asks only what the operator must decide

Written by the test writer from the ticket's brief and criteria only, before
the build. The owner decided on 20 December 2026: options never carry
"(suggested)" or any other mark, and when nobody answers the run takes a
quiet default that is never shown as a suggestion; the data folder (Phase 2,
Part A) is created without a question, with one line after it is done;
confirmation stays only at the closing recap (Step 1.7 step 4) and where a
step cannot be undone (the Notion items of Part B, which write outside the
data folder); rule M10 no longer asks for a suggested option, and
`scripts/check-messages.py` fails one.

The tests read skills/ci-system-setup/SKILL.md by its headings: "### Step
1.5", "### Step 1.7" and its sequence items (lines starting "**4." and
"**5."), "**The topics step", "### Phase 1 output", "## PHASE 2", "### Part
A", "### Part B", "## Route first", "## Status", "### Gotchas, Phase 2". They
assert what is absent and that a required instruction exists, by key words
in one sentence (read with the next) or one clause (a sentence split at , ;
: brackets and dashes), so any wording that carries the key words passes. A
term that must be gone may still appear in a negated clause (no, not, never,
none, nothing, without), so "it never explains the 12 months" passes. An
example message is a fenced block (no code language) or a run of blockquote
lines. The cold read of the rewritten messages is done by a reviewer, not by
these tests.

Run a test as `python3 -I -B tests/tickets/setup-asks-only/test_Cn.py
<repo_root>` (exit 0 pass, 1 fail, FAIL lines give the reason). common.py is
shared code, not a test. Standard library only, no network. test_C5_check.py
works on a copy of <repo_root> in a temp folder, removed at the end, with
every skills/*/SKILL.md and templates/*.md removed so only planted files
count. Every company name used is invented (Claimwise, Example Pay).

- C1: No option in setup, runs or skills shows (suggested) or any other mark, and when nobody answers the run takes a quiet default.
- C2: Setup asks for confirmation only at the closing recap and where a step cannot be undone; the data folder is created without a question.
- C3: Every failing setup message is rewritten and passes the message check and a cold read as the operator: the first digest offer is one ask of about 60 words at most, opening with what is missing or ready, with no explanation of coverage, the 12 months, the pick or the data folder; the topics confirm shows one line per topic; the closing recap shows no grade table and no gap list; the files handover is at most two lines; the Phase 2 closing lines are not shown at setup end.
- C4: A message with nothing to decide carries no next-step block, and the "every message has the same shape" rule allows it.
- C5: The rule book (M10, M13), the message check and templates/operator-message-blocks.md say the same: no suggested mark.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | In every skills/*/SKILL.md, other .md in a skill folder, templates/*.md and rules/*.md: no option line (`**A.** label`, `**A. label**`, or a Next line with `A. label`) carries "(suggested)", "(recommended)", "(your setting)", "(default)", "(best)" or "(preferred)", italic or not; no option is a bold-only pick (`**A.** **label**`); no sentence asks for a marked option ("suggest" with "mark", "the suggested option/action/one", "one suggested") unless every clause holding "suggest" is negated. No line of skills/**/*.py, nor of a ```python block in a skill file, counts a "suggested" mark as required (a line holding "suggested" passes only with "== 0", "not", "no " or "never"). |
| C1 | test_C1_default.py | rules/language-guidelines.md and the setup skill each hold a sentence (with the next) holding "default", a no-answer word ("no answer", "nobody answers", "does not answer", "no reply", "says nothing", "silence"), and "quiet", "no mark", "no suggestion", or "not/never" before "shown", "mark" or "suggest". |
| C2 | test_C2.py | Part A holds no "wait for yes", "show the plan", "create nothing before", and no un-negated clause holding "confirm"; it says the folder is made without a question ("folder" with "without a question", "without asking", "no question" or "asks nothing") and that one line follows ("one line" with "done", "created", "ready" or "after"). In the description's Phase 2 part, Route first, Status, the Phase 2 introduction and Gotchas, Phase 2, every clause holding "confirm" names Notion or Part B, or is negated. |
| C2 | test_C2_phase1.py | From Step 1.5 to Phase 1 output, outside Step 1.7 step 4, no option label starts with "Yes", "Confirm", "Looks right/good" or "That's right" (the mirror and the topics are no longer confirmed), and "to confirm or change" is gone; step 4 still offers a Confirm option. |
| C3 | test_C3_offer.py | Step 1.7 step 5: "12 months", "in full", "when something happens", "pick the three", "the three that matter", "competitor history", "sources we check" appear only in negated clauses; a sentence says the offer is one ask ("one" with "ask" or "question"); it names a cap of "N words" with N at most 60, or every example message in it is 60 words or fewer (at least one); a sentence says it opens with what is missing or ready ("missing", "ready", and "open", "lead", "start", "first" or "title"). |
| C3 | test_C3_topics.py | In the topics step, no sentence names four or more of the five labels (Why it matters, We look for, We leave out, Where it moves, How often it moves) unless it says "file" or is negated; a sentence holds "one line" and "topic"; no example message in it holds any of the five labels. |
| C3 | test_C3_recap.py | Step 1.7 step 4 holds no 🟢 🟡 ⭕, no table row, no "legend", "columns", "What's still needed", "Fill the gaps first"; every clause holding "table" or "gap" is negated or points to the file, step 5, the first digest or the offer; step 4 still offers Confirm. |
| C3 | test_C3_handover.py | In Phase 1 output, every example message has at most two non-empty lines; fewer than two lines explain a file (`` `name.md`: text ``); there is an example of at most two lines or a sentence saying "one line" or "two lines". |
| C3 | test_C3_phase2_lines.py | From "## PHASE 2" to "### Part B": no "When a new version is out", no "reach the data with the computer off", and outside italic design notes every clause holding "scheduled run" or "new version" is negated. |
| C3 | test_C3_check.py | `scripts/check-messages.py --skills <repo_root>` prints no FAIL line naming skills/ci-system-setup/SKILL.md; and on a temp copy where " *(suggested)*" is added after the closing recap's Confirm option (as the skill writes it), the same command exits 1 with a FAIL line naming skills/ci-system-setup/SKILL.md, so the check reads the setup skill's own next-step blocks. |
| C4 | test_C4.py | Step 1.7's introduction holds a sentence (with the next) with "nothing to decide", "no decision", "nothing to choose", "nothing to answer" or "asks nothing", plus "next" and a negation; no clause there that holds "next-step block" with "then", "every", "always" or "ends on" lacks "when", "only", "if", "decide", "ask", "question", "choice" or a negation; Phase 1 output and Part A hold no "**Next" or "Next:". |
| C5 | test_C5_rules.py | rules/language-guidelines.md M10 and M13: every clause holding "suggest" is negated, and M10 has a clause with "option" and a negated mark ("no option is marked", "options are never marked", "no mark", "never marks", "without a mark"). templates/operator-message-blocks.md: no line holds a mark, every "suggest" clause is negated, and a clause says no option is marked. scripts/check-messages.py: no line holds "suggested" with "at most" or "One option is marked". docs/checks.md rows naming check-messages: every "suggest" clause is negated. |
| C5 | test_C5_check.py | Behavioural, on a temp copy. Capture mode on an invented message whose option reads "Keep the plan *(suggested)*", "Keep the plan (suggested)" or "Keep the plan (recommended)" exits non-zero with a FAIL line; the same message with no mark exits 0. Skills mode on a planted skills/x/SKILL.md fenced block, a planted templates/x.md fenced block, and a planted skill prose line `**Next:** A. Keep the plan *(suggested)* · B. Change it`, each exits 1 with a FAIL line naming the planted file; the same files with no mark exit 0 with no FAIL line. |
