---
name: monthly-reality-check
description: "Runs the company's monthly competitive reality check across two runs in one conversation: a research pass that verifies competitor claims against Layer 2 evidence on every profile at every group, pulls the lost-deal data for the monthly review window from the configured source and stops at the operator's gate, and a later write pass that produces the monthly review and 3 post options for the tool where readers get pinged. Trigger phrases: 'run monthly reality check', 'run reality check for [month]'. The research pass runs as a scheduled task on the cadence recorded in configuration.md, and ad hoc when triggered."
---

# Monthly Reality Check

*Where files are: the method files (`rules/`, `templates/`, `docs/`) ship with the plugin, two folders above this skill's folder. The operator's files (`configuration.md`, the content documents, profiles, trackers and outputs) are in the data folder, `competitive-intelligence/` in the Claude project (`operating-rules.md` §11).*

## Two runs, one conversation

Route before reading anything else.

- This conversation holds a **confirmed** set of key learnings for the current period: this is a **write run**. Go to Phase 2.
- This conversation holds an **unconfirmed or partly confirmed** set: this is a **gate resume**. Go to the gate protocol in Phase 1, Step 9. Do not re-research.
- **Anything else, including any case not clearly one of the above:** treat it as still at the gate and ask. Ambiguity never resolves toward writing.
- Neither state exists at all: this is a **research run**. Go to Phase 1.

**Cadence lives in `configuration.md`, not here.** The research pass fires as a scheduled task and stops at the gate. The operator returns to the same conversation to confirm the top three, and the write run happens in the same thread.

**If `configuration.md` records a cadence that does not match how this run was triggered**, say so in the first line of the run, propose the corrected line, and write it once the operator confirms.

**If the earlier conversation is gone**, do not scan cold. The profile writes made under §9 during the research run are the permanent record of what was found; rebuild the candidate set from them. State in one line that this is what happened.

**Human gate:** required, every run, both modes. Never skipped, in any permission mode including auto, and not even if the trigger message says "just run it."

**Why this is split.** The research pass is long and the write pass applies a different set of rules. A writing rule read at the start of a multi-hour research run is a rule that gets dropped by the time it is needed. Phase 2 re-reads the writing layer next to the work it governs.

---

## Phase 1, research and gate

### Read first, research lens only

