---
name: weekly-digest
description: "Runs the company's weekly competitive intelligence digest across two runs in one conversation: a research and scoring pass that stops at the operator's gate, and a later write pass that produces the digest, written to its configured location and read layer, and 3 post options for the tool where readers get pinged, then logs analytics after posting. Also decides when findings warrant a Flash Report instead. Trigger phrases: 'run competitive digest', 'run this week's digest', 'weekly digest for [week]'. The research pass runs as a scheduled task on the cadence recorded in configuration.md, and ad hoc when triggered."
---

# Weekly Competitive Digest

*Where files are: the method files (`rules/`, `templates/`, `docs/`) ship with the plugin, two folders above this skill's folder. The operator's files (`configuration.md`, the content documents, profiles, trackers and outputs) are in the data folder, `competitive-intelligence/` in the Claude project (`operating-rules.md` §11).*

## Two runs, one conversation

Route before reading anything else. The routing is the same in every skill: confirmed set, write run; unconfirmed set, gate resume; anything else, research run or still at the gate.

- This conversation holds a **confirmed** candidate set for the current window: this is a **write run**. Go to Phase 2.
- This conversation holds an **unconfirmed or partly confirmed** candidate set: this is a **gate resume**. Go to the gate protocol in Phase 1, Step 10. Do not re-research.
- **Anything else, including any case not clearly one of the above:** treat it as still at the gate and ask. Ambiguity never resolves toward writing.
- This conversation holds an **incomplete search** for the current window, and no candidate set: this is a **search resume**. Go to Phase 1, Step 5.1. Send the status message and finish the search; do not start again from zero.
- Neither state exists at all: this is a **research run**. Go to Phase 1.

**Cadence lives in `configuration.md`, not here.** The research pass fires as a scheduled task and stops at the gate. The operator returns to that same conversation to confirm the three, and the write run happens in the same thread. The page is dated the day it is written, not the day it was researched.

**If `configuration.md` records a cadence that does not match how this run was triggered**, propose the corrected line as a row of the improvements message (Phase 3), and write it once the operator confirms.

**If the earlier conversation is gone**, run a fresh research pass. Do not rebuild the sheet from the profiles. The health line says the sheet comes from new research (Step 9).

**Human gate:** required, every run, both modes. Never skipped, in any permission mode including auto, and not even if the trigger message says "just run it."

---

## Phase 1, research and gate

### Read first, research lens only

- `about-us.md`, read first. It is the lens every signal is judged through. It owns the theme watch list the threat axis scores against, and the buyer archetypes whose documented frictions raise that same score per `analysis-rules.md` §2.9
- `analysis-rules.md`
- `operating-rules.md`
- `competitor-list.md`
- `watch-list.md`
- `configuration.md`, for the Data table, the read layer and the Slack channel

**Do not read the writing files in this phase.** They are read in Phase 2, next to the work they govern. A writing rule read hours before it is applied is a rule that gets dropped.

**Never read `archive/`**, in either phase, a Flash Report included. It holds what is older than the archive window (`docs/data-contract.md`, Archive). An edition moved there leaves a one-line stub, which still counts toward the digest number.

**If a configuration value is missing, unconfirmed, or does not match the workspace:** find the object through the Data table in `configuration.md`, per `operating-rules.md` §11, show what you found, and ask the operator to confirm before proceeding. If the data folder, the path or the Notion title does not resolve, stop and name the field in `configuration.md` and the exact value you tried, rather than running thin on a missing resource. **A store found without a Data table row is used, not asked about.** When `configuration.md` has no Data table, or no row for a store, and the store sits at its usual path in the data folder (`docs/data-contract.md`) in the right shape, the run uses it and searches: no question before the search, since a scheduled run must not wait on one. The run record keeps what was used. Saving the found rows to `configuration.md` is one row of the improvements message (Phase 3), "Save where your data lives", written only on the operator's yes. A store found in more than one place, or not found, still stops the run as below. **Change `configuration.md` only after the operator confirms in chat**, per `operating-rules.md` §11. Never fetch a record by a remembered ID. **Resolve every store before research**, per `operating-rules.md` §11. It says how to check each store's shape, and what a missing, misshaped or empty store stops.

**Check for updates once the stores resolve**, per `operating-rules.md` §12, reading the last run's installed version from the newest earlier weekly, flash or monthly run record that has an Installed version line (`docs/data-contract.md`, Run memory). When an update line or an update note is due, it is the first row of the improvements message (Phase 3), after the digest is delivered. This run record gets its Installed version line only once that message has shown the note, or at its Log when no note was due, so a run whose gate never closes shows it on the next run. Otherwise nothing about updates shows. The check never stops the run, asks nothing, and writes only that line.

**Keep the run record**, per `operating-rules.md` §11, Run memory, and `docs/data-contract.md`, Run memory: create `runs/[date]-weekly-[N].md` when research starts, with its first line; add Progress as research goes; add the Quiet market line when the candidate sheet is shown; add Asked as questions are answered; add Log after the write pass. A run that becomes a Flash Report at the format decision keeps this record and its name, and its Log says so. Read each addition back. Nothing about it shows in a message.

### Step 1, set the window

Set the window per `analysis-rules.md` §2.1. It runs from where the previous window ended to the moment this run starts, so read the previous digest's window before assuming a Tuesday to Monday shape.

State in one line, the Window line of the sheet's full readout (Step 9; the sheet itself shows the window in dates only, and the digest states the blind spot under its title): the window, and the blind spot between the end of the window and publication, per the §2.1 requirement that a split process names it rather than letting a reader assume the window runs to the publication date.

If the run covers more than one window's worth of time, say so in that same line, in a few words.

### Step 2, orientation

1. Find the existing digests at the Weekly digest location in the Data table (`operating-rules.md` §11) to set the correct next digest number.
2. Read the most recent monthly review, from its location in the Data table, for the current truth baseline. Do not scan competitors cold if a recent reality check exists.
3. Read the previous digest's "Next week watch list" as follow-up entry points.
4. Read the Evidence Registry rows of Source type `System check` (`docs/data-contract.md`, Run memory): Radar rows, for how often each radar name was seen, and Identity look-back rows, for which companies already had their look-back, so Step 4 runs it only for the others. Research never scans these rows as sources.
5. Read the topic log's rows for each watch-list topic from earlier run dates, never a row dated today, after the row that holds the last operator choice on that topic, and each topic's pace in `watch-list.md` (Step 3, Topic log).
6. Count the quiet digests in a row (`operating-rules.md` §10.2) from the Quiet market lines of the newest weekly run records in `runs/`, as `docs/data-contract.md`, Run memory, counts them: a Quiet market line under Your answers in `configuration.md` restarts the count from its date. The window that was answered does not count again.
7. Read Your answers in `configuration.md`: an Old names line means the offer to rename old names (`operating-rules.md` §9) is not shown again, and a Keep as is line on a company means the same sign is not asked again (`analysis-rules.md` §2.2.3). Read Not competitors in `competitor-list.md`: those names never show on New on your radar.

### Step 3, topic pass. Before any company scan.

Take each topic in `watch-list.md` in order, as its How to use section says: search for what its What we scan for line names, and state "nothing this cycle" as a finding when nothing moved. Record each finding with its event date before opening a single competitor page. Never send company searches in the same batch as, or ahead of, the topic searches.

**Named source first.** When a topic has a Where it moves line, open each source it names before any open search on that topic. A source named without an address is found each run by one search for the source itself, until the operator adds the address; the address found is shown in the improvements message (Phase 3), so the operator can add it. When that search does not find it, it is named as an unread source, with the reason "no address found". The results of that search are not counted in the topic log's Results. Open search runs after, to catch what the named source does not carry. A named source counts as unread for this window when it could not be opened, when its content needs a browser to load, or when it returned only an old stored copy of its page. A source that opens and simply has nothing new in the window counts as read and quiet, not unread: an official body often publishes only a few times a year. An official body whose list of items needs a browser is read each run by one search on its name and the topic, and counts as read when that search opens its items. When a source keeps one page per tracked item, such as one per regulation file, open the pages the topic tracks. A named source the run could not read is counted on the sheet's health line, and with its reason in plain words in the improvements message (Phase 3), like an unread registry source. The topic's open search still runs, but it never stands in for the named source without saying so. The second search (Step 5.1) looks for the source's own items where they are republished; when it finds them, the source counts as read for this window.

