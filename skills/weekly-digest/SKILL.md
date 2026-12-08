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
- Neither state exists at all: this is a **research run**. Go to Phase 1.

**Cadence lives in `configuration.md`, not here.** The research pass fires as a scheduled task and stops at the gate. The operator returns to that same conversation to confirm the three, and the write run happens in the same thread. The page is dated the day it is written, not the day it was researched.

**If `configuration.md` records a cadence that does not match how this run was triggered**, say so in the first line of the run, propose the corrected line, and write it once the operator confirms.

**If the earlier conversation is gone**, run a fresh research pass. Do not rebuild the sheet from the profiles. State in the first line of the run that the earlier sheet was not carried over, so the reader knows the candidates come from new research.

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

**If a configuration value is missing, unconfirmed, or does not match the workspace:** find the object through the Data table in `configuration.md`, per `operating-rules.md` §11, show what you found, and ask the operator to confirm before proceeding. If the data folder, the path or the Notion title does not resolve, stop and name the field in `configuration.md` and the exact value you tried, rather than running thin on a missing resource. **Change `configuration.md` only after the operator confirms in chat**, per `operating-rules.md` §11. Never fetch a record by a remembered ID. **Resolve every store before research**, per `operating-rules.md` §11. It says how to check each store's shape, and what a missing, misshaped or empty store stops.

**Check for updates once the stores resolve**, per `operating-rules.md` §12, reading the installed version kept in the latest earlier run's record. When an update line or an update note is due, it opens the run's first message, above everything else. Otherwise nothing about updates shows. The check never stops the run, asks nothing, and writes only the installed version, in the run's record.

### Step 1, set the window

Set the window per `analysis-rules.md` §2.1. It runs from where the previous window ended to the moment this run starts, so read the previous digest's window before assuming a Tuesday to Monday shape.