- `about-us.md`, read first. It owns the theme watch list the matrix is built from, our regulation coverage status, the loss patterns that shape how a finding is read, the Product direction the bets pillar measures against, and the buyer archetypes whose documented frictions are standing research questions
- `analysis-rules.md`: §2 research schema, §2.1 recency filter and the window, §2.2 source honesty, §2.2.1 the absence bar, §2.2.2 name collisions, §2.5 corporate events, §2.6 the market lens, §2.8 the bets pillar, §2.9 archetype frictions
- `operating-rules.md`: §7 the all-group rule, §8 lost deal method, §9 the always-true rule, §10 sufficiency
- `evidence-registry.md` for source types, priorities and cadences. **Addresses are not in this file.** They live in the Evidence Registry
- `watch-list.md`, for the topic questions
- `configuration.md` for the Data table (Competitor Profiles, Evidence Registry, Competitor Employee List, the monthly review's location), the read layer, the Slack channel and the CRM lost-deal field names

**Do not read the writing files in this phase.** `monthly-review-template.md` and `language-guidelines.md` Part 3 are read in Phase 2, next to the work they govern.

**If a configuration value is missing, unconfirmed, or does not match the workspace:** find the object through the Data table in `configuration.md`, per `operating-rules.md` §11, show what you found, and ask the operator to confirm before writing anything. If the data folder, the path or the Notion title does not resolve, stop and name the field in `configuration.md` and the exact value you tried, rather than running thin on a missing resource. **Change `configuration.md` only after the operator confirms in chat**, per `operating-rules.md` §11. **Resolve every store before research**, per `operating-rules.md` §11. It says how to check each store's shape, and what a missing, misshaped or empty store stops.

**Check for updates once the stores resolve**, per `operating-rules.md` §12, reading the last run's installed version from the newest earlier weekly, flash or monthly run record that has an Installed version line (`docs/data-contract.md`, Run memory). When an update line or an update note is due, it opens the run's first message, above everything else. Otherwise nothing about updates shows. The check never stops the run, asks nothing, and writes only this run record's Installed version line, once any due note has shown, or with the Log when no note was due.

**Keep the run record**, per `operating-rules.md` §11, Run memory, and `docs/data-contract.md`, Run memory: create `runs/[date]-monthly.md` when research starts, with its first line; add Progress as research goes; add Asked once the gate closes and the follow-ups are answered; add Log last, after Step 7 of Phase 2, or at the end of the write pass when Step 7 has nothing to move or no answer, so the archive answer sits under Asked and what moved under Log. Kind is `monthly`. Read each addition back. Nothing about it shows in a message.

**Read what is already answered** before any decision: Your answers in `configuration.md` (an Old names line, a Keep as is line on a company) and Not competitors in `competitor-list.md`, per `docs/data-contract.md`, Run memory. An answered question is not asked again.

On the Notion backend, if any edit fails with "can't edit page on block with an archived ancestor," stop and flag it. Do not silently write elsewhere. This usually means the title matched more than one page and the wrong one got confirmed. On the files backend, the same rule holds for a path that resolves to more than one file.

If no lost-deal source is connected (§8) or the lost-deal fields are not set, skip the lost-deal pull entirely and say so explicitly in the output. Never fail the whole run over a missing pull.

### Step 1, set the period and name the blind spot

**Period:** the monthly review window in `configuration.md` Settings. Calendar, the default: the previous calendar month, first day to last. Rolling: the 30 days that end the day before the research pass. When the setting is missing, use calendar and say so on the sheet. Either way this is a fixed reporting period, not the rolling window in §2.1, and the difference is deliberate: the monthly reports on a period a reader can name.

**The §2.1 blind-spot requirement still applies.** State in one line at the top of the candidate sheet: the period covered, with both dates and the window setting, and the gap between the end of the period and the day the research runs. Anything found in that gap is standing evidence on the profile, not a candidate for this month.

If the run covers more than one month's worth of time because a run was missed, say so in that same line.

### Step 2, research, Layer 2, all groups

**The all-group rule, §7.** Refresh the Layer 2 section on every competitor profile, every group, not just group 1. Group 1 keeps its full treatment on top. The other groups get, at minimum, a re-scan of their Layer 2 section against the source types in `evidence-registry.md` with the recency filter, plus a light glance at their orientation section. Verification runs on every group; whether an adjacent, partner or emerging movement is reported as a finding uses the eventfulness bar (`analysis-rules.md` §1, set in `configuration.md`). Group 1 movements always report.

Source types by priority order: Critical every cycle without exception, High unless time-constrained, Medium on a full pass. The quarterly types, positioning descriptor, review-site category, public company register, analyst coverage and partner-facing surface, are checked on their own cadence rather than monthly.

Apply the recency filter per §2.1. Apply source honesty tags to every claim, origin and certainty, with a link when available. **Check the incentivized flag before citing any review count**; a vendor-solicited base is Self-declared, not Independent.

**Date traps.** Read the body dateline, not the page header. A "last updated" line on a review site is a page refresh. A review-site modified date is a CMS artifact and sort order is not reliably chronological. An image upload path is not a publication date.

### Step 3, the topic pass

Run the numbered questions in `watch-list.md`, "How to use this in the weekly digest", topic by topic. They are written for the digest and they work the same here, at a month's depth.

**Do not restate how many there are.** `watch-list.md` owns that list and its length changes.

### Step 4, archetype frictions, §2.9

Each buyer archetype in `about-us.md` carries a key friction evidenced from real users. For each one, ask whether this competitor has solved it, and look in the Layer 2 sources that would show it: onboarding articles in the help centre, the permission model and, when the market has more than one side, the partner-facing surface or the invitation flow.

**A friction-solving signal scores 4-5 on the same Axis 2 number**, not on a parallel score. Name the friction as the reason for the score. Frictions never become theme watches.

**Public user voice can have a low ceiling.** In some categories buyers do not post publicly. Reviewer role and company size stay usable where reviews exist. When the Evidence Registry records that absence as a category-level finding, do not spend a cycle re-establishing it. Recheck that finding quarterly, as for any category-level absence in `evidence-registry.md`: a category can start posting.

### Step 5, absences, §2.2.1

**Absence is a finding, and it has to meet the bar before it is written as Confirmed.** Check whether the claim is bounded or unbounded before choosing how many paths it needs. One authoritative path is enough for a bounded claim; an unbounded one needs two, both named, with the scope written into the claim. A guessed URL returning 404 proves the guess was wrong, not that the thing is absent.

**Category-level absence beats company-level absence.** Where a source type turns out not to cover the category at all, record it once rather than per company.

### Step 6, corporate events and bets

**Corporate events, §2.5.** Funding, acquisition, partnership, integration, senior hire, ownership change and positioning changes are captured on the profile's Signal history table, typed, with an empty Grade. The recency filter applies to the reporting of an event, not to the event itself, so an older event is legitimate standing evidence with its own date. Every company, every group, is also searched by name with "acquired", "merged" and "renamed" over the period set in Step 1, from the end of the last monthly check's period when one was missed, since a sold company's own website often says nothing. A company with no Identity look-back row in the Evidence Registry gets the one-time 12-month look-back here (`analysis-rules.md` §2.2.3), and the run adds that row, dated, with what it found.

**Stories, §2.10.** Every new Signal history row is linked to its story, or to none, as in the weekly digest (`skills/weekly-digest/SKILL.md`, Step 7), and a webinar, a summit, a demo day, a launch event or a talk at a conference is typed Event. The monthly review reads every profile, so it also links older rows a weekly run left unlinked, when they are clearly steps of one story. A story read here feeds the bets reading: three steps towards one thing are evidence of direction.

**Bets, §2.8.** Where a signal shows a competitor's direction, record a bets reading on the profile. Bets reading shows on group 1 profiles by default, and a user setting extends it to all groups: evidence class, conviction, and distance from us measured against the directions and non-goals in `about-us.md`. All three tags or the bet is excluded rather than shown partial. Where our own direction is silent, log the silence for Product rather than guessing. A bet landing on one of Product's open questions is flagged, not scored. **An excluded bet is recorded as excluded**, because a competitor whose direction cannot be evidenced is a finding about that competitor.

### Step 7, the rest of the research pass

**Employee scan.** Light scan of tracked employees' recent posts, dated within the cycle only. No rescoring; that is the six-month cadence in §5.

**Lost-deal pull.** Structured and free-text loss-reason fields named in `configuration.md`. It runs only when a lost-deal source is connected (§8). Query both meetings and calls objects for the period and sum them, dedup scheduling-tool pairs by datetime and title. Zero entries excluded, Unknown column always present. **Unattributed losses are not discarded**; they are read as buyer behaviour and feed the market lens.

**Direct competitors to recheck, §1.3.** Read each group 1 entry's route in `competitor-list.md` against the lost deals of the whole recency window, counted back from the day of the research pass, and the evaluations on its profile, including its Signal history and working record in `archive/profiles/` for the part of the window older than the Archive window. This reads further back than the month's pull: query the lost-deal source for the window, or use the deals-lost line on each profile. A loss counts only on the product areas §1.3 sets. Match a name on the list to its name variants on the profile. Two cases go on the sheet, nothing else. An entry on deal evidence whose latest qualifying loss is outside the recency window, and that no active evaluation names, is proposed for a move down. An entry on the operator's call is flagged when a full recency window has passed since the call's date with no qualifying loss and no active evaluation; the line gives the call's date, its reason when one was given, and what the window found. Neither is ever moved by the run. With no lost-deal source connected, skip this check and say so in one line inside the block: a missing record is not evidence against a direct competitor.

**The market lens, §2.6.** A reading pass over evidence already collected, never its own scan. Five inputs: group 5 platforms and where their offer intersects ours, regulatory movement itself, unattributed losses read as buyer behaviour, who owns whom (the sales, mergers and renames found in Step 6), and prospect-named companies we do not track.

**Stories that built, and market stories.** List the visible stories that gained a step this month, with no Not a story line under Your answers in `configuration.md`. Then compare story names across companies: the same story, by name or plainly the same goal, on two or more companies is a market story when it is visible on at least one of them and has two steps or more on each. When two companies tell it under two names, both take the name of the company whose first step is oldest, through the write plan. Record the count in the run record's Log as one line: `Market stories: [N]: [story name] ([companies]); ...`, or `Market stories: 0`. This count is what tells, over the next months, whether stories across companies are common enough to need a home of their own.

Build the Theme Watch activity matrix in two blocks that never merge. Block one, our theme watches in the order `about-us.md` lists them. Block two, observed in the market, not ours, labelled as such. No promotion rule. The since-last-cycle column is read off the previous edition; nothing new is stored.

### Step 8, profile writes, through the write plan (§9)

Every discovery is one line in the write plan (§9), run at the end of this research pass, before and independently of the gate:

- The changelog at the top, with what changed and when
- The relevant evidence table row, not only a new Signal history line
- The positioning block, if the descriptor or boilerplate moved
- The Signal history table, for any corporate event or positioning change, with each row's Story cell
- Each `Story: [name]` row in the Evidence Registry for a story that gained a step (`docs/data-contract.md`, Run memory)
- The bets reading, where one is now evidenced or now excluded
- The Talk/Implement property, if the evidence changes the picture
- Latest signal on, Latest signal and Latest signal graded, from the latest signal (`competitor-profile-template.md`, The profiles hub)
- Last updated

Property names are Talk/Implement and Threat score. **Threat scores are proposed, never set.** Record a proposed change in the Group rationale and leave the property unchanged until the operator decides.

**The plan runs before the gate.** If the conversation is lost after this point, the profiles already hold the findings, and a fresh research pass recovers the sheet.

**The read layer waits for the gate.** In the write pass, republish every profile the plan changed, per Publishing profiles in `operating-rules.md` §11.

### Sufficiency check before the gate

Apply `operating-rules.md` §10 before presenting the sheet: search execution, Fill the gate, Weight, and the monthly-only Trend condition. Trace any failure to its cause in order, setup then search execution then market, and state it with its cost. Do not report a quiet market until setup and search execution have passed.

### Step 9, the candidate sheet and the gate protocol

**This phase exists so the operator chooses. It is never abbreviated, never pre-decided, and never replaced by a finished selection.**

Open with the period and blind-spot line from Step 1; when fewer than five scored learnings survive, the count line comes first and the period line second (see below). Then five key learning candidates, each with exactly six fields, nothing else (a weaker one beyond the first three is shortened, as below):

- **Learning**, one line
- **Period position**, the dates the evidence carries and where they sit against the period
- **Score**, both axes, both markers, format `🔧 Implement · 🔴 High 4/5`
- **Why it matters**, one line on the business significance of the finding itself
- **Why this one**, one line making the editorial case for spending a slot on it. Name the specific hook: a theme watch struck, a documented archetype friction removed, a bets reading that changed, a lost-deal pattern confirmed, a claim sales can use
- **Source**, origin tag, link

**Why it matters and Why this one are different questions and are never merged.** The first is about the finding. The second is about the choice.

Then, only when not empty, two short blocks (an empty block is not shown):

- **Registry and record corrections made**: it asks nothing, so the sheet shows only a count on its Details line, and the list sits in the run record's Log. Rows of Source type `System check` are never corrected, merged or dropped as broken sources.
- **What this run learned**: it asks something, but not the pick, so it never sits on the sheet. It comes after the gate, as rows of the improvement matrix (`templates/operator-message-blocks.md`), after the recheck and the score lines. Each row in plain words: what was noticed and what to confirm or change (internally: configuration deltas). When the store still uses old names from before an update, one row offers to rename them, worded and run as in `operating-rules.md` §9, Old names after an update; a yes runs in the write pass, before any profile is republished. A tracked company whose identity changed (`analysis-rules.md` §2.2.3) is asked about in its own message after the gate, worded as in the weekly digest's reference changed decision. The answers run in the write pass, before profiles are republished, and a first merge or keep both answer is also written to Absorbed competitors in `configuration.md`, with the changed line shown.

**Order is mechanical, by threat score, highest first.** Equal scores follow the order in the weekly digest's Step 9: the lower group number first, a finding that names no competitor after the companies, then Implement before Talk, then the newest event date, then the company name, A to Z. That order is not a recommendation. Do not mark any candidate as recommended, preferred, or the obvious three. Do not present a pre-selected set for approval.

**Five candidates, so the cut is a real choice rather than a rubber stamp.** The case for each is its Why this one field; the case against a weak one is its one line, below. No seventh field carries either. **Corporate events.** In-period corporate events of group 1 companies (`analysis-rules.md` §2.5) show after the scored learnings, unscored, newest first, as on the weekly sheet; Positioning rows stay in the write plan. They are pickable and do not count toward the five.

If fewer than five scored learnings survive, the sheet's first line says so as a finding about the month, counting scored learnings only and naming corporate events apart ("Only two learnings in November, plus one corporate event"), and the status block names the cause traced by the sufficiency check: when setup or search execution caused it, the pick question is preceded by nothing else and the improvement matrix after the gate leads with the fix and "scan the month again"; only a quiet market is reported as quiet. With three or fewer, every one shows in full and the pick question asks the operator to confirm them, or to name what is missing.

**The Quality line uses the weekly words.** Good: every check passed. Thin: a check failed but at least three scored learnings survived. Weak: fewer than three scored learnings survived. **It names one reason, picked in a fixed order**, so two runs on the same month say the same thing: a setup input missing (the setup test of `operating-rules.md` §10.1, which does not include the live path), then the group 1 companies with no live path, named (unlike the weekly sheet, which runs a second search first and keeps this gap for its improvements message, the monthly check has no second search, so the gap stays a Quality reason here), then a group not read in full, then lost deals not connected. The first that applies is the reason, in a few plain words. Corporate events never count toward the word. The others are rows of the improvement matrix, never on the sheet.

**Weaker learnings are shorter, never hidden**. At least three learnings always show all six fields. A learning beyond those three that is weak shows one line: the learning, its score, and why it is weak (Low threat, a date or identity not confirmed, or one self-declared source with no link). It stays pickable on the same footing, and its full fields show when the operator asks.

**The sheet ends on the pick question**, after the blocks: "🎯 Which three lead the [month] review? Any three, folded ones included. Reply with three letters." with the line *No answer: nothing is written. The sheet waits for you.* With three or fewer learnings, the question is instead "🎯 Keep these [n] for the [month] review?", with **A.** Yes, these [n] *(suggested)* · **B.** Something is missing: name it, and the same no-answer line. Corporate events on the sheet count as learnings here.

**The gate protocol.** Present the sheet and wait.

**The gate closes on one condition only: the skill has restated exactly three learnings, and the operator has agreed to that restatement.** Nothing else counts as confirmation.

- **Partial agreement** ("the first two are good"): still at the gate. Restate the full three with the settled two fixed and the third named as open, then ask the single question that resolves it.
- **Modification** ("swap the third for the Groundline ownership finding"): apply it, restate the resulting three, and treat a plain yes as confirmation. Do not return to research.
- **Silence or an unrelated reply**: still at the gate.
- **Anything unclear**: still at the gate. Ask. Never read ambiguity as confirmation.

**Ask at most one question per turn, the one that actually blocks progress.** Everything else becomes a default you have chosen, stated in one line each and flagged as changeable.

**After the three are agreed, the direct recheck comes as its own message**, never on the sheet, so the pick stays the sheet's one question. Header 🔁, the bold point ("[N] direct competitors are due for a recheck. Keep them direct?"), one numbered line per entry from Step 7 with its reason, then **A.** Keep them direct *(suggested)* · **B.** Move one: reply with its number and where, and the line *No answer: they stay direct, and this is asked again next month.* When Step 7 was skipped, its one skip line shows here instead. A keep on a call restamps the call's date. A keep on a proposed move down records the entry as the operator's call, dated that day. A move names the new group. Each answer runs in the write pass: the group 1 entry in `competitor-list.md` is updated, with one Corrections log line for a move. No answer changes nothing.

**A proposed threat score change waits for the operator's yes**. It is listed after the recheck, one line per company with the change and its reason, each answered yes or no. Only a yes sets the score, in the write pass; no answer leaves it unchanged and the proposal stays in the Group rationale.

**If more than one conversation holds an unconfirmed set for the same period**, do not merge them. Name both and ask which is live.

Do not write the monthly review. Do not draft Slack options. Not in any permission mode, including auto.

---

## Phase 2, write, once the gate has closed

### Step 1, restate the confirmed three. First, before anything else.

Open the write run by restating the three confirmed learnings, in one line each, exactly as agreed.

This is the mis-route check. If the routing read the conversation wrongly, or a modification was applied that the operator did not intend, it is visible now, before a page exists.

### Step 2, re-read the writing layer. Blocking.

Read these now. Do not rely on anything read in Phase 1.

- `monthly-review-template.md`
- `language-guidelines.md`, Part 1 system-wide and Part 3 the monthly review, not Part 2
- `about-us.md`, the positioning vocabulary and the reader groups
- `voice.md`, the company's register and every say and never-say word rule; empty means Language Guidelines alone
- `slack-message-template.md`, at the moment of drafting the Slack options

**Before drafting anything, record each file read with its version stamp** in the run record's Log, taken from the file's footer, which is the only stamp each file carries.

Example: `Writing layer read: monthly-review-template.md v1, language-guidelines.md v5, about-us.md v2.2, voice.md [date].`

A version cannot be produced without opening the file, and it catches the failure nobody looks for, reading the right filename at the wrong version. A filename alone proves nothing and must not be written as if it does.

**The operator sees the line only when something is wrong**: a file not found, a footer with no stamp, or a system file (`monthly-review-template.md`, `language-guidelines.md`, `slack-message-template.md`) whose stamp differs from the copy the installed plugin ships. Then one line names the file and what is wrong, before anything is drafted. When every read is as expected, nothing is shown.

### Step 3, write the monthly review

One page per month, never a pair of sibling pages. It holds the three things and the key learnings, the market lens section, and the working record inside a toggle. Structure: `monthly-review-template.md`. Voice: `language-guidelines.md` Part 3.

The opening context states the window, with both dates, as Section 1 of the template sets: `Covers 1 November 2026 to 30 November 2026, calendar month.` The check script fails a review without it.

The working record carries what did not make the cut: the two unselected candidates with their reasoning, the lost-deal table, the direct competitors to recheck with the operator's answers, the Theme Watch matrix, coverage gaps, date traps found, and corrections made.

### Step 4, pre-flight. Against the payload.

Reproduce the pre-flight from `monthly-review-template.md` and the `language-guidelines.md` Part 1 checklist as a visible list, and tick each item **against the final write payload**, including anything composed during the write itself. Not against an earlier draft. Not from memory.

If any item is unchecked, the document is not finished.

### Step 5, write and read back

Write the review as a new dated file in its configured location, then publish it to each configured read layer, per `operating-rules.md` §11. When no read layer is set yet and the operator chose to share, ask for it first, per Choosing a read layer in §11; until it is set, show the review in the conversation and publish nothing. **Publishing, per read layer:**
1. Draw the review from the one source file through that read layer's adapter (`templates/read-layer-adapters.md`): formatting changes, content never does. The yellow highlight, the source blocks and the working record toggle are drawn there, never written per surface.
2. Find the monthly review's index in the Read layer addresses collection and publish the review under it, adding it to the top of the index; create the index only when the collection has none for this read layer. On a Claude Doc the index is the output's one doc: republish the review into it, on top, and keep the earlier ones below it, per `templates/read-layer-adapters.md`. On a Claude Artifact the index is the output's one page: add the review as one more view, per Adding an edition on a Claude Artifact in `operating-rules.md` §11. When the page already holds this month's review, the run stops there and publishes nothing. Never create a new page for a review: a new page is visible to its owner only, and readers would hit a sign-in wall.
3. Append one Read layer addresses row for the review, and one for the index when it was just created. When this step just created the output's page on a Claude Doc or a Claude Artifact, ask the operator to share it, per Sharing a Claude page in `operating-rules.md` §11. At the first share, that ask is part of the confirmation, per After the pick in §11, and is not sent again.
4. Read the published review back and run the weekly digest's check script in parity mode against the source (`skills/weekly-digest/digest_check.py`, command below). On a Claude Doc, check only the newest review: the part of the doc above the first line that opens with "Earlier edition". On a Claude Artifact, check only the new review's view: add `--view` with its view key. A FAIL is fixed on that read layer before the link is handed over.
5. Hand the operator the link to the review on each read layer. The post options link that same address.

**Read every write back before calling it done**, the file and the published review. On Notion this is mandatory: Notion markdown fails silently, so inspect any toggle, callout, table or chip in the returned markdown. After a write that coincided with a connection warning or a timeout, read back before retrying; a reconnect can land the same write twice.

### Step 6, distribution

Draft 3 post options for the review, named after the tool where readers get pinged, same mechanism as the digest: three angles, the 💬 line in the Short message intent from `configuration.md`, and the intent line under the options, per `slack-message-template.md`. Each option links the review on the read layer chosen in `configuration.md`, never the data folder, and log a Digest Impact Tracker row with the channel. Do not auto-post. A monthly document with no distribution does not get read, which is why this step is not optional, unless `configuration.md` sets where readers get pinged to `none`: then skip the options and the tracker row.

### Step 7, archive what is past the window

Last, after distribution, move what is older than the Archive window in `configuration.md` Settings to `archive/`, per `docs/data-contract.md`, Archive. When the data folder is on disk and the script is installed, run `python3 scripts/archive-data.py [data folder] --months [window] --out [scratch folder]`; otherwise, in a Claude project or on Notion, list the same parts by reading. Nothing to move: say nothing. Otherwise show one decision block (`templates/operator-message-blocks.md`) and wait. Its first two lines are the script's first two lines, with the archive folder named by its path. The Read more link is built like the weekly digest's, from the System repository address in `configuration.md`. On Notion, both messages name the Archive page instead of the folder.

```
📦 **Move old history to the archive?**
12 past editions, 40 profile signals and 9 profile notes, all from before 8 June 2026. They go to competitive-intelligence/archive/. Nothing is deleted.

- **A.** Move *(suggested)*
- **B.** Not now

*No answer: nothing moves, and this is asked again next month.* [Read more]([System repository]/blob/main/docs/faq.md#what-happens-when-history-is-archived)
```

A reply in words counts: move or yes is A, not now or no is B. On A, write every file with the project's write tool, or to the Archive page on Notion, adding the value `archived` to a select that lacks it, and read each one back. The answer goes under Asked in this run record, and on A, the script's per-file lines, or the same list by reading, go under its Log, which is written after this step. Then close with one result block. Why it helps comes here, after the action, not before it:

```
📦 **Archived.** 12 past editions, 40 profile signals and 9 profile notes are in competitive-intelligence/archive/.
Weekly digests no longer read them, so they cost less. Your monthly review still does. [Read more]([System repository]/blob/main/docs/faq.md#what-happens-when-history-is-archived)
```

Without a yes, nothing moves, and the next monthly review offers it again.

---

## Sufficiency, trend condition

The trend check is the monthly-only condition of the sufficiency check (`operating-rules.md` §10). Count an archived review's stub as a reality check, and read `archive/` when a comparison reaches past the Archive window. If there is not enough reality check history for a genuine time comparison, do not stretch limited data into a trend. State how many reality checks exist and present current state rather than direction of travel. If a baseline is needed instead, run a dedicated fresh search against the topics in `watch-list.md`, topic by topic, and flag it as a separate step rather than compressing it into the same session.

---

## Gotchas

Real failures from past runs. Each one looked reasonable at the time.

- A reality check over a short history cannot show a trend. State how many periods exist, and do not stretch limited history into a trend.
- A claim that a competitor no longer does something needs the absence bar. One failed retrieval is evidence of a failed retrieval, not of absence.
- A bet missing one of its three tags is excluded, not shown partial.
- A lost-deal pull with no connected source is a line that says so, never a blank table.
- Profiles written before the gate are safe only through the write plan: one blocked line never holds the rest.
- A chip does not replace a sentence. A bare chip line tells the reader nothing.
- A louder namesake can own the search results for a tracked name. Carry the identifier in the query, and tie each finding to the domain or registration number before it is used (§2.2.2).

## Check script

Run the script on the page before the write. It checks shape only, the window line included. PASS means the shape is complete, not that the content is right.

```python
import re, sys, argparse
p = argparse.ArgumentParser()
p.add_argument("file")
p.add_argument("--teams", default="", help="team names from the about-us file, comma separated")
p.add_argument("--sections", default="", help="section headings the page must contain, separated by |")
a = p.parse_args()
t = open(a.file, encoding="utf-8").read()
err = []
def need(ok, msg):
    if not ok: err.append(msg)
for i, line in enumerate(t.splitlines(), 1):
    need(chr(8212) not in line, f"em dash on line {i}")
D = r"\d{1,2} [A-Z][a-z]+ \d{4}"
need(re.search(rf"Covers {D} to {D}", t), "window line missing: 'Covers [first day] to [last day]' in the opening context")
for h in [x.strip() for x in a.sections.split("|") if x.strip()]:
    need(h in t, f"section missing: {h}")
teams = [x.strip() for x in a.teams.split(",") if x.strip()]
for s in re.findall(r"🌟 What's for us:?\s*(.+)", t):
    m = re.search(r"\(([^)]+)\), because", s)
    need(m and (not teams or m.group(1) in teams), f"What's for us line needs 'Action (Team), because proof' with a team from the list: {s[:60]}")
for line in t.splitlines():
    if re.search(r"^\*\*Bet[^*]*\*\*", line):
        need(all(k in line for k in ["Evidence class", "Conviction", "Distance"]), f"bet missing a tag: {line[:60]}")
print("PASS" if not err else "FAIL\n- " + "\n- ".join(err))
sys.exit(1 if err else 0)
```

Command: `python3 monthly_check.py page.md --teams "[team names]" --sections "[section heading]|[section heading]"`

**Parity, on each read layer after publishing.** The monthly review uses the weekly digest's parity mode, which compares section headings, scores and legend lines, in order, and ignores formatting: `python3 skills/weekly-digest/digest_check.py parity page.md --rendered [published review, markdown or HTML]`.

---

*v24*