**A regulation topic with no source gets a source search, until the operator picks sources.** When a topic tracks formal movement (laws, rules, standards or licences: adopted, delayed, amended, consultation opened or closed, enforcement date, licence granted or refused) and its Where it moves line names no source, such as a topic just added, the run searches for the places that publish first on it, before the topic's open search: the official body (a regulator, a standards body or a legislator), a trade publication or analyst, a newsletter, and a community where practitioners discuss it. It keeps at most four, one of each kind where one exists, and opens each one: a source counts only when it opens without a browser and carried at least one dated item on the topic that clears the topic's noise floor, within its look-back. The look-back is three months for a trade publication, analyst, newsletter or community. It is twelve months for an official body, which issues only a few formal acts a year. An official body whose list of items needs a browser still counts when one of its dated items opens on its own, found by one search on the body's name and the topic; that note goes under Notes on the body's Evidence Registry row, and the body is read the same way each run. A source whose items within its look-back all sit under the noise floor is dropped, with that reason, since it would add noise rather than signals. Each is kept in the run record's Log with its name, its address and one reason, and proposed in the improvements message (Phase 3). The results of this search are not counted in the topic log's Results. Until the operator answers, the topic runs on open search as before, so nothing is missed while waiting. Once the operator uses some or all, the topic has a source and is not proposed again; after Not now, or no answer, the next run proposes again; a topic whose Where it moves line is emptied later is proposed again. When no source qualifies, the improvements message keeps its Where it moves row for the topic (Phase 3). Any other topic keeps the wide search alone: tested on two datasets in December 2026, kept sources added real signals on laws and standards, where open search returns old commentary and misses the dated step; on market topics they added noise. A topic on court decisions, public tenders, official statistics, analyst rankings, or patents and trademarks gets no source search, and stays on the wide search for now. The first four were too quiet in the test to show a gain. Patent and trademark registers need a browser even for single items.

**Do not restate how many there are.** `watch-list.md` owns the topic list and its length changes; the cap is five with a seat deliberately open. A count written here is a second copy of something another file owns, and it goes stale silently.

