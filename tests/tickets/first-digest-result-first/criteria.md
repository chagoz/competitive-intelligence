# first-digest-result-first: The first digest shows its result before any sharing question

Written by the test writer from the ticket's brief and criteria only, before
the build. The agreed flow for the first digest (no read layer set yet):
the operator picks three; one question asks where the digest lives (Claude
Doc, Notion, Claude Artifact, or only here in the conversation), and that
answer also confirms the three, is asked once and is kept in
`configuration.md`; on Notion the home page and the profiles database are
built with no question; the digest is written as a file in the data folder,
then drawn on the chosen place; the result message carries the link and
how to share the page once (••• then Share), or, for only here, says the
data stays the operator's and can be shared later; then the short version,
ready to paste with the link, with a choice of up to three angles and no
question about the tool; then three things to set up today (schedule the
weekly run, improve your inputs with sorting the other competitors inside
it, dig deeper on every competitor). Dig deeper builds every competitor's
profile starting from the profile files the run already saved, never from
scratch, and shows them on the chosen place. On later digests (read layer
set), a reply naming exactly three letters from the pick list starts the
writing with no second confirmation; a restatement is asked only for a
partial, changed or unclear reply.

The tests read `skills/weekly-digest/SKILL.md` by its headings ("### Step
10", "## Phase 2", "## Phase 3", the Phase 2 step whose heading names the
result, "## Check script"), `rules/operating-rules.md` section 11 (from
"**Choosing a read layer.**" to "**Adding an edition on a Claude
Artifact.**", and "## 11." to "## 12." for Teams), Part B of
`skills/ci-system-setup/SKILL.md` ("### Part B" to "### Phase 2 output"),
`templates/slack-message-template.md` and
`templates/operator-message-blocks.md`. They assert what is absent and that
a required instruction exists, by key words in one sentence read with the
next (two for C5) or in one clause (a sentence split at , ; : brackets and
dashes), so any wording that carries the key words passes. A term that must
be gone may still appear in a negated clause (no, not, never, none,
nothing, without). An example message is a fenced block (no code language)
or a run of blockquote lines. The order of steps is read from the "## " and
"### " headings outside fenced blocks. Not asserted: the exact wording of
any message, the emoji, the number of a step, or what a live run does.

Run a test as `python3 -I -B tests/tickets/first-digest-result-first/test_Cn.py
<repo_root>` (exit 0 pass, 1 fail, FAIL lines give the reason). common.py
is shared code, not a test. Standard library only, no network, read only.
Every company name used is invented (Claimwise, Example Pay).

- C1: On the first digest, the only question between the pick and the result is where the digest lives, and that answer confirms the three; on later digests a clear pick starts the writing with no second confirmation.
- C2: The result message carries the link and how to share the page once; for only here, it says the data stays the operator's and can be shared later.
- C3: The short version comes after the result, ready to paste with the link, with a choice of angles and no question about the tool.
- C4: The three set-up-today items follow the short version, and sorting the other competitors sits inside the inputs item.
- C5: Dig deeper builds every competitor's profile starting from the files the run already saved, and shows it on the chosen place.
- C6: No message offers Teams, and Notion pages are built with no question.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1_first.py | From Step 10 of the weekly skill to the end of Phase 3, with section 11 from Choosing a read layer to Adding an edition on a Claude Artifact: an example message has options naming Claude Doc, Notion, Claude Artifact and a fourth naming "here" or "conversation" (only here); a sentence holds "three", "confirm" and the place ("read layer", or "where" with "live"); a sentence holds "configuration.md", the place and "once" (not "at once"), "remember" or "not asked again"; no clause, not negated, still asks the read layer the first time the operator chooses to share ("read layer" with "first time", "chooses to share" or "first share"). |
| C1 | test_C1_later.py | Step 10's prose: a sentence holds the pick ("three letters", "exactly three" or "the three"), "writ" or "start", and a negated clause holding "confirm" or "restat"; no clause, not negated, holds "restat" and "agree" in a sentence naming no partial, changed or unclear reply (the old "the gate closes on one condition only" rule). |
| C2 | test_C2.py | The Phase 2 step whose heading names the result: an example message holds "ready", the link (a "link" placeholder, a Markdown link or an address), "•••" (or "three dots") and "Share"; a sentence or example holds only here ("only here", "here in", "in the conversation"), the data staying the operator's ("yours", "your data", "your own"), "share" and "later"; no line holds "share", "team" and "?" (the old "Share digest #[N] with your team?" question). |
| C3 | test_C3.py | From Phase 2 to the end of Phase 3: the first heading naming the short version ("short version", "post" or "hook") comes after the heading naming the result, none before it, and no un-negated clause says the first message is the hook; that step holds "paste" with "link" or "Read more", and "three" with "angle". In the weekly skill, section 11's sharing part and the two templates: no example message has options naming Slack with "another tool", "other tool", "nowhere" or "teams", and no un-negated clause asks where the short version goes ("ask" or "question", "short message", "short version" or "ping", and "where", "which tool" or "who needs"). |
| C4 | test_C4.py | Phase 3 of the weekly skill: an example message holds "today" and, in this order, a line naming the schedule ("schedul"), a line naming the inputs ("input") and a line naming "deeper" or "dig" with "competitor"; "sort" is on the inputs line, or a sentence holds "sort", "competitor" and "input"; a sentence holds "after", "once" or "follow" with "short version" or "the post". |
| C5 | test_C5.py | In the weekly skill (before its check script) and section 11's sharing part, a sentence read with the next two: holds "deeper", "every", "all" or "each", "competitor" and "profile"; one holds "deeper", "profile", "file" or "saved", and "starting from", "start from", "builds on", "from the files" or "not/never from scratch"; one holds "deeper", "profile", the chosen place ("read layer", "chosen", "same place", "digest lives") and "show", "publish" or "page". |
| C6 | test_C6.py | In the weekly skill, section 11 and the two templates: no example message names "Teams", and no un-negated clause outside the examples names "Teams" (capital T; "Teams is not offered" passes). Part B of the setup skill, section 11's sharing part or the weekly skill hold a sentence with "Notion", "home page", "database", "page" or "Part B", and "without a question", "without asking", "no question" or "asks nothing"; no un-negated clause of Part B holds "wait for", "ask the operator", "confirm or rename" or "propose(s)" in a sentence that names no Notion backend item ("backend", "Employee List", "Impact Tracker", "Digest Actions", "items 3"). |

## Result on main

Every test fails on main (d6594c7 and later), for the reason it names:
test_C1_first (the where question offers no only-here option and does not
confirm the three; the read layer is still asked at the first share),
test_C1_later (the gate still needs an agreed restatement of every pick),
test_C2 (the result shows no ••• share step and still asks "Share digest
#[N] with your team?"), test_C3 (Step 2, the hook message, comes before
the result; section 11 still asks "Who needs the short version?"), test_C4
(Phase 3 is the improvement matrix, with no set-up-today message), test_C5
(no dig deeper), test_C6 (the weekly skill, section 11 and the Slack
template still name Teams; Part B still waits for confirmation before
building each Notion item).