State in one line on the candidate sheet, where Step 9 places it (after the warning block when there is one; on a first digest the scan dates move into the candidates' title): the window, and the blind spot between the end of the window and publication, per the §2.1 requirement that a split process names it rather than letting a reader assume the window runs to the publication date.

If the run covers more than one window's worth of time, say so in that same line.

### Step 2, orientation

1. Find the existing digests at the Weekly digest location in the Data table (`operating-rules.md` §11) to set the correct next digest number.
2. Read the most recent monthly review, from its location in the Data table, for the current truth baseline. Do not scan competitors cold if a recent reality check exists.
3. Read the previous digest's "Next week watch list" as follow-up entry points.
4. Read the radar names recorded in previous runs' records, to count how often each was seen.
5. Read the topic log's rows for each watch-list topic from earlier run dates, never a row dated today, after the row that holds the last operator choice on that topic, and each topic's pace in `watch-list.md` (Step 3, Topic log).
6. Read whether each earlier run's record notes a quiet market (`operating-rules.md` §10.2), after the record that holds the last answer to a quiet-market proposal, to count the quiet digests in a row. The window that was answered does not count again.
7. Read whether a previous run's record holds an answer to the offer to rename old names (`operating-rules.md` §9, Old names after an update). A recorded answer means the offer is not shown again.
8. Read which companies already have an identity look-back in an earlier run's record (`analysis-rules.md` §2.2.3), so Step 4 runs it only for the others.
9. Read which topics already had a source proposal, and its answer, in an earlier run's record (Step 3), so a topic is not proposed again after an answer.

### Step 3, topic pass. Before any company scan.

Take each topic in `watch-list.md` in order, as its How to use section says: search for what its What we scan for line names, and state "nothing this cycle" as a finding when nothing moved. Record each finding with its event date before opening a single competitor page. Never send company searches in the same batch as, or ahead of, the topic searches.

**Named source first.** When a topic has a Where it moves line, open each source it names before any open search on that topic. A source named without an address is found each run by one search for the source itself, until the operator adds the address; the address found is shown in What this run learned, so the operator can add it. When that search does not find it, it is named as an unread source, with the reason "no address found". The results of that search are not counted in the topic log's Results. Open search runs after, to catch what the named source does not carry. A named source counts as unread for this window when it could not be opened, when its content needs a browser to load, or when it returned only an old stored copy of its page. A source that opens and simply has nothing new in the window counts as read and quiet, not unread: an official body often publishes only a few times a year. An official body whose list of items needs a browser is read each run by one search on its name and the topic, and counts as read when that search opens its items. When a source keeps one page per tracked item, such as one per regulation file, open the pages the topic tracks. A named source the run could not read is named in What this run learned, with the topic, the source and the reason in plain words, like an unread registry source. The topic's open search still runs, but it never stands in for the named source without saying so.

**A regulation topic with no source gets a source search, until the operator picks sources.** When a topic tracks formal movement (laws, rules, standards or licences: adopted, delayed, amended, consultation opened or closed, enforcement date, licence granted or refused) and its Where it moves line names no source, such as a topic just added, the run searches for the places that publish first on it, before the topic's open search: the official body (a regulator, a standards body or a legislator), a trade publication or analyst, a newsletter, and a community where practitioners discuss it. It keeps at most four, one of each kind where one exists, and opens each one: a source counts only when it opens without a browser and carried at least one dated item on the topic that clears the topic's noise floor, within its look-back. The look-back is three months for a trade publication, analyst, newsletter or community. It is twelve months for an official body, which issues only a few formal acts a year. An official body whose list of items needs a browser still counts when one of its dated items opens on its own, found by one search on the body's name and the topic; that note stays in the run's record, and the body is read the same way each run. A source whose items within its look-back all sit under the noise floor is dropped, with that reason, since it would add noise rather than signals. Each is kept in the run's record with its name, its address and one reason, and proposed after the pick (What this run learned). The results of this search are not counted in the topic log's Results. Until the operator answers, the topic runs on open search as before, so nothing is missed while waiting. The run's record keeps the proposal and the answer. Once the operator uses some or all, the topic has a source and is not proposed again; after Not now, or no answer, the next run proposes again; a topic whose Where it moves line is emptied later is proposed again. When no source qualifies, one information line says so, and How you can improve quality today keeps its row for the topic. Any other topic keeps the wide search alone: tested on two datasets in December 2026, kept sources added real signals on laws and standards, where open search returns old commentary and misses the dated step; on market topics they added noise. A topic on court decisions, public tenders, official statistics, analyst rankings, or patents and trademarks gets no source search, and stays on the wide search for now. The first four were too quiet in the test to show a gain. Patent and trademark registers need a browser even for single items.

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

Every company whose website the run opens is checked for signs of a changed identity, and re-checked in the same run on any sign (`analysis-rules.md` §2.2.3). A company with no look-back in any run's record also gets the one-time 12-month look-back, whatever its group, and the run's record keeps it.

The company scan answers what each competitor did about the topics from Step 3. It does not set the agenda by itself. Every query for a competitor carries its website or qualifier from the competitor list, from the first search.

### Step 5, recency gate. Before scoring, not after.

Every finding is written with its event date next to the window before it is scored, and tested against §2.1, including the first-public-disclosure carve-out. A disclosure that is new today is in window for what it discloses even when the underlying work is old.

Anything failing that test **cannot be a candidate for the top three**. It becomes a follow-up tracker row or standing evidence on the profile, and the finding says which.

### Step 6, score

Score every surviving finding on both axes, Talk/Implement and Threat, per §3. Apply source honesty tags per §2.2, with a date and a link on every Layer 2 claim.

**A finding that removes a friction documented in the buyer archetypes scores 4-5**, per §2.9. The friction raises the single Axis 2 number rather than creating a second score, so the sheet still has exactly one figure to order on. Name the friction as the reason for the score, in the same line that carries it.

### Step 7, profile writes, through the write plan (§9)

**Every profile change in this step is one line in the write plan (§9):** the profile, the section, the new text, its origin and certainty tags, and its event date. The plan runs at the end of the research pass, before the gate and without waiting for the selection. A line that fails verification leaves the plan. A blocked line is reported, and it never holds the rest.

**Any corporate event found is one line in the write plan**, typed per §2.5 and written to the competitor's Signal history when the plan runs. Exempt from the gate.

**A profile the plan changes gets its latest-signal fields rewritten** from its latest signal, in the same plan line (`competitor-profile-template.md`, The profiles hub).

**The read layer waits for the gate.** In the write pass, republish every profile the plan changed, per Publishing profiles in `operating-rules.md` §11. When the operator said yes to renaming old names, those rename lines run first (`operating-rules.md` §9, Old names after an update).

**Any company named by a prospect that we do not track triggers a profile setup run**, per §1, regardless of the group outcome. A single mention in passing makes a company a profile, not a group placement.

**Any absence written to a profile meets the bar in §2.2.1 first.** Check whether the claim is bounded or unbounded before choosing how many paths it needs, name the paths in the finding, and record as Reported rather than Confirmed where the bar is not met.

### Step 8, format decision

Digest or Flash Report, decided here and stated to the operator with the candidates.

A Flash Report replaces the numbered digest when **all three** are true: the findings consolidate around one question rather than spreading across competitors, the question has a live business consequence, and the research is mission-depth rather than a weekly scan. If only the first is true, it stays a weekly digest with a strong lead story. A Flash Report is named, not numbered, and does not break the weekly sequence.

### Step 9, the candidate sheet. Fixed format, never skipped.

**This phase exists so the operator chooses. It is never abbreviated, never pre-decided, and never replaced by a finished selection.**

**The sheet's words come from the method.** Text written at run time, such as a Why this one line, calls what the run found a signal, never a move. It names a competitor's placement by its group name, such as adjacent competitor, never by a tier or a bare group number. Words carried over from the operator's own earlier digest stay as written, inside quote marks.

**On a run below the setup test** (`operating-rules.md` §10.1), open with the warning block below, then the window and blind-spot line from Step 1. Otherwise open with the window line.

```
⚠️ **Low quality run**

*This edition is low quality: 2 critical corrections and 1 good practice. The end of this sheet says what to add.*

*Nothing guarantees these findings meet the setup conditions.*

---
```

The warning is one line with the counts, never a list: the list lives once, in How you can improve quality today, so nothing is said twice. The counts are the ❗ and ➕ rows that table will show. On a first digest the empty Evidence Registry is not counted, per `operating-rules.md` §10.1. The caveat line stands alone, in italic, followed by a divider (`---`) that closes the warning block. On every later digest, the window line keeps its `Window:` prefix and timestamps (the check script reads it).

**A first digest opens differently.** On the first digest of a workspace (no previous digest found in Step 2), the window and blind-spot line is left out: the dates live in the candidates' title below, and the published digest still states its window. After the warning block:
- One plain line on the window, opening with ℹ️: "ℹ️ This first edition looks back 12 months, because there is no earlier one to start from."
- One plain line on what was read, replacing the topic pass, eventfulness and format lines: "We read your 3 direct competitors in full, the others only when something changed, and your 2 topics: [each topic named]." Every topic is named, so the operator sees what was covered.
- **How to use this sheet**, as three bullets, worded as below (the words "is low quality, but it" only when the run is below the setup test; otherwise "This first edition already shows real signals from your market."):

```
- This first edition is low quality, but it already shows real signals from your market.
- You are the editor in chief: pick the three signals that matter most to your business, and we write the digest around them together.
- Then share the edition with your team.
```
- Then a divider (`---`), the title **First edition scan [window start date] to [window end date]**, then one italic line on what the scan does not cover, *Anything published after [window end date] is not in this edition.*, then one italic line, *Here are the insights we caught. Pick the three most interesting for your team: they lead the edition.*, then the legend of the codes the candidates use, in italic, with a Read more link to the Reading the outputs section of `docs/using-the-system.md`, built from the System repository address in `configuration.md`, or, while that line is missing or still the example, from the `repository` field of the plugin's `.claude-plugin/plugin.json` (a full address, since the sheet is read outside the repo):

```
🗣️ *Talk: announced, not shipped* · 🔧 *Implement: shipped* · 🔴 *High* · 🟡 *Moderate* · ⚪ *Low threat* · *Self-declared: the company's own words* · *Independent, verified: a third party* [Read more]([System repository]/blob/main/docs/using-the-system.md#reading-the-outputs)
```

and the candidates. The check script reads this title in place of the window line.

**When a regulation finding's score depends on our own coverage and `about-us.md` has no status for that regulation**, score it on its other anchors only, without the coverage trigger, say so on the candidate, and ask for the status as one line at the gate (`operating-rules.md` §10.3). Then the candidates, each with exactly six fields, nothing else:

- **Claim**, one line
- **Event date**, and its position against the window in italic (*inside the window.*)
- **Score**, both axes, both markers, format `🔧 Implement · 🔴 High 4/5`
- **Why it matters**, one line on the business significance of the signal itself
- **Why this one**, one line making the editorial case for spending a slot on it: what it gives a reader that the other candidates do not. Name the specific hook, an escalated follow-up, an open OKR, a live deal, a theme watch struck, a documented archetype friction removed, a claim sales can use this week
- **Source**, origin tag, link

A corporate event, which is never scored (`analysis-rules.md` §2.5), keeps the six fields and its Score field reads *Corporate event, not scored*.

**A candidate weakened by a missing setup input says so on the candidate.** When a skipped or thin input lowered what the system could say about this one finding, one italic line follows Source, after a line break, naming the input and what adding it changes for this finding, never a generic "add more data":
- scored with no place where a competitor could cost you deals, or only on an answer given as a feature: *Scored without your places where a competitor could cost you deals. Adding them ranks this one against what you could lose.*
- about a direct competitor with no confirmed website: *We have no website for Example Pay, so this may concern another company with the same name. Add its website and we confirm it is the right one.*
- a regulation finding with no coverage status, as above: *Scored without your coverage of this rule. We ask for it once you have picked your three.*
The note sits outside the six fields and is shown only on the candidates whose score or search the missing input would have changed: when an input was skipped entirely, a candidate scored on another anchor (a topic, a value driver, the regulation table) carries no note. One note per candidate, for the input that would move its score most. It never repeats the warning block word for word. Tone informs, never blames.

**Where skip costs show on the sheet.** In three places only, each with its own job: the warning line gives the counts, the note says what a gap changed on one finding, and How you can improve quality today says what is missing and what to do. Nowhere else.

**Why it matters and Why this one are different questions and are never merged.** The first is about the signal. The second is about the choice. A signal can matter and still be the wrong use of one of three slots, and that judgement is the operator's to make with the argument in front of them.

After New on your radar, **Escalated follow-ups**, with a bold title, or "none this window". Left out entirely when there is no previous digest, since there is nothing to follow up.

What the run learned that does not match the setup (internally: configuration deltas), and every registry source it could not read, is shown as What this run learned, just before How you can improve quality today, below.

**Spacing and order.** A divider (`---`) between two candidates, with a blank line on each side; one blank line between blocks; every block title in bold, on its own line, followed by a blank line, so it renders as a title and never runs into the line below. Each candidate's first line is its title: the letter and the claim, all in bold ("**A. Example Pay launched...**"), with no Claim label, followed by a blank line like every title; the other fields are labelled lines, each ending with a line break (two trailing spaces) so they render on separate lines, and the labels may be bold. Below the candidates, after a divider (`---`) that closes the list, in this order: New on your radar (when there is a name), Escalated follow-ups (when shown), We're building your memory (when the run has write lines), What this run learned (when there is something), How you can improve quality today, then on a first digest the next-step block.

**How many candidates.** More than there are slots, always, so there is a real choice. Present four or five where four or five survive the recency gate. **If fewer than four survive, say so explicitly as a finding about the window**, and present what there is. Never pad the list with signals that failed Step 5 in order to reach a count.

**Order is mechanical, by threat score, highest first.** That order is not a recommendation. Do not mark any candidate as recommended, preferred, the lead or the obvious three. Do not present a pre-selected top three for approval. The selection is the operator's and the sheet's job is to arm it.

No preamble, no methodology, no narrative, no partial page, beyond the first-digest lines above. This sheet is a decision document for one reader choosing three things. Completeness is the wrong default for it.

**Run the sufficiency check before the gate.** Apply `operating-rules.md` §10: search execution, Fill the gate and Weight. Trace any failure to its cause in order, setup then search execution then market, and state it with its cost. The "fewer than four candidates" line above is the Fill the gate condition; do not report a quiet market until setup and search execution have passed.

**On the sheet, the check is titled How you can improve quality today**, which says the fixes are the operator's to make, placed after the candidates and blocks, near the end. It is a two-column table, a legend line above it in italic, *❗ Critical correction · ➕ Good practice*:

| What's missing | What you do, fastest way |
|---|---|
| ❗ Competitors: [n], at least 8 needed | You name [8 minus n] more: ask your sales lead who came up in your last five deals. |
| ❗ Direct competitors: [n], at least 3 needed | You tell us which ones you lost a deal to this year: your CRM's closed-lost reasons say it. |
| ❗ Website for [name] | You paste one link, so we never confuse it with another company. |
| ❗ Topics to follow: [n], at least 3 needed | You add a topic your team wants each week: ask two teammates what they'd like to hear about. |
| ❗ Places where a competitor could cost you deals: [n], at least 3 needed | You share your strategy note, or finish the sentence "if a competitor got better at ..., we'd lose deals". |
| ➕ Your coverage of [rule] | You tell us after your pick: covered, partial or not. |
| ➕ Deals you lost | You add a closed-lost export from your CRM, the last 12 months. |
| ➕ Who buys from you | You share who signs and who blocks: one line or a sales deck. |
| ➕ Where [topic] moves, how often | You add one source and a pace (weekly, monthly or quarterly) to the topic in your watch list. |

**Which rows show.** A ❗ row for each setup condition not met (`operating-rules.md` §10.1), the empty Evidence Registry excepted on a first digest. A ➕ row only when that gap weakened a finding in this edition, so the operator is never asked for more than sufficiency needs: coverage of a rule when a regulation signal was scored without it; deals you lost when a signal could not be ranked against real deals; who buys from you when a signal shows a buyer's blocker removed the system could not name; where a topic moves and how often, when a topic lacks either. Tone and product direction never block a result and never show here; they stay in setup's recap. Each "What you do" cell starts with "You" and a verb, then the fastest way to get it. When every condition passes and no gap weakened a finding, the block is one line: "Quality: every check passed."

**What this run learned** comes just before it, when the run found something that does not match the setup, or could not read a registry source or a topic's named source, with one italic line: *We noticed these while reading.* Items that need the operator's decision, such as a direct competitor that left the operator's market, are numbered, at most three, each with its choices ("1. Example Pay has left your market: **A.** Keep direct · **B.** Adjacent competitors · **C.** Partners and influencers · **D.** Emerging and niche · **E.** Alternatives buyers already use"; the groups are offered inline, so no second ask follows), and are asked after the pick (Step 10). Items that are information only, such as a setting not yet made, are plain lines. Never a field path alone. **Every registry source the run could not read is named here**, as information lines, so a source that went unread never looks like a quiet competitor. Each line names the company, the source and the reason in plain words: the site showed a browser check instead of content, the site refused the page, the page no longer exists, the site blocks automated reading, the page moved to another site, or another reason in plain words. Sources with the same reason share one line. **A topic's named source the run could not read is named here too**, as an information line, with the topic in place of the company, such as "Regulation: the regulator's consultation page, the site refused the page", or "Regulation: the trade newsletter's page, the site showed only an old stored copy of its page". Topic sources with the same reason share one line among themselves, kept apart from registry sources. An address the run found for a source the topic names without one is an information line, such as "Regulation: the source you name is at [address]. Add it to Where it moves." A registry row with no address is not listed here: when it costs a live path, How you can improve quality today names it. Left out when there is nothing.

**When a regulation topic has no source** (Step 3), What this run learned carries one numbered line per topic, after the identity decisions and before topic flags, in `watch-list.md` order: `1. Better sources found for "[topic]". We ask after your pick.` Each counts toward the three. One that does not fit waits, and is proposed on the next run. A topic with a source proposal this run is not also flagged for No source, and How you can improve quality today drops its Where it moves row. The quiet-market proposal skips a topic with a proposal this run or a recorded answer to one.

The question itself comes in the follow-ups after the three (Step 10), one block per topic, in the setup message shape: the bold header, which carries the point, one line, the sources, then the next-step block. Sources show by name only; their addresses, reasons and any note on how they are read stay in the run's record. Each block is asked on its own, one topic at a time, after the other follow-ups are answered, so a reply always belongs to one block. A reply in words counts the same as a letter, such as "use all", "use 1 and 3" or "not now". Worded as below:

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

Every answer keeps the wide search: A and B add the sources first, before it (Named source first). A and B show the changed Where it moves line of `watch-list.md`, with each address, in the order given, and write it on the operator's yes; B asks for the numbers when they are not in the reply. C writes nothing to the watch list, and the topic is proposed again on the next run. Every answer, Not now included, is kept in the run's record.

**A topic the topic log flags** (Step 3) is one numbered decision in What this run learned. It counts toward the three. When more than three decisions qualify, the other decisions go first, then topic flags in `watch-list.md` order, and a flag that does not fit waits. A flag that waits is treated as unanswered: its row keeps its Cause with no Operator choice, and the next run flags it again if the cause still holds. Worded by cause, with the topic's name as `watch-list.md` writes it:

```
1. Search found nothing about "[topic]" in the last two digests. **A.** Add a source · **B.** Keep it as is
1. "[topic]" found [N] items in [M] digests, all under what we leave out. **A.** Narrow it · **B.** Keep it as is
1. "[topic]" found no signal in [M] digests, though it usually moves [weekly | monthly | quarterly]. **A.** Refine what we look for · **B.** Retire it · **C.** Keep it as is
1. "[topic]" brought [N] signals in the last 8 digests you picked from, and you picked none. **A.** Replace it · **B.** Keep it as is
```

**When the market has been quiet for too many digests in a row** (`operating-rules.md` §10.2, Quiet digests before a proposal in `configuration.md`), What this run learned carries one numbered decision, first among the decisions; when more than three qualify, the others wait in their usual order. It counts toward the three. It never shows on a first digest. The run's record notes whether Fill the gate failed on market grounds when the sheet is shown, whether or not the gate closes, once per window: a rescan of the same window updates that note, and keeps an answer already given in that window without asking again. It names the reason with this run's numbers, and offers one input to widen the watch, in this order: a source for the first topic in `watch-list.md` order that has none, unless How you can improve quality today, a topic flag or a source proposal already names that topic; otherwise more competitors from the sales team. Worded as below:

```
1. Your market has been quiet for [N] digests in a row: [only 2 signals passed the window, and 2 of your 3 direct competitors published nothing]. **A.** Run less often, every [two weeks | month] · **B.** [Add a source for "[topic]" | Add 3 competitors your sales team meets] · **C.** Keep it as is
```

When the digest already runs monthly, A is left out and the options are B and C. When fewer than three candidates are on the sheet, the decision is asked with the sheet, below the candidates, since three may not be there to agree. A slower rhythm shows the changed cadence line of `configuration.md`, writes it on the operator's yes, and reminds the operator to change the scheduled task to match. A wider watch asks one line next, the names or the source, then shows the changed lines of `competitor-list.md` or `watch-list.md` and writes them on yes. Every answer, keep included, is kept in the run's record, and the count starts again. An unanswered proposal records nothing, and the next quiet digest proposes again.

**When a tracked company changed identity** (`analysis-rules.md` §2.2.3), What this run learned carries one numbered decision per company, after the other decisions and before source proposals and topic flags. Each counts toward the three. They come in `competitor-list.md` order, by group then as listed. One that does not fit waits: it is treated as unanswered, asked on the next run, and the company is still not reported as quiet. Each names the change with its date and source, worded as below. A change found by the look-back, dated before the window, adds "(found late)" after its date. The letters never change. When Absorbed competitors in `configuration.md` is set, its option reads *(your setting)* where it stands.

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
- **Keep as is**: nothing is written to the list. The answer is kept in the run's record, and the same sign is not asked again.

**When the store still uses old names from before an update**, What this run learned carries one numbered decision for them (`operating-rules.md` §9, Old names after an update). It counts toward the three. It names each old name with its new one and how many places use it, worded as below. It stays one short question: when more than two names changed, the line names the two most used and says how many others.

```
1. Some of your files and pages still use names from before the last update: Tier is now Group (14 profiles), and Tier 2 is now 2 · Adjacent (5 profiles). Rename them and set the new tag colours? **A.** Yes, rename them · **B.** Keep the old names
```

**New on your radar.** Companies the run found that are not on the competitor list (companies in your space, `analysis-rules.md` §1.1) are shown in one block after the candidates, only when the evidence collected ties them to the operator: a signal on a topic or on a theme watch, or the same buyer and job (§1.2). This is the radar bar in `analysis-rules.md` §1.2, lower than the 4-of-4 bar for a competitor suggestion, because the radar only asks:

```
**🆕 New on your radar**

*We found these while reading. They are not on your list yet.*

- **[Name]:** [what it did, one line]. [Why it concerns you, one line].
- **[Name]** *(seen 3 times)*: [what it did]. [Why it concerns you].

*Only you decide who is a competitor. After your pick, we'll ask about each one.*
```

A name already shown on the radar of a previous edition carries *(seen N times)*, counted from the radar names in previous runs' records, read in Step 2. Every radar name shown is recorded in this run's record. At most three names, the ones tied to the operator most closely. A radar name is never a candidate's competitor field, never counted toward the setup test, and never put on the list without the operator's answer (§1.1).

**We're building your memory.** When the run has write lines, the sheet shows only this block, never the write plan's lines:

```
**We're building your memory**

*From today, every edition adds what it finds to your competitor profiles. Nothing for you to do.* [Read more]([System repository]/blob/main/docs/faq.md#is-this-the-same-as-claudes-memory)
```

The full write plan (§9) stays out of the operator's sheet: it is kept in the run's record, and shown in full only in a test run with writes blocked, where the plan is what gets compared. Each Read more link points to a page in the system's `docs/` folder, built from the System repository address in `configuration.md`, or, while that line is missing or still the example, from the `repository` field of the plugin's `.claude-plugin/plugin.json`, as a full address.

**On a first digest, the sheet closes on a next-step block**, after a divider (`---`) that follows How you can improve quality today, titled **What do you want to do next?**, choices in the setup's format: each choice a bulleted line starting "- **A.**", letter in bold, never a line starting with the bare letter, one suggested:
- Below the setup test: A. Improve quality today, then run a new scan *(suggested)*, which reopens the setup questions on what is missing (`ci-system-setup` Step 1.7, step 5), then runs the digest again · B. Finalize your first edition and share it with your team *(pick the three most important signals above)*.
- At or above it: A. Finalize your first edition and share it with your team *(pick the three most important signals above)* *(suggested)*.
Neither choice recommends a candidate; the order stays mechanical.

### Step 10, the gate protocol

Present the sheet and wait.

**The gate closes on one condition only: the skill has restated exactly three items, and the operator has agreed to that restatement.** Nothing else counts as confirmation.

- **Partial agreement** ("the first two are good"): still at the gate. Restate the full three with the settled two fixed and the third named as open, then ask the single question that resolves it.
- **Modification** ("swap the third for Groundline"): apply it, restate the resulting three, and treat a plain yes as confirmation. Do not return to research, and do not treat a modification as a rejection.
- **Silence or an unrelated reply**: still at the gate. Do not proceed.
- **Anything unclear**: still at the gate. Ask. Never read ambiguity as confirmation, and never resolve it in the direction that lets the run continue.

**On a first digest, the sheet's closing question is the turn's one question.** Choice A, Improve quality today, then run a new scan, leaves the gate open: setup's questions reopen on what is missing, then a new scan replaces this sheet with a new one. Choice B is answered by naming three signals, and the gate rules above apply. A regulation-status ask waits until the three are restated.

**After the three are restated and agreed, one message carries the follow-ups**, as one turn: the regulation-status asks, the numbered decisions from What this run learned (a source proposal comes after them, one Better sources block at a time, worded as above), and one line per New on your radar name. **Each radar name is asked about once per run, here, with the method's groups only** (`analysis-rules.md` §1.3): "Add [name] to your competitors? **A.** Direct competitors · **B.** Adjacent competitors · **C.** Partners and influencers · **D.** Emerging and niche · **E.** Alternatives buyers already use · **F.** Not sure · **G.** Not a competitor". Never "to watch", which is not a group. Each is answered by its number and letter; anything unanswered keeps the current setup. The answer is the confirmation: write it to `competitor-list.md` on the pick and show the changed lines. A group places the name in that group; an answer of direct follows the setup's competitor rules, and the website check of `ci-system-setup` Step 1.5 when the name is ambiguous. Not sure and not a competitor write nothing to the list: only the operator's yes puts a company on it (`analysis-rules.md` §1.1). A not sure name stays a radar name, and can show on the radar again with its seen count. **A flagged topic's answer is written to its topic log row** as Operator choice, through the write plan: add source, narrow, refine, retire, replace or keep. Every answer but keep and retire asks one line next: the source's address, the narrower scope, the new wording, or the new topic. Then, for every answer but keep, show the changed lines of `watch-list.md` and write them on the operator's yes (`docs/data-contract.md`, content documents). A new source goes on the topic's Where it moves line. **Picked is written in the same plan**, on each topic's row for this run: how many of the three picked signals came from that topic. An unanswered flag records nothing, and the next run flags the topic again.

**Ask at most one question per turn, the one that actually blocks progress.** Everything else becomes a default you have chosen, stated in one line each and flagged as changeable.

**If more than one conversation holds an unconfirmed set for the same window**, do not merge them. Name both and ask which is live.

Do not write the digest. Do not draft Slack options. Not in any permission mode, including auto.

---

## Phase 2, write, once the gate has closed

### Step 1, open with the confirmed three and the writing-layer versions. First, before anything else.

The write run's first output is one opening block with two parts, in this order: the three confirmed items restated in one line each, exactly as agreed, then the writing-layer versions line from Step 2. Nothing is drafted, asked or reported before this block is complete.

Producing the versions line requires the Step 2 reads, so do those reads first, silently; the opening block is still the run's first output. A write run that opens with the three picks but no versions line has skipped Step 2 and must stop and complete the block before going on.

This is the mis-route check and the audit stamp in one place. If the routing read the conversation wrongly, or a modification was applied that the operator did not intend, it is visible now, before a page exists, rather than after it is published. And every run states which rule and template versions produced it, so a bad page can be traced to the files that shaped it.

### Step 2, re-read the writing layer. Blocking.

Read these now. Do not rely on anything read in Phase 1.

- `language-guidelines.md`, Part 1 system-wide and Part 2 Weekly Digest, not Part 3
- `digest-template-structure.md`
- `about-us.md`, the positioning vocabulary and the reader groups
- `voice.md`, the company's register and every say and never-say word rule; empty means Language Guidelines alone
- `templates/flash-report-template.md`, only if that format was chosen at the gate

**State each file read with its version stamp in the Step 1 opening block**, taken from the file's own footer. Where a file carries no version, give its Last updated date.

Example: `Writing layer read: language-guidelines.md v5, digest-template-structure.md v2, about-us.md [version], voice.md [date].`

A version cannot be produced without opening the file, and it catches the failure nobody looks for, reading the right filename at the wrong version. A filename alone proves nothing and must not be written as if it does.

### Step 3, closing-line context

Ask once: "Before I write the closing lines, anything specific from this week I should connect to? Office mood, weather, something that happened, a running joke?"

**If it goes unanswered by the time the page is otherwise ready**, draw the closing lines from the window's sharpest signal, state in one line that this is what you did, and continue. Do not hold the page waiting for it.

**The What's for us line** is written only when the user has switched it on in settings. It is off by default. When it is on, it follows the shape in the Slack template, and the human confirms its action at the gate.

### Step 4, draft

**Page title:** `Competitive Intelligence Digest #[N], [Date]`, the date of writing. No em dash, anywhere, including the title.
**Save under:** the Weekly digest location in the Data table, then publish to each read layer through its adapter, per §11.

**A Flash Report** follows the same steps with three differences. Its title is `Flash Report: [the question], [Date]`, named and not numbered. Its structure is the section order in `flash-report-template.md`, which replaces the structure below. It is saved under the Flash report location in the Data table, and its Read layer addresses rows name the flash report as their output, never the weekly digest. On a Claude Doc or a Claude Artifact it gets its own index page; on Notion and in a shared file it sits on the home page or in the shared folder, as every output does.

**Structure, in order:** opening subtitle, Three things to remember (the confirmed set), This week in AI, Regulation watch, Follow-up tracker, Competitor pulse, Opportunities, Next week watch list, two closing lines, credits line. Section by section: `digest-template-structure.md`.

The opening subtitle carries the window and the blind spot, per §2.1.

**On a run below the setup test**, one plain line sits above the opening subtitle, for every reader: "First digest: setup is still thin, so this may miss signals that matter.", naming in plain words what is thin. Never dropped, and never softened into a footnote.

### Step 5, pre-flight. Against the payload.

Reproduce the formatting pre-flight from `language-guidelines.md` Part 1 as a visible list and tick each item **against the final write payload**, including anything composed during the write itself. Not against an earlier draft. Not from memory.

This is where the em dash scan, the inline markers, the grey italic subtitles, the visual legends, the two-axis displays and the source honesty tags are each checked one at a time.

If any item is unchecked, the document is not finished.

### Step 6, write and read back

Write the digest as a new dated file in its configured location, then publish it to each configured read layer, per `operating-rules.md` §11. When no read layer is set yet and the operator chose to share (on a first digest, Finalize your first edition and share it with your team), ask for it first, per Choosing a read layer in §11; until it is set, show the edition in the conversation and publish nothing. **Publishing, per read layer:**
1. Draw the edition from the one source file through that read layer's adapter (`templates/read-layer-adapters.md`): formatting changes, content never does.
2. Find the output's index in the Read layer addresses collection (the weekly digest's, or the flash report's for a Flash Report) and publish the edition under it, adding it to the top of the index; create the index only when the collection has none for this read layer. On a Claude Doc the index is the output's one doc: republish the edition into it, on top, and keep the earlier ones below it, per `templates/read-layer-adapters.md`. On a Claude Artifact the index is the output's one page: add the edition as one more view, per Adding an edition on a Claude Artifact in `operating-rules.md` §11. When the page already holds this edition, the run stops there and publishes nothing. Never create a new page for an edition: a new page is visible to its owner only, and readers would hit a sign-in wall.
3. Append one Read layer addresses row for the edition, and one for the index when it was just created. When this step just created the output's page on a Claude Doc or a Claude Artifact, ask the operator to share it, per Sharing a Claude page in `operating-rules.md` §11. At the first share, that ask is part of the confirmation, per After the pick in §11, and is not sent again.
4. Read the published edition back and run the check script in parity mode against the source. On a Claude Doc, check only the newest edition: the part of the doc above the first line that opens with "Earlier edition". On a Claude Artifact, check only the new edition's view: add `--view` with its view key. A FAIL is fixed on that read layer before the link is handed over.
5. Hand the operator the link to the edition on each read layer. The short message's Read more links that same address.

**Read every write back before calling it done**, the file and the published edition. On Notion this is mandatory: Notion markdown fails silently, so inspect any toggle, callout, table or chip in the returned markdown. After a write that coincided with a connection warning or a timeout, read back before retrying; a reconnect can land the same write twice.

### Step 7, sort your competitors: the first digest, and once more after

When `competitor-list.md` holds names under To sort, the first write run closes with one message under the 🗂️ header, after the digest is written and after the post options. Each name to sort gets one line with what this run found on it (a signal, a page, or nothing found; for a name with no website, a finding is marked as possibly about another company, per `analysis-rules.md` §2.2.2), then a pick of its group in plain words. The written options list all six: adjacent competitors, partners and influencers, emerging and niche, alternatives buyers already use, direct, not sure. The panel per name carries the first four, and direct or not sure are typed. At most four names per message. Not sure keeps a name to sort. A name placed direct gets the website check of `ci-system-setup` Step 1.5 when its name is ambiguous. One line on why: "Placing them sharpens what gets reported and when." The operator's pick is the confirmation: write the placements to `competitor-list.md` and show the changed lines. Never a gate: the digest is already done, and a skipped name stays to sort and is offered again at the next run's close, once.

---

## Post options

**Read `slack-message-template.md` now**, at the moment of drafting, and state its version, for the same reason Phase 2 Step 2 does. Skip this section when `configuration.md` sets where readers get pinged to `none`. Otherwise, name the drafts after that tool, per the template: Slack post options, Teams post options, or post options for another tool.

Generate 3 options for the channel confirmed in `configuration.md`. Channel choice is editorial and varies by edition, so record where it actually went.

**The three options are three angles** on the same three confirmed signals: what happened, the trend, what buyers will hear. With no trend to show, offer two options and say why, per the template. Each keeps the template's shape: the title `📡 Weekly Competitor Digest #[N], [Date]`, three numbered bullets, the 💬 line, then `[Read more](read-layer address)`. Bullets talk about the market and the buyers, never about us.

**The 💬 line follows the Short message intent in `configuration.md`**, the same in all three options. Write it only when the intent can be carried, per the template; otherwise leave it out and say why under the options. The action intent reuses the What's for us action confirmed at the gate.

**Under the options:** while the intent reads "not yet chosen", ask the 💬 question in the template's wording, with this edition's line in each intent that can be carried, and note in the Slack post record that it was asked. Otherwise, the intent line names the intent used and offers each other carried intent with this edition's line, for this edition only. In both cases, end with the one line on keeping Read more a link. A pick swaps the 💬 line only, and changes `configuration.md` only when the operator says so; then quote the changed line.

A closing line is offered on its own, under the options, only when the operator asks for one or `voice.md` sets a funny register. It reuses the Step 3 answer and never asks again.

Do not auto-post. Present the 3 options and let the operator choose.

---

## Analytics, after the post is live

1. Search the configured Slack channel for the digest post.
2. Pull total reactions with emoji breakdown, thread reply count, timestamp.
3. Log to the Digest Impact Tracker, through the write plan, including the Channel field.
4. Prompt the operator to add the read layer's view counts at 24h and one week. None of the four read layers is known to give view counts to a run, so those fields are manual entry only. Never guess them.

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
    need(re.search(r"^Window: .*\d{1,2}:\d{2}.* to .*\d{1,2}:\d{2}", t, re.M) or (re.search(r"^\*\*First edition scan .+ to .+\*\*", t, re.M) and "looks back 12 months" in t), "window line missing or not written as timestamps (or, on a first digest, the First edition scan title with its dates)")
    for topic in topics:
        need(re.search(re.escape(topic), t, re.I), f"no line for topic '{topic}'")
    cands = re.split(r"^(?:\*\*)?[A-Z]\.(?:\*\*)? ", t, flags=re.M)[1:]
    for n, c in enumerate(cands, 1):
        for f in ["Event date:", "Score:", "Source:"]:
            need(f in c, f"candidate {n}: field '{f}' missing")
        need(re.search(r"Source:(\*\*)? \[(Self-declared|Independent, verified)\].*https?://", c), f"candidate {n}: source needs origin tag and URL")
if a.mode == "payload":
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

Command, sheet: `python3 digest_check.py sheet sheet.txt --topics "[topic names]" --teams "[team names]"`
Command, page: `python3 digest_check.py payload page.md --teams "[team names]" --whats-for-us [on or off, the What's for us line setting in configuration.md] --sections "[section heading]|[section heading]"`. The section headings come from `digest-template-structure.md`, or from `flash-report-template.md` for a Flash Report.
Command, parity, after publishing to a read layer: `python3 digest_check.py parity page.md --rendered published.html` (or the markdown the read layer returns). PASS means the same section headings (bold ignored, since bold is formatting), in the same order, the same scores, in the same order, and the same callouts (✏️, 🚩, ✅, 💚, ⚠️ and So what for us), in the same order, as the source. For a competitor profile (a source opening with frontmatter) it also compares every table row, Open questions, the link targets, and, on a Claude page, every field against the page header. On Notion, `--fields` takes the page's properties as returned and checks them against the profile's fields. A File export's frontmatter is checked against the source's. A profile whose fields cannot be checked this way fails. On a Claude Artifact, `--view` names the view to check: the competitor on the profiles page, or the new edition's view key on an output's page. It also fails when a profile's latest-signal fields differ from its newest Signal history row.

---

*v34*