**Topic log.** After the recency gate (Step 5), write one topic log line per topic through the write plan: the run date, the topic, Results (how many search results and items read on the topic's named source were about the topic, of any date), Found (how many findings on it passed the recency gate), Signals (how many of those also passed the topic's noise floor), where each signal came from (the topic's named source, the Evidence Registry source, or the page address), and Cause when this run flags the topic. Picked, the number of this topic's signals the operator picked, is written after the pick (Step 10). When a row with the same run date and topic already exists, such as after a rescan the same day, the line updates it. When that row already holds an Operator choice, the rescan keeps its Cause and its choice, and does not ask again. When `topic-log.csv` is missing, the plan creates it with the header row from `docs/data-contract.md`. Every weekly run writes it, whichever format Step 8 picks, a Flash Report included. The rows count weekly runs, not calendar weeks.

**When a topic is flagged.** Count only the runs after the row that holds the topic's last operator choice, this run included. Check the causes in this order and flag the first that holds; a topic flags at most one cause per run:

1. **No source.** Results is 0 in this run and the run before it.
2. **Too broad.** Signals is 0 over the quiet window below, while Found is above 0 in at least half of those runs: everything found sat under the noise floor.
3. **Quieter than its pace.** Signals is 0 over the quiet window: twice the topic's pace, and never fewer than 4 runs. Weekly pace: 4 runs. Monthly: 8 runs. Quarterly: 26 runs. A topic with no pace is read as monthly.
4. **Never picked.** Over the last 8 runs before this one that have a pick, the total of Signals is above 0, and Picked is 0 on every one of them. This run does not count, because its Picked is written after the pick. A run with Picked empty, where no pick was made, is skipped.

A topic with fewer runs than a cause needs is never flagged for it. A topic that moves at its pace and gets picked is never flagged.

**This runs first, deliberately.** A company-by-company scan sets the week's agenda by whoever happened to publish. The topic pass asks what moved on the things we care about, which is the question the digest exists to answer.

### Step 4, company scan

Scan group 1 always, even if quiet. Scan groups 2 to 4, and names held under To sort, only on a change that clears the eventfulness bar, defined in `analysis-rules.md` §1 and set in `configuration.md` (default material). Name the level used.

Every company whose website the run opens is checked for signs of a changed identity, and re-checked in the same run on any sign (`analysis-rules.md` §2.2.3). A company with no Identity look-back row in the Evidence Registry also gets the one-time 12-month look-back, whatever its group, and the run adds that row, dated, with what it found, through the end-of-research write plan (`docs/data-contract.md`, Run memory).

The company scan answers what each competitor did about the topics from Step 3. It does not set the agenda by itself. Every query for a competitor carries its website or qualifier from the competitor list, from the first search.

### Step 5, recency gate. Before scoring, not after.

Every finding is written with its event date next to the window before it is scored, and with the Notes of its source's Evidence Registry row read first: when they say the source's dates cannot be trusted, the date is `🟠 Reported` and the note is quoted beside it (`analysis-rules.md` §2.2). Each date is then tested against §2.1, including the first-public-disclosure carve-out. A disclosure that is new today is in window for what it discloses even when the underlying work is old.

Anything failing that test **cannot be a candidate for the top three**. It becomes a follow-up tracker row or standing evidence on the profile, and the finding says which.

### Step 5.1, finish the search. No pick list before it is complete.

**The pick list is shown only after a complete search.** A pick made on a half-read week gives a weak digest, so the run never asks for one. The search is complete when every part of the plan has run: the topic pass for every topic (Step 3), the group 1 scan, the scan of groups 2 to 4 and names under To sort at the eventfulness bar (Step 4), the identity look-back when it is due, and one second search on every gap below.

**Second search, once, on each gap the search caused.** Check search execution and Fill the gate now (`operating-rules.md` §10.1). Each failure caused by the search, not by setup and not by a quiet market (§10.2), gets one targeted second search, in this order, so the gaps that matter most are closed first:

1. **A group 1 company with no result, or no live path.** Search its name with its website for dated items in the last 90 days: its newsroom, the trade press, a partner's page, a job post.
2. **A named topic source that could not be read.** Look for the same items where they are republished: the source's other pages, a trade publication or newsletter that reports them, an official journal. A copy counts only when it carries the item's own event date.
3. **A group, or names held under To sort, not scanned.** Scan them at the eventfulness bar (Step 4).
4. **Fewer than four signals left.** One wider search per watch-list topic, past the topic's usual sources, within the window.

At most three searches per gap. What the second search finds goes through Step 5 like any finding, then on to scoring. Its results are not counted in the topic log's Results, like the source searches of Step 3. It runs once: no third search, and it never stands in for a setup gap or a quiet market. The run record's Progress keeps each gap, what the second search did and whether it closed it. A gap it closed is never mentioned. A gap still open after it is named in a few words on the health line (Step 9, M3), and in detail in the improvements message (Phase 3). A group 1 company whose sources opened but still show no dated item in the last 90 days has no live path: that is a setup gap in its Evidence Registry, a row of the improvements message, and not on the sheet. A group 1 company with a live path that published nothing in the window is quiet, and counts toward a quiet market (§10.2).

**When the search stops before it is complete** (the session ends, a time limit, a lost connection), the run shows no pick list. The run record's Progress is written as the search goes: after each part of the plan, it keeps what has run and what is left. A run that finds an incomplete search for this window in this conversation is a **search resume** (Two runs, one conversation). It sends one status message, then searches again from where it stopped, never from zero, with the same window:

```
**⏸️ Search incomplete: no pick list yet.**
Stopped before the end: [what is left, in a few words]. Searching again now.
```

It shows the sheet once the search is complete. When the search stops a second time, the status message adds: "*Reply continue to finish it.*"

### Step 6, score

Score every surviving finding on both axes, Talk/Implement and Threat, per §3. Apply source honesty tags per §2.2, with a date and a link on every Layer 2 claim.

**A finding that removes a friction documented in the buyer archetypes scores 4-5**, per §2.9. The friction raises the single Axis 2 number rather than creating a second score, so the sheet still has exactly one figure to order on. Name the friction as the reason for the score, in the same line that carries it.

### Step 7, profile writes, through the write plan (§9)

**Every profile change in this step is one line in the write plan (§9):** the profile, the section, the new text, its origin and certainty tags, and its event date. The plan runs at the end of the research pass, before the gate and without waiting for the selection. A line that fails verification leaves the plan. A blocked line is reported, and it never holds the rest.

**Any corporate event found is one line in the write plan**, typed per §2.5 and written to the competitor's Signal history when the plan runs. Exempt from the gate.

**Every new Signal history row is linked to its story, or to none** (`analysis-rules.md` §2.10). Read the company's story names first, on its Signal history and in its `Story:` rows in the Evidence Registry. A row that is a step of an existing story takes that name in its Story cell, exactly. A row that is a second step towards the same thing as an earlier unnamed row opens a story: both rows get a new name. A row that answers a claim or a problem the company wrote about (an event, a delivery, a partnership or an acquisition that carries the thing, or its first named customer) links that row back into the story. Any other row keeps the cell empty. A webinar, a summit, a demo day, a launch event or a talk at a conference is typed Event. Two rows about one happening count as one step. Each story that gains a step is one more line in the same plan: its `Story: [name]` row, with the new step count and the date of its newest step (`docs/data-contract.md`, Run memory). A Signal history table with no Story column gets it in the same line, with empty cells on the older rows.

**A profile the plan changes gets its latest-signal fields rewritten** from its latest signal, in the same plan line (`competitor-profile-template.md`, The profiles hub).

**The read layer waits for the gate.** In the write pass, republish every profile the plan changed, per Publishing profiles in `operating-rules.md` §11. When the operator said yes to renaming old names, those rename lines run first (`operating-rules.md` §9, Old names after an update).

**Any company named by a prospect that we do not track triggers a profile setup run**, per §1, regardless of the group outcome. A single mention in passing makes a company a profile, not a group placement.

**Any absence written to a profile meets the bar in §2.2.1 first.** Check whether the claim is bounded or unbounded before choosing how many paths it needs, name the paths in the finding, and record as Reported rather than Confirmed where the bar is not met.

### Step 8, format decision

Digest or Flash Report, decided here and stated to the operator with the candidates.

A Flash Report replaces the numbered digest when **all three** are true: the findings consolidate around one question rather than spreading across competitors, the question has a live business consequence, and the research is mission-depth rather than a weekly scan. If only the first is true, it stays a weekly digest with a strong lead story. A Flash Report is named, not numbered, and does not break the weekly sequence.

### Step 9, the candidate sheet. Fixed format, never skipped.

**This phase exists so the operator chooses. It is never abbreviated, never pre-decided, and never replaced by a finished selection.**

**The sheet does one job: the pick of three.** It shows the run's health, the signals and the pick question, nothing else (`language-guidelines.md` Part 4, M1 to M4, M13 and M14; shapes in `templates/operator-message-blocks.md`). Everything that improves a later run waits for the improvements message, after the digest and the post are delivered (Phase 3). That covers the setup gaps, the notes on what a missing input changed, unread sources in detail, New on your radar, the numbered decisions, source proposals, the update line and the first digest's next-step choice. The write plan, versions, timing and files read go to the run record's Log only.

**The sheet's words come from the method.** Text written at run time, such as a Why this one line, calls what the run found a signal, never a move. It names a competitor's placement by its group name, such as adjacent competitor, never by a tier or a bare group number. Words carried over from the operator's own earlier digest stay as written, inside quote marks.

**The sheet opens on its title and one health line**, asking nothing (M1 to M3):

```
**🎯 Pick three signals to lead digest #[N].**
[n] signals found, [start date] to [end date]. [Good run. | Thin run: [what is still missing, in a few words]. | Weak run: [the cause, in a few words].]
```

- **The title** says the task. On a first digest it reads "Pick three signals to lead your first digest."
- **The health line** gives the number of signals that survived the recency gate, the window in dates, then the sufficiency check's verdict in one word, with no advice. Good: every check passed. Thin: the run is below the setup test (`operating-rules.md` §10.1), a gap weakened a signal, or a gap is still open after the second search (Step 5.1). Weak: fewer than four signals survived the recency gate. After Thin or Weak, a few words name what is still missing, every item that applies, always in this order: setup inputs missing, a research pass that stopped early, groups not read, sources not read, the identity look-back not run, then the time covered when it is more than one window. Each is named once: a source or group still not read after the second search, a research pass that stopped early, an identity look-back that did not run, or the setup inputs missing (M3), such as "Thin run: 3 groups and 2 EU sources were not read." A source whose items the second search found elsewhere, and a gap it closed, are not named. When the run covers more than one window's worth of time, or the earlier conversation is gone and the sheet comes from new research, the line says so in a few words. A run below the setup test reads Thin or Weak, never Good.
- **The full readout waits for a request.** The sheet ends on one Details line (M6). When the operator replies "details", the run shows the four-line readout below, then asks the pick question again. The run record's Log keeps it either way.

```
Window: [start date and time] to [end date and time]. Not covered: [end] to publication.
Read: [n] competitors; topics: [each topic named].
Not read: [n] sources: [names, by reason, in a few words] | Not read: none.
Quality: [Good | Thin | Weak]: [n] signals found, [one reason: the first item of the health line's order].
```

**A first digest** (no previous digest found in Step 2) adds "looks back 12 months, since there is no earlier edition" to the health line, and shows the legend of the codes once, in italic, under it, with a Read more link to the Reading the outputs section of `docs/using-the-system.md`, built from the System repository address in `configuration.md`, or, while that line is missing or still the example, from the `repository` field of the plugin's `.claude-plugin/plugin.json` (a full address, since the sheet is read outside the repo):

```
🗣️ *Talk: announced, not shipped* · 🔧 *Implement: shipped* · 🔴 *High* · 🟡 *Moderate* · ⚪ *Low threat* · *Self-declared: the company's own words* · *Independent, verified: a third party* [Read more]([System repository]/blob/main/docs/using-the-system.md#reading-the-outputs)
```

**Then the candidates**, each with exactly six fields, nothing else. A regulation finding whose score depends on our own coverage, when `about-us.md` has no status for that regulation, is scored on its other anchors only, without the coverage trigger, and the coverage ask waits for Phase 3 (`operating-rules.md` §10.3).


- **Claim**, one line
- **Event date**, and its position against the window in italic (*inside the window.*)
- **Score**, both axes, both markers, format `🔧 Implement · 🔴 High 4/5`
- **Why it matters**, one line on the business significance of the signal itself
- **Why this one**, one line making the editorial case for spending a slot on it: what it gives a reader that the other candidates do not. Name the specific hook, an escalated follow-up, an open OKR, a live deal, a theme watch struck, a documented archetype friction removed, a claim sales can use this week
- **Source**, origin tag, link

A corporate event, which is never scored (`analysis-rules.md` §2.5), keeps the six fields and its Score field reads *Corporate event, not scored*.

**Why it matters and Why this one are different questions and are never merged.** The first is about the signal. The second is about the choice. A signal can matter and still be the wrong use of one of three slots, and that judgement is the operator's to make with the argument in front of them.

**A weaker candidate beyond the first three is folded to one line, never hidden** (M17), written "**D. [claim]** · [score] · *Folded: [why it is weak]*": the claim, the score, and why it is weak (Low threat, an event date not confirmed inside the window, a company identity not confirmed, or one self-declared source with no link). It stays pickable on the same footing, and its full fields show when the operator asks. At least three candidates always show all six fields.

**Escalated follow-ups** are signals too, so they stay on the sheet when there are any: one line each, under a bold title, after the candidates. A follow-up that is already a candidate is not repeated there. Left out when there is none, and on a first digest.

**Spacing and order.** A divider (`---`) between two candidates, with a blank line on each side; one blank line between blocks; every block title in bold, on its own line, followed by a blank line, so it renders as a title and never runs into the line below. Each candidate's first line is its title: the letter and the claim, all in bold ("**A. Example Pay launched...**"), with no Claim label, followed by a blank line like every title; the other fields are labelled lines, each ending with a line break (two trailing spaces) so they render on separate lines, and the labels may be bold. Order of the sheet: the title and the health line, on a first digest the legend, the candidates, Escalated follow-ups when shown, the pick question, then the Details line.

**How many candidates.** More than there are slots, always, so there is a real choice. Take every scored finding that survived Step 5, in the order below, and show the first five. A finding scored 1 or 2 is shown only to reach four, never as a fifth. Then show the in-window corporate events of group 1 companies, unscored, newest first, except Positioning rows, which stay in the write plan (`analysis-rules.md` §3). **If fewer than four survive, the health line says so as a finding about the window**, and present what there is. Never pad the list with signals that failed Step 5 in order to reach a count.

**Order is mechanical, by threat score, highest first.** Equal scores follow this order: the lower group number first, with a finding that names no competitor, such as a regulation, after the companies; then Implement before Talk; then the newest event date; then the company name, A to Z. Unscored corporate events come after every scored candidate. That order is not a recommendation. Do not mark any candidate as recommended, preferred, the lead or the obvious three. Do not present a pre-selected top three for approval. The selection is the operator's and the sheet's job is to arm it.

No preamble, no methodology, no narrative, no partial page. No sentence says what the run did step by step (M8). This sheet is a decision document for one reader choosing three things. Completeness is the wrong default for it.

**Run the sufficiency check before the gate.** Apply `operating-rules.md` §10: search execution, Fill the gate and Weight. Trace any failure to its cause in order, setup then search execution then market. Search execution is judged after the second search (Step 5.1): only a gap it did not close counts. Its verdict is the health line; its fixes are rows of the improvements message (Phase 3). Do not report a quiet market until setup and search execution have passed.

**A Flash Report** decided in Step 8 is said in the pick question, in a few words: "This week reads as a Flash Report on [the question]." A weekly digest needs no line.

**The pick question closes the sheet**, the one decision block of the message (M9 to M11), followed by the Details line:

When a candidate is folded, the line reads "Any three, folded ones included. Reply with three letters."

```
**🎯 Which three lead digest #[N]?**

Any three. Reply with three letters.

*No answer: nothing is written. The sheet waits for you.*

Details: reply "details" for the full readout of this run.
```

### Step 10, the gate protocol

Present the sheet and wait.

**The gate closes on one condition only: the skill has restated exactly three items, and the operator has agreed to that restatement.** Nothing else counts as confirmation.

- **Partial agreement** ("the first two are good"): still at the gate. Restate the full three with the settled two fixed and the third named as open, then ask the single question that resolves it.
- **Modification** ("swap the third for Groundline"): apply it, restate the resulting three, and treat a plain yes as confirmation. Do not return to research, and do not treat a modification as a rejection.
- **Details**: show the full readout (Step 9), then ask the pick question again. Still at the gate.
- **Silence or an unrelated reply**: still at the gate. Do not proceed.
- **Anything unclear**: still at the gate. Ask. Never read ambiguity as confirmation, and never resolve it in the direction that lets the run continue.

**The restatement is short**: one line, the three letters each with a few words naming its signal, such as "Your three: A. Example Pay launch · B. Sample Group price cut · C. Exemplo partner deal. Reply yes and I write the post and the digest.", then the line *No answer: nothing is written.* Nothing else rides on it: no other question.

**Picked is written to the topic log on agreement**, through the write plan, on each topic's row for this run: how many of the three picked signals came from that topic.

**Ask at most one question per turn, the one that actually blocks progress.** Everything else becomes a default you have chosen, said once, in the improvements message.

**If more than one conversation holds an unconfirmed set for the same window**, do not merge them. Name both and ask which is live.

Do not write the digest. Do not draft post options. Not in any permission mode, including auto.

---

## Phase 2, write, once the gate has closed

The write run does the core job in order, with nothing in between: the hook message, then the digest and the post. Every suggestion waits for Phase 3.

### Step 1, read the writing layer. Blocking, and silent.

Read these now. Do not rely on anything read in Phase 1.

- `language-guidelines.md`, Part 1 system-wide, Part 2 Weekly Digest and Part 4 Messages to the operator, not Part 3
- `digest-template-structure.md`
- `slack-message-template.md`, unless `configuration.md` sets where readers get pinged to `none`
- `about-us.md`, the positioning vocabulary and the reader groups
- `voice.md`, the company's register and every say and never-say word rule; empty means Language Guidelines alone
- `templates/flash-report-template.md`, only if that format was chosen at the gate

**Record each file read with its version stamp in the run record's Log**, taken from the file's own footer. Where a file carries no version, record its Last updated date. Example: `Writing layer read: language-guidelines.md v21, digest-template-structure.md v8, about-us.md v2.2, voice.md missing.`

A version cannot be produced without opening the file, and it catches the failure nobody looks for, reading the right filename at the wrong version. A filename alone proves nothing and must not be written as if it does.

**The operator sees the line only when something is wrong** (M5): a file not found that the run needs, a footer with no stamp, or a system file whose stamp differs from the copy the installed plugin ships. Then one line names the file and what is wrong, before anything is drafted. An empty or missing `voice.md` is not wrong: Language Guidelines apply alone, and the record says so.

### Step 2, the hook message

**The write run's first message is the hook: the post options for the tool where readers get pinged.** The bullets are the three confirmed signals, so the operator sees again what was agreed before any page exists. This is the mis-route check: if the routing read the conversation wrongly, or a modification was applied that the operator did not intend, it shows here, before a page exists. When `configuration.md` sets where readers get pinged to `none`, there is no hook: go to Step 3, and the result message opens with the three picks in one line, as the mis-route check, and says the digest is ready with no post. When the ping line is not set yet, the hook message opens with the ping question of After the pick in `operating-rules.md` §11 (the pick of a read layer, not the pick of three), asked on its own, "Who needs the short version?", with the line *No answer: the digest waits.*; the options follow its answer. The answer is written to `configuration.md` at once, and the result message shows the changed line. The read layer is never asked here: while it is empty, the edition is shown in the conversation and nothing blocks, per Choosing a read layer in §11 (Step 6).

Name the drafts after that tool, per the template: Slack post options, Teams post options, or post options for another tool. Draft for the channel confirmed in `configuration.md`. Channel choice is editorial and varies by edition, so record where it actually went.

**Up to three options, three angles** on the same three confirmed signals: what happened, the trend, what buyers will hear. An angle shows only when it is real (M17): the trend option when the three signals share a pattern, the buyer option when each signal maps to a question a buyer asks. Each keeps the template's shape: the title `📡 Weekly Competitor Digest #[N], [Date]`, three numbered bullets, the 💬 line, then `Read more`, which links the digest once it is published. Bullets talk about the market and the buyers, never about us.

**The 💬 line follows the Short message intent in `configuration.md`**, the same in every option. Write it only when the intent can be carried, per the template; otherwise leave it out. While the intent reads "not yet chosen", use the template's default and leave the choice to Phase 3. The intent lines the template puts under the options also wait for Phase 3, and the paste tip moves under the final post (Step 6). A closing line is offered only when the operator asks for one or `voice.md` sets a funny register.

The message is the options, then one decision block:

```
**📣 Which post goes out with digest #[N]?**

- **A.** What happened
- **B.** The trend
- **C.** What buyers will hear

*No answer: the digest waits. Reply with a letter, or ask for a change.*
```

Only the shown options are listed. No option is marked suggested: the angle is the operator's call. A reply asking for a change rewrites that option and asks again. A pick swaps the 💬 line only when the operator asks, and changes `configuration.md` only when the operator says so; then quote the changed line.

**The What's for us line** is written only when the user has switched it on in settings. It is off by default. When it is on, it follows the shape in the Slack template, and the human confirms its action at the gate.

### Step 3, draft

**Page title:** `Competitive Intelligence Digest #[N], [Date]`, the date of writing. No em dash, anywhere, including the title.
**Save under:** the Weekly digest location in the Data table, then publish to each read layer through its adapter, per §11.

**A Flash Report** follows the same steps with three differences. Its title is `Flash Report: [the question], [Date]`, named and not numbered. Its structure is the section order in `flash-report-template.md`, which replaces the structure below. It is saved under the Flash report location in the Data table, and its Read layer addresses rows name the flash report as their output, never the weekly digest. On a Claude Doc or a Claude Artifact it gets its own index page; on Notion and in a shared file it sits on the home page or in the shared folder, as every output does.

**Structure, in order:** opening subtitle, Three things to remember (the confirmed set), This week in AI, Regulation watch, Follow-up tracker, Competitor pulse, Opportunities, Next week watch list, two closing lines, credits line. Section by section: `digest-template-structure.md`.

The opening subtitle carries the window and the blind spot, per §2.1.

**The two closing lines** are drawn from the window's sharpest signal. Nothing is asked first. When the operator gives context for them at any point, such as the office mood or a running joke, use it.

**On a run below the setup test**, one plain line sits above the opening subtitle, for every reader: "First digest: setup is still thin, so this may miss signals that matter.", naming in plain words what is thin. Never dropped, and never softened into a footnote.

**The source file is plain Markdown.** Every element is drawn as the File column of `templates/read-layer-adapters.md` draws it: italic with `*`, bold with `**`, a line break with a backslash at the end of the line, a grey line as italic, a score and its markers as plain text. Never an HTML tag such as `<i>`, `<b>`, `<br />`, `<code>` or `<span>`: a Markdown preview, such as the file view in the Claude app, shows them as text. Read layers that need HTML or Notion markup get it from their adapter, at publishing.

### Step 4, pre-flight. Against the payload.

Run the formatting pre-flight from `language-guidelines.md` Part 1 **against the final write payload**, including anything composed during the write itself. Not against an earlier draft. Not from memory. The ticked list goes to the run record's Log, not the chat.

This is where the em dash scan, the inline markers, the grey italic subtitles, the visual legends, the two-axis displays and the source honesty tags are each checked one at a time, and the check script's payload mode confirms the file has no HTML tag.

If any item is unchecked, the document is not finished.

### Step 5, write and read back

Write the digest as a new dated file in its configured location, then publish it to each configured read layer, per `operating-rules.md` §11. When no read layer is set yet, write the file, show the edition in the conversation and publish nothing, per Choosing a read layer in §11; the result message offers to share it (Step 6). **Publishing, per read layer:**
1. Draw the edition from the one source file through that read layer's adapter (`templates/read-layer-adapters.md`): formatting changes, content never does.
2. Find the output's index in the Read layer addresses collection (the weekly digest's, or the flash report's for a Flash Report) and publish the edition under it, adding it to the top of the index; create the index only when the collection has none for this read layer. On a Claude Doc the index is the output's one doc: republish the edition into it, on top, and keep the earlier ones below it, per `templates/read-layer-adapters.md`. On a Claude Artifact the index is the output's one page: add the edition as one more view, per Adding an edition on a Claude Artifact in `operating-rules.md` §11. When the page already holds this edition, the run stops there and publishes nothing. Never create a new page for an edition: a new page is visible to its owner only, and readers would hit a sign-in wall.
3. Append one Read layer addresses row for the edition, and one for the index when it was just created. When this step just created the output's page on a Claude Doc or a Claude Artifact, ask the operator to share it, per Sharing a Claude page in `operating-rules.md` §11. At the first share, that ask is part of the confirmation, per After the pick in §11, and is not sent again.
4. Read the published edition back and run the check script in parity mode against the source. On a Claude Doc, check only the newest edition: the part of the doc above the first line that opens with "Earlier edition". On a Claude Artifact, check only the new edition's view: add `--view` with its view key. A FAIL is fixed on that read layer before the link is handed over.
5. Hand the operator the link to the edition on each read layer (Step 6). The post's Read more links that same address.

**Read every write back before calling it done**, the file and the published edition. On Notion this is mandatory: Notion markdown fails silently, so inspect any toggle, callout, table or chip in the returned markdown. After a write that coincided with a connection warning or a timeout, read back before retrying; a reconnect can land the same write twice.

### Step 6, the result

**One message delivers the core job**, in the result block shape (M1, M16):

```
**📰 Digest #[N] is ready.**
[Link to the edition on each read layer]

[The chosen post, in a code block, its Read more filled with the edition's link, ready to paste]
[The template's paste tip, one italic line]
```

When where readers get pinged is `none`, the post is left out. While no read layer is set, the link is the file in the data folder and the post's Read more waits for one: the message ends on one decision block, "**📤 Share digest #[N] with your team?** **A.** Share it · **B.** Not now", with *No answer: the edition stays in your data folder.* A share opens Choosing a read layer in `operating-rules.md` §11, and the post's link is filled once the edition is published. When a step needs the operator now, such as sharing a page just created (`operating-rules.md` §11), its decision block ends this message. The sharing ask drops its own offer of the post, since the post is already in this message: its options read **A.** I shared it · **B.** Later, with the line *No answer: the page stays visible to you only.* Nothing else rides on it: no versions, no timing, no log notes, no plugin update, no note on how the closing lines were drawn. Do not auto-post.

---

## Phase 3, improve your next run. One message, after the result.

**Once the result is delivered, and its decision block answered when it ends on one, one message gathers every way to sharpen the next run**: the improvement matrix of `templates/operator-message-blocks.md` (M15). It is never a gate. Ignoring it changes nothing in the next run's digest: each item keeps its current setting, and the ones that are asked again come back next week. When there is nothing to suggest, no message is sent.

```
**🛠️ [n] ways to sharpen next week**

| Action | What it improves | Time |
|---|---|---|
| [Verb first, one line] | [What changes for the operator, naming the signal or topic it touches] | ⚡ under 5 min |

*No answer: nothing changes. Reply with a row number to start one.*
```

**Rows.** Eight at most, sorted by impact, under-five-minute rows first within the same impact. Rows of the same kind merge into one, such as "Add sources for 2 topics". Beyond eight, the rest fold into one counted line: "[n] more ways, ask to see them". A row names what it improves in this edition's terms when it can, such as "Ranks signal B against deals you could lose". The rows come from:

- **The sufficiency check.** One row per setup condition not met (`operating-rules.md` §10.1), the empty Evidence Registry excepted on a first digest, and one per gap that weakened a signal this edition: no places where a competitor could cost you deals, a direct competitor with no confirmed website, a group 1 company with no live path after the second search (one row per company, in competitor-list order, such as "Add a dated source for [name]: one place it publishes with dates, such as a LinkedIn page or a newsletter your sales team receives"; it never puts the run below the setup test), a regulation scored without our coverage, no lost deals to rank against, no buyer who signs and blocks, a topic with no source or no pace. Each action starts with a verb and says the fastest way, such as "Name 3 more competitors: ask your sales lead who came up in your last five deals". Tone and product direction never show here; they stay in setup's recap. On a first digest below the setup test, the first row is "Fill the setup gaps, then scan again", which reopens setup's questions on what is missing (`ci-system-setup` Step 1.7, step 5), then runs a new scan.
- **What this run learned** (internally: configuration deltas): what did not match the setup, stores used from their usual path with no Data table row (one row, "Save where your data lives"), every registry source and topic source still unread after the second search (Step 5.1), with the reason in plain words (the site showed a browser check, refused the page, the page no longer exists, the site blocks automated reading, the page moved, the site showed only an old stored copy), and an address found for a source a topic names without one. Sources with the same reason share one row. A registry row with no address shows only when it costs a live path.
- **The decisions**: source proposals, topic flags, a quiet market, changed identities, old names, New on your radar names, names still To sort, and stories that became visible this run. Each is one row. Picking the row opens its question, worded as below, one block at a time.
- **The update line or update note** (`operating-rules.md` §12), as the first row when one is due.
- **The 💬 intent**, while it reads "not yet chosen": one row, "Choose what the 💬 line asks for", which opens the template's question.

**Picking a row.** The operator replies with a row number, or in words. The row opens its own decision block, one at a time, so a reply always belongs to one question. A reply in words counts the same as a letter. Every write that follows shows the changed lines and runs on the operator's yes. When the answer changes a profile already published this run, such as a merge or a rename of old names, the changed profiles are republished, per Publishing profiles in `operating-rules.md` §11.

### The decision rows, worded

**When a regulation topic has no source** (Step 3), the matrix carries one row for it, such as "Use the better sources found for \"[topic]\"". Topics with a proposal share one row. A topic with a source proposal this run is not also flagged for No source, and the sufficiency rows drop its Where it moves row. The quiet-market proposal skips a topic with a proposal this run or a recorded answer to one.

Picking the row opens one block per topic, in the setup message shape: the bold header, which carries the point, one line, the sources, then the next-step block. Sources show by name only; their addresses, reasons and any note on how they are read stay in the run record's Log. Each block is asked on its own, one topic at a time, so a reply always belongs to one block. A reply in words counts the same as a letter, such as "use all", "use 1 and 3" or "not now". Worded as below:

```
**🔎 Better sources for "[topic]"**

Web search misses the official steps on this topic. These places publish them first:

1. [Name]
2. [Name]
3. [Name]

**Next:**
- **A.** Use all [N] *(suggested)*
- **B.** Use some: reply with their numbers
- **C.** Not now
```

Every answer keeps the wide search: A and B add the sources first, before it (Named source first). A and B show the changed Where it moves line of `watch-list.md`, with each address, in the order given, and write it on the operator's yes; B asks for the numbers when they are not in the reply. C, or no answer, writes nothing to the watch list, and the topic is proposed again on the next run. Every answer, Not now included, goes in the run record under Asked.

**A topic the topic log flags** (Step 3) is one row, such as "Review 2 topics that found nothing". Picking it opens one question per topic, in `watch-list.md` order. A flag with no answer keeps its Cause with no Operator choice on its topic log row, and the next run flags it again if the cause still holds. Worded by cause, with the topic's name as `watch-list.md` writes it:

```
1. Search found nothing about "[topic]" in the last two digests. **A.** Add a source · **B.** Keep it as is
1. "[topic]" found [N] items in [M] digests, all under what we leave out. **A.** Narrow it · **B.** Keep it as is
1. "[topic]" found no signal in [M] digests, though it usually moves [weekly | monthly | quarterly]. **A.** Refine what we look for · **B.** Retire it · **C.** Keep it as is
1. "[topic]" brought [N] signals in the last 8 digests you picked from, and you picked none. **A.** Replace it · **B.** Keep it as is
```

**A flagged topic's answer is written to its topic log row** as Operator choice, through the write plan: add source, narrow, refine, retire, replace or keep. Every answer but keep and retire asks one line next: the source's address, the narrower scope, the new wording, or the new topic. Then, for every answer but keep, show the changed lines of `watch-list.md` and write them on the operator's yes (`docs/data-contract.md`, content documents). A new source goes on the topic's Where it moves line.

**When the market has been quiet for too many digests in a row** (`operating-rules.md` §10.2, Quiet digests before a proposal in `configuration.md`), the matrix carries one row for it, such as "Widen the watch: the market has been quiet for 3 digests". It never shows on a first digest. The run record's Quiet market line notes whether Fill the gate failed on market grounds when the sheet is shown, whether or not the gate closes, once per window: a rescan of the same window adds a new line, which counts instead, and keeps an answer already given in that window without asking again. It names the reason with this run's numbers, and offers one input to widen the watch, in this order: a source for the first topic in `watch-list.md` order that has none, unless a sufficiency row, a topic flag or a source proposal already names that topic; otherwise more competitors from the sales team. Picking the row opens it, worded as below:

```
1. Your market has been quiet for [N] digests in a row: [only 2 signals passed the window, and 2 of your 3 direct competitors published nothing]. **A.** Run less often, every [two weeks | month] · **B.** [Add a source for "[topic]" | Add 3 competitors your sales team meets] · **C.** Keep it as is
```

When the digest already runs monthly, A is left out and the options are B and C. A slower rhythm shows the changed cadence line of `configuration.md`, writes it on the operator's yes, and reminds the operator to change the scheduled task to match. A wider watch asks one line next, the names or the source, then shows the changed lines of `competitor-list.md` or `watch-list.md` and writes them on yes. Every answer is one dated Quiet market line under Your answers in `configuration.md` (keep, slower rhythm or wider watch), confirmed in one line as `docs/data-contract.md`, Run memory, sets it, and the count starts again from it. A slower rhythm or a wider watch is also written where it belongs, as above. An unanswered proposal records nothing, and the next quiet digest proposes again.

**When a story becomes visible this run** (`analysis-rules.md` §2.10), with three steps or more, the matrix carries one row, such as "Check 2 new stories on your profiles". The story already shows: this is the level You decide when ready (`language-guidelines.md` M14). Picking the row opens one block per story, worded as below:

```
**🧵 New story: [company], [story name]**

[Company] took [N] steps towards one thing since [month]:

- [date], [step in a few words] 🗣️
- [date], [step in a few words] 🗣️
- [date], [step in a few words] 🔧

It now shows on their profile, and the digest follows each new step.

**Next:**
- **A.** Keep following it *(suggested)*
- **B.** Not a story

*No answer: it keeps showing.*
```

A, or no answer, writes nothing. B writes one dated line under Your answers in `configuration.md`, `- Not a story: [company], [story], [date]`, confirmed in one line as `docs/data-contract.md`, Run memory, sets it. The story leaves the profile at its next change, and no later run shows it or asks again.

**When a tracked company changed identity** (`analysis-rules.md` §2.2.3), the matrix carries one row, such as "Confirm 2 companies that changed: a sale and a rename". Picking it opens one question per company, in `competitor-list.md` order, by group then as listed. One with no answer is asked on the next run, and the company is still not reported as quiet. Each names the change with its date and source, worded as below. A change found by the look-back, dated before the window, adds "(found late)" after its date. The letters never change. When Absorbed competitors in `configuration.md` is set, its option reads *(your setting)* where it stands.

```
1. Example Pay was bought by Sample Group on 3 November 2026[, and now sells under its name | , and still sells as its own product][ (found late)]. How do we track it? **A.** Merge it into Sample Group · **B.** Keep both, linked · **C.** Keep as is for now
1. Example Pay is now called Exemplo, since 3 November 2026[, at exemplo.com; its old website belongs to another company now]. **A.** Use the new name · **B.** Keep as is
1. examplepay.com now belongs to another company, and Example Pay's new website was not found. **A.** Give us its new website · **B.** Remove it from your list · **C.** Keep as is
```

What each answer does, per `analysis-rules.md` §2.2.3, each shown as changed lines of `competitor-list.md` and the profiles and written on the operator's yes:
- **Merge** or **keep both**: the bought company is merged or linked. When Absorbed competitors is not yet chosen, the answer is also written to Absorbed competitors in `configuration.md`, with the changed line shown.
- **Use the new name**: the company is renamed, with its new website when the line names one.
- **Give us its new website**: one line next asks for the address, then it replaces the old one.
- **Remove it from your list**: the company leaves the list; its profile and registry rows stay as history.
- **Keep as is**: nothing is written to the list. One dated line under Your answers in `configuration.md` keeps the answer, confirmed in one line as `docs/data-contract.md`, Run memory, sets it, and the same sign is not asked again.

**When the store still uses old names from before an update**, the matrix carries one row, "Rename old names from before the update" (`operating-rules.md` §9, Old names after an update). Picking it opens one question that names each old name with its new one and how many places use it, worded as below. It stays one short question: when more than two names changed, the line names the two most used and says how many others.

```
1. Some of your files and pages still use names from before the last update: Tier is now Group (14 profiles), and Tier 2 is now 2 · Adjacent (5 profiles). Rename them and set the new tag colours? **A.** Yes, rename them · **B.** Keep the old names
```

**New on your radar.** Companies the run found that are not on the competitor list (companies in your space, `analysis-rules.md` §1.1) show as one row, such as "Look at 2 companies new on your radar", only when the evidence collected ties them to the operator: a signal on a topic or on a theme watch, or the same buyer and job (§1.2). This is the radar bar in `analysis-rules.md` §1.2, lower than the 4-of-4 bar for a competitor suggestion, because the radar only asks. Picking the row shows each name with one line on what it did and why it concerns the operator, then **each radar name is asked about once per run, with the method's groups only** (`analysis-rules.md` §1.3): "Add [name] to your competitors? **A.** Direct competitors · **B.** Adjacent competitors · **C.** Partners and influencers · **D.** Emerging and niche · **E.** Alternatives buyers already use · **F.** Not sure · **G.** Not a competitor". Never "to watch", which is not a group. Each is answered by its number and letter; anything unanswered keeps the current setup. The answer is the confirmation: write it to `competitor-list.md` and show the changed lines. A group places the name in that group; an answer of direct follows the setup's competitor rules, and the website check of `ci-system-setup` Step 1.5 when the name is ambiguous. Not sure writes nothing to the list: only the operator's yes puts a company on it (`analysis-rules.md` §1.1). Not a competitor puts the name, dated, under Not competitors in `competitor-list.md`, confirmed in one line as `docs/data-contract.md`, Run memory, sets it: it is never shown on the radar again, and the operator can remove the line at any time. A not sure name stays a radar name, and can show on the radar again with its seen count.

A name already shown on the radar of a previous edition carries *(seen N times)*, from its Radar row in the Evidence Registry, read in Step 2, plus one for this run unless the row's Last checked already falls in this window, after a rescan, and shown when the row is opened. Every radar name listed in the improvements message adds one to its row, or gets a new row with Seen 1 time, dated this run, written when the message is shown, once per window. A name under Not competitors in `competitor-list.md` is never shown, nor a company named in this run's identity decisions, which already asks about it. At most three names, the ones tied to the operator most closely. A radar name is never a candidate's competitor field, never counted toward the setup test, and never put on the list without the operator's answer (§1.1).

**Names to sort.** When `competitor-list.md` holds names under To sort, the matrix carries one row, "Sort [n] companies into groups", on the first digest and once more after. Picking it opens one message under the 🗂️ header. Each name to sort gets one line with what this run found on it (a signal, a page, or nothing found; for a name with no website, a finding is marked as possibly about another company, per `analysis-rules.md` §2.2.2), plus the setup note when its To sort line carries one ("Looks close to you" or "Looks far from what you do", `ci-system-setup` Step 1.5), which replaces the questions setup no longer asks, then a pick of its group in plain words. The written options list all six: adjacent competitors, partners and influencers, emerging and niche, alternatives buyers already use, direct, not sure. The panel per name carries the first four, and direct or not sure are typed. At most four names per message. Not sure keeps a name to sort. A name placed direct gets the website check of `ci-system-setup` Step 1.5 when its name is ambiguous. One line on why: "Placing them sharpens what gets reported and when." The operator's pick is the confirmation: write the placements to `competitor-list.md` and show the changed lines. Never a gate: the digest is already done, and a skipped name stays to sort and is offered again in the next run's matrix, once.

**A regulation scored without our coverage** (`operating-rules.md` §10.3) is one row, "Tell us your coverage of [rule]", which asks: covered, partial or not. The answer is written to `about-us.md` on the operator's yes, and the next run scores with it.

---

## Analytics, after the post is live

1. Search the configured Slack channel for the digest post.
2. Pull total reactions with emoji breakdown, thread reply count, timestamp.
3. Log to the Digest Impact Tracker, through the write plan, including the Channel field.
4. The read layer's view counts at 24h and one week are manual entry only: none of the four read layers is known to give view counts to a run. Never guess them. When they are missing, the next run's improvements message carries one row to add them.

---

## Gotchas

Real failures from past runs. Each one looked reasonable at the time.

- A guessed address that returns not found proves the guess was wrong, not that the page is absent. Record an absence only after the registered address has been checked.
- An old event promoted now is not an in-window event. Test its event date before scoring it.
- A regulation topic searched only in general search finds old commentary and misses the dated step: propose its sources once, from what opens and carried a real step within its look-back. A market topic stays on general search.
- A topic searched only in general search misses what its own source published. Open the source a topic names under Where it moves first, and say so when it could not be read.
- Topic questions dissolve into a company scan unless the coverage check makes them visible. Run the topic pass before any company scan, and never send company searches in the same batch as, or ahead of, the topic searches.
- An old name or a lost domain makes a renamed or bought company look quiet. On a redirect, a rename or an absorption, re-check the identifier in the same run (`analysis-rules.md` §2.2.3). A new owner that does not sell in our market, such as an investor, is an ownership change: record it, do not ask.
- A name shared with another company returns the wrong company. Every query for a competitor carries its website or qualifier from the competitor list, from the first search, not only after a collision shows.
- Before recording that a competitor published nothing, fetch its own site from the registered website: it is the authoritative path, and an absence that skipped it is not Reported (`analysis-rules.md` §2.2.1).
- A research fetch can blend in text that is not on the source page. Only a quote with its URL reaches the sheet.
- One source's date is not an official date. Use the official publication, or two independent sources.
- A window that ends on a date loses the rest of that day. Record window ends as timestamps.
- One blocked write is one blocked write. Report it, and let the remaining lines run.
- A candidate that fails the recency test cannot be in the top three, however strong it looks.
- A single mention in passing makes a company a profile, not a group placement.
- A louder namesake can own the search results for a tracked name. Carry the identifier in the query, and tie each finding to the domain or registration number before it is used (§2.2.2).

## Check script

Run the script on the sheet before the gate and on the page before the write. It checks shape only. PASS means the shape is complete, not that the content is right.

```python
import re, sys, argparse, html
p = argparse.ArgumentParser()
p.add_argument("mode", choices=["sheet", "payload", "parity"])
p.add_argument("file")
p.add_argument("--topics", default="", help="topic names from the watch list, comma separated")
p.add_argument("--teams", default="", help="team names from the about-us file, comma separated")
p.add_argument("--whats-for-us", default="off", choices=["on", "off"], help="the What's for us line setting in configuration.md")
p.add_argument("--rendered", default="", help="parity mode: the edition as published on a read layer, markdown or HTML")
p.add_argument("--sections", default="", help="section headings the payload must contain, separated by |")
p.add_argument("--view", default="", help="parity mode, a page on a Claude Artifact: the view key to check, a competitor identifier or an edition's view key")
p.add_argument("--fields", default="", help="parity mode, profile on Notion: the page properties as returned, a JSON object")
a = p.parse_args()
t = open(a.file, encoding="utf-8").read()
err = []
def need(ok, msg):
    if not ok: err.append(msg)
for i, line in enumerate(t.splitlines(), 1):
    need(chr(8212) not in line, f"em dash on line {i}")
teams = [x.strip() for x in a.teams.split(",") if x.strip()]
topics = [x.strip() for x in a.topics.split(",") if x.strip()]
if a.mode == "sheet":
    lines = [l for l in t.splitlines() if l.strip()]
    need(len(lines) > 1 and re.match(r"^\*\*🎯 Pick three signals to lead (digest #\d+|your first digest)\.\*\*$", lines[0]), "the sheet must open on its title: Pick three signals to lead digest #[N].")
    need(len(lines) > 1 and re.match(r"^\d+ signals? found, .+ to .+?\. (Good run\.|(Thin|Weak) run: [^.]+(\.[^.]+)*\.)$", lines[1].rstrip()), "the title needs one health line: [n] signals found, [dates]. Good run. | Thin run: ... | Weak run: ...")
    # The sheet does one job, the pick: improvement blocks wait for the message after the result.
    for banned in ["How you can improve quality today", "What this run learned", "New on your radar", "We're building your memory", "Writing layer read", "Low quality run", "What do you want to do next"]:
        need(banned not in t, f"sheet carries '{banned}', which belongs after the result")
    need(not re.search(r"^(Window|Read|Not read|Quality):", t, re.M), "the full readout waits for a request: the sheet shows the health line only")
    need(not re.search(r"Search incomplete", t), "an incomplete search shows no pick list")
    need(len(lines) > 1 and lines[-1].startswith("Details: "), "the sheet ends on a Details line")
    cands = re.split(r"^(?:\*\*)?[A-Z]\.(?:\*\*)? ", t, flags=re.M)[1:]
    for n, c in enumerate(cands, 1):
        if "Folded:" in c.split("\n", 1)[0]:
            continue
        for f in ["Event date:", "Score:", "Source:"]:
            need(f in c, f"candidate {n}: field '{f}' missing")
        need(re.search(r"Source:(\*\*)? \[(Self-declared|Independent, verified)\].*https?://", c), f"candidate {n}: source needs origin tag and URL")
if a.mode == "payload":
    # The source file is plain Markdown: a Markdown preview shows an HTML tag as text.
    body = re.sub(r"(?s)```.*?```", "", t)
    for i, line in enumerate(body.splitlines(), 1):
        m = re.search(r"</?(?:i|b|em|strong|br|code|span|p|div|u|mark|font)\b[^>]*>", line, re.I)
        need(not m, f"HTML tag {m.group(0) if m else ''} in the source file: write it in Markdown")
    for h in [x.strip() for x in a.sections.split("|") if x.strip()]:
        need(h in t, f"section missing: {h}")
if a.mode == "parity":
    def plain(x):
        x = re.sub(r'(<[^>]*?(?<![\w-])icon="([^"]*)"[^>]*>)(\s*)(?!\s*(?:<[^>]+>\s*)*\2)', lambda m: m.group(1) + m.group(3) + m.group(2) + " ", x)
        if re.search(r"<(h[1-6]|p|div|section|table|span|callout|details|aside)\b", x, re.I):
            x = re.sub(r"(?is)<(script|style)\b.*?</\1>", "", x)
            x = re.sub(r"(?i)<h([1-6])[^>]*>", lambda m: "\n" + "#" * int(m.group(1)) + " ", x)
            x = re.sub(r"(?i)<t[dh]\b[^>]*>", "| ", re.sub(r"(?i)</t[dh]>", " ", re.sub(r"(?i)</tr>", "|\n", x)))
            x = re.sub(r"(?i)<br\s*/?>|</(p|div|li|h[1-6]|summary|details|blockquote|aside)>", "\n", x)
            x = html.unescape(re.sub(r"<[^>]+>", "", x))
        return x
    if not a.rendered:
        print("FAIL\n- parity mode needs --rendered"); sys.exit(1)
    raw = open(a.rendered, encoding="utf-8").read()
    if a.view:
        # A Claude profiles page holds every profile as a view: keep only this one.
        mv = re.search(r'(?is)<section[^>]*id="v-' + re.escape(a.view) + r'"[^>]*>(.*?)</section>', raw)
        need(mv, f"no view for {a.view} on the rendered page")
        raw = "<html><body>" + (mv.group(1) if mv else "") + "</body></html>"
    profile, header, fields = t.startswith("---\n"), "", []
    if profile:
        # Frontmatter keys may be the contract's field names or their snake_case form; both read the same.
        # A store built before a field was renamed still reads under the new name (docs/data-contract.md, Renamed fields).
        OLD = {"tier": "group", "tier_rationale": "group_rationale", "latest_move_on": "latest_signal_on", "latest_move": "latest_signal", "latest_move_graded": "latest_signal_graded"}
        fm = lambda x: [(OLD.get(s, s), v) for s, v in ((re.sub(r"[^a-z0-9]+", "_", k.strip().strip('"').lower()).strip("_"), v) for k, v in re.findall(r'^("?[^":\n]+"?)[ \t]*:[ \t]*(.*)$', x, re.M))]
        fields = fm(t.split("\n---\n", 1)[0])
        rfields = []
        if raw.startswith("---\n"):
            # A File export: its fields are frontmatter too.
            rfields = fm(raw.split("\n---\n", 1)[0])
            raw = re.sub(r"\A---\n.*?\n---\n", "", raw, flags=re.S)
        m = re.search(r"(?is)<header\b.*?</header>", raw)
        header = m.group(0) if m else ""
        # A competitor profile: its fields live outside the body (frontmatter in the source, the page header on a Claude page, properties on Notion), so only the body is compared.
        t = re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S)
        raw = re.sub(r"(?is)<header\b.*?</header>", "", raw)
        # The latest-signal fields must match the newest Signal history row, when the profile has that table.
        fd = {k: v.strip().strip('"') for k, v in fields}
        sh = re.search(r"(?s)^## [^\n]*Signal history\n(.*?)(?=^## |\Z)", t, re.M)
        srows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in (sh.group(1) if sh else "").splitlines() if re.match(r"\|\s*\d{4}-\d{2}-\d{2}\s*\|", l)]
        if srows and "latest_signal_on" in fd:
            top = max(srows, key=lambda c: c[0])
            need([fd.get("latest_signal_on", ""), fd.get("latest_signal", ""), fd.get("latest_signal_graded", "")] == [top[0], top[2], top[3]], f"latest-signal fields differ from the newest Signal history row: {top[0]}, {top[2]}, {top[3]}")
    raw_full, body = raw, re.sub(r"(?is)<(script|style)\b.*?</\1>", "", raw)
    r = plain(raw)
    heads = lambda x: [" ".join(h.replace("**", "").split()) for h in re.findall(r"^#{2,3} +(.+)$", x, re.M)]
    scores = lambda x: re.findall(r"(?:🗣️|🔧)[^\n·]*·\s*(?:🔴|🟡|⚪)[^\n]*?\d/5", x)
    for i, line in enumerate(r.splitlines(), 1):
        need(chr(8212) not in line, f"rendered: em dash on line {i}")
    need(heads(t) == heads(r), f"section headings differ: source {heads(t)} vs rendered {heads(r)}")
    legends = lambda x: [" ".join(re.sub(r"^\s*(?:>\s*)?(?:\d+\.\s+|[-*]\s+)?", "", l).replace("*", "").strip(" _").split()) for l in x.splitlines() if " · " in l and not re.search(r"\d/5", l)]
    need(legends(t) == legends(r), "legend lines differ between source and rendered")
    need([" ".join(x.split()) for x in scores(t)] == [" ".join(x.split()) for x in scores(r)], "scores or their order differ between source and rendered")
    marks = lambda x: re.findall(r"✏|🚩|✅|💚|⚠|So what for us", x.replace("\ufe0f", ""))
    need(marks(t) == marks(r), f"callouts differ between source and rendered: source {marks(t)} vs rendered {marks(r)}")
    if profile:
        # Shape: every table row, in order, and the Open questions block, compared as plain words.
        def words(s):
            s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
            return " ".join(re.sub(r"[|`*]", " ", s).split())
        rows = lambda x: [words(l) for l in x.splitlines() if l.strip().startswith("|") and not re.fullmatch(r"[\s|:-]+", l)]
        need(rows(t) == rows(r), "table rows differ between source and rendered")
        need(("Open questions" in t) == ("Open questions" in r), "Open questions present on one side only")
        links = lambda x: re.findall(r'\]\((https?://[^)\s]+)\)|<a\b[^>]*href="(https?://[^"]+)"', x)
        need([u or h for u, h in links(t)] == [u or h for u, h in links(body)], "link targets differ between source and rendered")
        need(header or rfields or a.fields, "profile fields not checked: a Claude page needs its <header>, a File export its frontmatter, and a Notion page --fields with its properties")
        if rfields:
            src, out = dict(fields), dict(rfields)
            need(set(src) == set(out), f"field names differ between source and export: {sorted(set(src) ^ set(out))}")
            for k in src:
                need(words(src[k].strip().strip('"')) == words(out.get(k, "").strip().strip('"')), f"field {k} differs between source and export")
        if a.fields:
            import json
            props = json.load(open(a.fields, encoding="utf-8"))
            names = {"name": "Name", "threat_score": "Threat score", "group": "Group", "category": "Category", "ai_native": "AI-native", "evidence_sources": "Evidence sources", "talk_implement": "Talk/Implement", "group_rationale": "Group rationale", "website": "Website", "linkedin": "LinkedIn", "last_updated": "date:Last updated:start", "latest_signal_on": "date:Latest signal on:start", "latest_signal": "Latest signal", "latest_signal_graded": "Latest signal graded"}
            OLDPROP = {"Group": "Tier", "Group rationale": "Tier rationale", "date:Latest signal on:start": "date:Latest move on:start", "Latest signal": "Latest move", "Latest signal graded": "Latest move graded"}
            bare = lambda s: words(re.sub(r"[^\w\s:/.,;'()-]", "", str(s or "")).strip().strip('"'))
            for k, v in fields:
                if k in names:
                    got = props.get(names[k], props.get(OLDPROP.get(names[k], ""), ""))
                    need(bare(v) == bare(got), f"Notion property {names[k]} differs from the profile field {k}: {got!r} vs {v.strip()!r}")
        if header:
            hw = words(html.unescape(re.sub(r"<[^>]+>", " ", header)) + " " + " ".join(re.findall(r'href="([^"]+)"', header)))
            for k, v in fields:
                v = words(v.strip().strip('"'))
                need(not v or v in hw, f"field {k} missing from the page header: {v}")
if a.mode == "payload" and a.whats_for_us == "on":
    need(re.search(r"🌟 What's for us", t), "the What's for us line is on in configuration.md, but the page has none")
    need(teams, "the What's for us line is on: pass --teams with the team names from the about-us file")
for s in re.findall(r"🌟 What's for us:?\s*(.+)", t):
    m = re.search(r"\(([^)]+)\), because", s)
    need(m and (not teams or m.group(1) in teams), f"What's for us line needs 'Action (Team), because proof' with a team from the list: {s[:60]}")
print("PASS" if not err else "FAIL\n- " + "\n- ".join(err))
sys.exit(1 if err else 0)
```

Command, sheet: `python3 digest_check.py sheet sheet.txt`
Command, page: `python3 digest_check.py payload page.md --teams "[team names]" --whats-for-us [on or off, the What's for us line setting in configuration.md] --sections "[section heading]|[section heading]"`. The section headings come from `digest-template-structure.md`, or from `flash-report-template.md` for a Flash Report.
Command, parity, after publishing to a read layer: `python3 digest_check.py parity page.md --rendered published.html` (or the markdown the read layer returns). PASS means the same section headings (bold ignored, since bold is formatting), in the same order, the same scores, in the same order, and the same callouts (✏️, 🚩, ✅, 💚, ⚠️ and So what for us), in the same order, as the source. For a competitor profile (a source opening with frontmatter) it also compares every table row, Open questions, the link targets, and, on a Claude page, every field against the page header. On Notion, `--fields` takes the page's properties as returned and checks them against the profile's fields. A File export's frontmatter is checked against the source's. A profile whose fields cannot be checked this way fails. On a Claude Artifact, `--view` names the view to check: the competitor on the profiles page, or the new edition's view key on an output's page. It also fails when a profile's latest-signal fields differ from its newest Signal history row.

---

*v39*
