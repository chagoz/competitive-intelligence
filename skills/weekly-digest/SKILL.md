---
name: weekly-digest
description: "Runs the company's weekly competitive intelligence digest across two runs in one conversation: a research and scoring pass that stops at the operator's gate, and a later write pass that produces the digest, written to its configured location and read layer, then up to 3 short post options, ready to paste in any chat tool. Also decides when findings warrant a Flash Report instead. Trigger phrases: 'run competitive digest', 'run this week's digest', 'weekly digest for [week]'. The research pass runs as a scheduled task on the cadence recorded in configuration.md, and ad hoc when triggered."
---

# Weekly Competitive Digest

*Where files are: the method files (`rules/`, `templates/`, `docs/`) ship with the plugin, two folders above this skill's folder. The operator's files (`configuration.md`, the content documents, profiles, trackers and outputs) are in the data folder, `competitive-intelligence/` in the Claude project (`operating-rules.md` §11).*

## Two runs, one conversation

Route before reading anything else. The routing is the same in every skill: confirmed set, write run; unconfirmed set, gate resume; anything else, research run or still at the gate.

- This conversation holds the **question on where the digest lives**, sent after a clear pick on a first digest, and no digest written yet: the reply answers it. Go to Phase 1, Step 10: the answer is written to `configuration.md` and starts the write run once. Do not ask the pick again.
- This conversation holds the **4 things to set up today** message, sent after the result: the digest is already written, so a reply opens the item it names. Go to Phase 3. Do not write the digest again.
- This conversation holds a **confirmed** candidate set for the current window: this is a **write run**. Go to Phase 2.
- This conversation holds an **unconfirmed or partly confirmed** candidate set: this is a **gate resume**. Go to the gate protocol in Phase 1, Step 10. Do not re-research.
- This conversation holds an **incomplete search** for the current window, and no candidate set: this is a **search resume**. Go to Phase 1, Step 5.1. Send the status message and finish the search; do not start again from zero.
- This conversation holds a **stop message** or a **build offer** for the current window (Step 5.2) and no pick list: this is a **stop resume**. Go to Step 5.2 and read the operator's answer.
- None of these exists at all: this is a **research run**. Go to Phase 1.
- **Anything else, including any case not clearly one of the above:** treat it as still at the gate and ask. Ambiguity never resolves toward writing.

**Cadence lives in `configuration.md`, not here.** The research pass fires as a scheduled task and stops at the gate. The operator returns to that same conversation to pick the three (or keep the one or two of a thin week), and the write run happens in the same thread. The page is dated the day it is written, not the day it was researched.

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
- `language-guidelines.md` Part 4, Messages to the operator, and `templates/operator-message-blocks.md`: they govern this phase's messages, the candidate sheet and the stop message
- The competitor profiles, by part only: the parts the profile reading map names for a weekly run (`operating-rules.md` §11, Reading profiles), through `scripts/read-profiles.py --run weekly`, or `--run flash` once the run becomes a Flash Report. Never search the profile files for other parts. A profile the run changes is read whole when its write plan line is written (same section).

**Do not read the other writing files in this phase**, except Part 4 and the message blocks above. They are read in Phase 2, next to the work they govern. A writing rule read hours before it is applied is a rule that gets dropped.

**Never read `archive/`**, in either phase, a Flash Report included. Copying it for the data check, when the data lives in the Claude project, is not reading it (`operating-rules.md` §11, Data in the Claude project). It holds what is older than the archive window (`docs/data-contract.md`, Archive). An edition moved there leaves a one-line stub, which still counts toward the digest number.

**Data in the Claude project.** When the data folder lives in the Claude project, its files are not on disk, so a script cannot open them there. Before each script this skill runs, copy the files it reads to a local working folder with the project's read tool. Run the script there. Write each data file it changes back through the project, then read it back. A page it draws is published from that local copy. A script, a page rebuild or a publish is never skipped because the files are not on disk (`operating-rules.md` §11, Data in the Claude project).

**First, bring the store up to date.** Before reading any profile, run `python3 scripts/migrate-profiles.py <data folder>/profiles --write`, without asking and without a message to the operator (`operating-rules.md` §9, Old names after an update). Before any republish of the Claude profiles page, run `scripts/page-version.py` on the saved page. When it says OLD, rebuild the page with `scripts/render-profiles.py`, run the parity check on every view of the new file, and publish it to the same address only when every view passes; otherwise keep the old page and note it in the run record only (`operating-rules.md` §11). In the write pass, on a Claude Artifact, run `scripts/page-version.py` the same way on the saved digest page and the saved Stories page, every run, whether or not this run adds to them. When it says OLD, run `python3 scripts/refresh-page.py <saved page> <page.html>`: on REFRESHED, publish the new file to the same address first, then add this run's edition or stories to it as usual; on KEPT, keep the old page, add to it as usual and note the reason in the run record only. Send no message to the operator about either.

**If a configuration value is missing, unconfirmed, or does not match the workspace:** find the object through the Data table in `configuration.md`, per `operating-rules.md` §11, show what you found, and ask the operator to confirm before proceeding. When setup's documents are there but the data folder was never built, build it first (Step 5.2). Otherwise, if the data folder, the path or the Notion title does not resolve, stop and name the field in `configuration.md` and the exact value you tried, rather than running thin on a missing resource. **A store found without a Data table row is used, not asked about.** When `configuration.md` has no Data table, or no row for a store, and the store sits at its usual path in the data folder (`docs/data-contract.md`) in the right shape, the run uses it and searches: no question before the search, since a scheduled run must not wait on one. The run record keeps what was used. Saving the found rows to `configuration.md` is one row of the improvements message (Phase 3), "Save where your data lives", written only on the operator's yes. A store found in more than one place, or not found, still stops the run as below, with the stop message of Step 5.2. **Change `configuration.md` only after the operator confirms in chat**, per `operating-rules.md` §11. Never fetch a record by a remembered ID. **Resolve every store before research**, per `operating-rules.md` §11. It says how to check each store's shape, and what a missing, misshaped or empty store stops. A `TO FIX` line from `scripts/check-data.py` never stops the run. It names one fault in new content and its fix, such as a new profile row with no read date. Keep each one for the improvement matrix at the end of the run.

**Check for updates once the stores resolve**, per `operating-rules.md` §12, reading the last run's installed version from the newest earlier weekly, flash or monthly run record that has an Installed version line (`docs/data-contract.md`, Run memory). When an update line or an update note is due, it is the first row of the improvements message (Phase 3), after the digest is delivered. This run record gets its Installed version line only once that message has shown the note, or at its Log when no note was due, so a run whose gate never closes shows it on the next run. Otherwise nothing about updates shows. The check never stops the run, asks nothing, and writes only that line.

**Keep the run record**, per `operating-rules.md` §11, Run memory, and `docs/data-contract.md`, Run memory: create `runs/[date]-weekly-[N].md` when research starts, with its first line; add Progress as research goes; add the Quiet market line when the candidate sheet or the empty-week message is shown; add Read once research ends; add Asked as questions are answered; add Log lines from research onward, as the run reaches each one. A run that becomes a Flash Report at the format decision keeps this record and its name, and its Log says so. Read each addition back. Nothing about it shows in a message.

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
7. Read Your answers in `configuration.md`: a Keep as is line on a company means the same sign is not asked again (`analysis-rules.md` §2.2.3). Read Not competitors in `competitor-list.md`: those names never show on New on your radar.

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

**This runs first, deliberately.** A company-by-company scan sets the week's agenda by whoever happened to publish. The topic pass asks what changed on the things we care about, which is the question the digest exists to answer.

### Step 4, company scan

Scan group 1 always, even if quiet. Scan groups 2 to 4, and names held under To sort, every run too. Report what a group 2 to 4 company or a name to sort did only when it clears the eventfulness bar, defined in `analysis-rules.md` §1 and set in `configuration.md` (default material). Name the level used.

**One line per listed competitor, in the run record's Progress:** `- Scan: [name]. Looked at: [its own sources opened, or a search carrying its website]. Found: [what it found, nothing in the window, or could not be read: the reason].` The name is as the competitor list gives it. Looked at names the address of what was opened, such as its website or its news page, so the check can see it. A search engine's address is not a source. A company with no website yet is searched by its name in quotes: `Looked at: a search for "[name]"`. A competitor written on the list as a bold name with details under it is named as the bold line gives it. A line that covers several companies at once, such as "other names covered by topic searches", never counts: each listed competitor is looked at on its own, from its own sources or a search that carries its website. A group 5 alternative gets its line too: one search for a change in the window, read into the market lens, not scored by the run (`analysis-rules.md` §1). A company that could not be read says so on its line, never "nothing in the window".

Every company whose website the run opens is checked for signs of a changed identity, and re-checked in the same run on any sign (`analysis-rules.md` §2.2.3). A company with no Identity look-back row in the Evidence Registry also gets the one-time 12-month look-back, whatever its group, and the run adds that row, dated, with what it found, through the end-of-research write plan, unless its search could not be read (Step 5.1) (`docs/data-contract.md`, Run memory).

The company scan answers what each competitor did about the topics from Step 3. It does not set the agenda by itself. Every query for a competitor carries its website or qualifier from the competitor list, from the first search.

### Step 5, recency gate. Before scoring, not after.

Every finding is written with its event date next to the window before it is scored, and with the Notes of its source's Evidence Registry row read first: when they say the source's dates cannot be trusted, the date is `🟠 Reported` and the note is quoted beside it (`analysis-rules.md` §2.2). Each date is then tested against §2.1, including the first-public-disclosure carve-out. A disclosure that is new today is in window for what it discloses even when the underlying work is old.

**An item listed without a date on a list or index page is opened**, to read its own date on its own page, before it is kept or dropped. A list that shows no date never drops an item by itself. A list that shows no order is read as newest first. On a list ordered newest first, open the undated items from the top until one is dated before the window, at most ten per source for a group 1 company and three for any other; any left are named as not read in the run record.

Anything failing that test **cannot be a candidate for the top three**. It becomes a follow-up tracker row or standing evidence on the profile, and the finding says which.

### Step 5.1, finish the search. No pick list before it is complete.

**The pick list is shown only after a complete search.** A pick made on a half-read week gives a weak digest, so the run never asks for one. The search is complete when every part of the plan has run: the topic pass for every topic (Step 3), the group 1 scan, the scan of groups 2 to 5 and names under To sort (Step 4), so that every listed competitor has its Scan line, the identity look-back when it is due, and one second search on every gap below. A due look-back always runs before the pick, so the sheet never says it did not run. If the run stops before the look-back, the search is not complete and resumes like any stopped search. When its name search ran but could not be read (refused, failed, or no result opened), it still completes the search: the health line names it, and the company gets no Identity look-back row, so the next run tries again (`analysis-rules.md` §2.2.3).

**Check the Scan lines now, before scoring:** `digest_check.py record` with `--list competitor-list.md` and `--scans-only`, since the write plan has not run yet. Each competitor it names is gap 3 below. On PASS the check prints one line, `- Scan check: PASS, [n] of [n] listed competitors.`: copy it into the run record's Progress. The checks of Step 10 fail without it, or when it comes after the write plan.

**Second search, once, on each gap the search caused.** Check search execution and Fill the gate now (`operating-rules.md` §10.1). Each failure caused by the search, not by setup and not by a quiet market (§10.2), gets one targeted second search, in this order, so the gaps that matter most are closed first:

1. **A group 1 company with no result, or no live path.** Search its name with its website for dated items in the last 90 days: its newsroom, the trade press, a partner's page, a job post.
2. **A named topic source that could not be read.** Look for the same items where they are republished: the source's other pages, a trade publication or newsletter that reports them, an official journal. A copy counts only when it carries the item's own event date.
3. **A group, or names held under To sort, not scanned.** Scan them at the eventfulness bar (Step 4).
4. **Fewer than four signals left.** One wider search per watch-list topic, past the topic's usual sources, within the window.

At most three searches per gap, except gap 3: every competitor the check names is scanned on its own, then the check runs again. When it names the same competitor a second time, first copy its name exactly as the list gives it; if the name already matches, its sources could not be read: its line says `Found: could not be read: [the reason]`, with what was tried under Looked at, the health line names it, and the run goes on. A line that says `could not be read` always passes the check, so the run always has a next move. The check is never run a third time for the same competitor. What the second search finds goes through Step 5 like any finding, then on to scoring. Its results are not counted in the topic log's Results, like the source searches of Step 3. It runs once: no third search, and it never stands in for a setup gap or a quiet market. The run record's Progress keeps each gap, what the second search did and whether it closed it. A gap it closed is never mentioned. A gap still open after it is named in a few words on the health line (Step 9, M3), and in detail in the improvements message (Phase 3). A group 1 company whose sources opened but still show no dated item in the last 90 days has no live path: that is a setup gap in its Evidence Registry, a row of the improvements message, and not on the sheet. A group 1 company with no source that could be read, as Step 3 counts it, and no dated item from the second search in the last 90 days, stops the run before the pick (Step 5.2). A group 1 company with a live path that published nothing in the window is quiet, and counts toward a quiet market (§10.2).

**When the search stops before it is complete** (the session ends, a time limit, a lost connection), the run shows no pick list. The run record's Progress is written as the search goes: after each part of the plan, it keeps what has run and what is left. A run that finds an incomplete search for this window in this conversation is a **search resume** (Two runs, one conversation). It sends one status message, then searches again from where it stopped, never from zero, with the same window:

```
**⏸️ Search incomplete: no pick list yet.**
Stopped before the end: [what is left, in a few words]. Searching again now.
```

It shows the sheet once the search is complete. When the search stops a second time, the status message adds: "*Reply continue to finish it.*"

### Step 5.2, stop before the pick when the digest would mislead

**A run stops when going on would make the digest wrong, not only thinner.** Two causes stop it, and only these:

1. **A direct competitor can't be read.** After the second search (Step 5.1), a group 1 company has no source that could be read, and the second search found no dated item for it in the last 90 days. A source could not be read as Step 3 counts it: blocked, refused, gone, kept failing, needed a browser to load, or returned only an old stored copy. The digest would call it quiet when nothing was read. A source that opened with nothing new is read, not a stop. This stop comes before the fallback tag of `operating-rules.md` §10.5, rule 5, which a run-anyway run then applies.

   **A gap the operator already accepted never stops the run again.** When the operator skipped this company's website at setup's website check, or setup's first digest offer named its missing website and the operator chose Run my first digest now (`ci-system-setup` Step 1.7, step 5), that answer is this stop's Run anyway for that company: the run keeps it in the run record's Asked, sends no stop message for it, and goes on as Run anyway below. Its name search still runs (Step 4), and what it finds goes through Step 5 like any finding. A company with neither answer stops the run as above.
2. **The data folder or the settings can't be read.** Found before research (Read first): the data folder, `configuration.md`, or a store the research reads (the competitor list, the watch list, About us, the Evidence Registry, the profiles) is missing or misshaped (`operating-rules.md` §11). A store found in more than one place keeps §11's question on which one to keep. A store only a later phase uses keeps §11's rule: that phase alone stops when it is reached, with the same message titled "Stopped before [the phase]", and with no Run anyway once the digest is written.

**Setup's documents are there, but the data folder was never built: build it, do not stop.** This holds only on a first run: `about-us.md`, `competitor-list.md` and `watch-list.md` hold real content, and there is no `configuration.md`, no `runs/` and no earlier edition. Setup then closed before its first digest offer was taken. Any other missing part of a folder that has run before stays cause 2, since a rebuilt blank store would lose real data. A store that exists but is misshaped stops the run as cause 2, before anything is built. Otherwise, before research, the run builds what is missing itself by following `ci-system-setup` Phase 2, Part A, steps 2 to 5: the same check, the same plan from `docs/data-contract.md`, and nothing created before the operator's yes. That one yes also covers step 5, so nothing is asked twice. Once the folder is built, one short message quotes the `configuration.md` lines written, each as inline code, as `operating-rules.md` §6 asks, and asks nothing. The build only adds what is missing, and it never overwrites a file that exists. A scheduled run waits for the yes in its conversation, like the pick. Once the folder is built and read back, the run creates its run record, keeps the answer in Asked, and goes on to research as usual, as the first digest. The build offer lists only what is missing, grouped in plain words as setup's plan is, one line each (M1, M9 to M11, M16):

```
**🏗️ Your data folder isn't built yet.**
Your first digest needs it. The run builds it now, then starts:
- Competitor history, past editions and the trackers the system keeps
- Your settings

**Build it and run your first digest?**
**A.** Build and run
**B.** Not now
*No answer: the run waits.*
```

**Not now** creates nothing and ends the run. The next run offers the build again.

**A setup document is missing: stop and send to setup.** When `about-us.md`, `competitor-list.md` or `watch-list.md` is missing or still a template shell, the run has nothing to judge by. It stops before research as cause 2, and the fix line sends the person to setup: "To fix: write `set up competitive intelligence system` in this project." A missing or empty `voice.md` never stops the run (Phase 2, Step 1).

**Everything else carries on.** A quiet week, a topic source not read, a weak topic, a group 1 company whose sources opened but are old, or a missing optional setting never stops the run: each goes on the health line when it weakened the run (Step 9) and in the improvements message (Phase 3).

**The stop message.** One message, before the pick list, asking one thing, in 80 words at most, its Not read lines aside (M1, M3, M9 to M11, M16). The title gives the cause first, then that the run stopped. The second line says what running anyway costs the digest, so the choice is made knowing it (M7), and it never says more than is true: when the name search found a dated item on the company inside the window, even one older than 90 days, it reads "Run anyway, and the digest shows only what a search for [Company] found: news on its own pages would be missed." A company with no website and no source has no failed source to name, so its line reads "Not read: [Company]'s own pages, no website on your list." Several companies share one message: the title and the run-anyway line name them all, and one Not read line per reason names every source that failed for it, whichever company it belongs to, such as "Not read, the site blocks automated reading: Fernwood Advisory blog, Shopform newsroom." Each other reason gets its own line (M3):

```
**🛑 [Company] could not be read, so the run stopped before the pick.**
Run anyway, and the digest says nothing about [Company] this week.
Not read, [the reason in plain words]: [every source that failed for it, by name]. | Not read: [source], [reason].
To fix: send a page where [Company] posts dated news, such as its newsroom, blog or LinkedIn page.

**Fix it, or run anyway?**
**A.** Fixed it
**B.** Run anyway
*No answer: the run waits.*
```

For the data folder or the settings, the title names what is wrong in plain words, then "so the run stopped before research": "Your [file] is missing" when it is not there, "Your [file] is missing a column" or "Your [file] is missing [n] columns" when it is misshaped, "Your data folder is missing" when the folder is not there. The lines under it say what running anyway costs, as above, then where the run looked: the file name and the folder, and the missing columns by name. When what can't be read is the data folder, `configuration.md`, `competitor-list.md`, `watch-list.md` or `about-us.md`, the run would have nothing to run on or nothing to judge by: the cost line says so, such as "Without it, the run does not know which competitors to read.", and the question reads "**Fix it to go on?**", with option A alone and the same silence line.

**The answer.** The run record's Asked keeps it.
- **Fixed it**, or a new address. For a direct competitor: the run sends the new source through the write plan as an Evidence Registry row, searches that company in the window, puts what it finds through Step 5, then goes on to Step 6. For the data folder or the settings: the run starts Phase 1 again from Step 1. When it still can't be read, the stop message shows a second time, then the run waits.
- **Run anyway**: the run goes on without it. The health line reads Thin and names it (Step 9), and the digest carries one line naming the problem (Phase 2, Step 2). Nothing else changes.

A scheduled run that stops waits in its conversation, like the pick.

### Step 6, score

**Scoring starts only after the Step 5.1 scan check has passed and its line is in the run record.** If it has not run, run it now, before any score.

Score every surviving finding on both axes, Talk/Implement and Threat, per §3. Apply source honesty tags per §2.2, with a date and a link on every Layer 2 claim.

**A finding that removes a friction documented in the buyer archetypes scores 4-5**, per §2.9. The friction raises the single Axis 2 number rather than creating a second score, so the sheet still has exactly one figure to order on. Name the friction as the reason for the score, in the same line that carries it.

### Step 7, profile writes, through the write plan (§9)

**Every profile change in this step is one line in the write plan (§9):** the profile, the section, the new text, its origin and certainty tags, and its event date. The plan runs at the end of the research pass, before the gate and without waiting for the selection. It is never put off to the write pass. A line that fails verification leaves the plan. A blocked line is reported, and it never holds the rest. Each line that runs goes in the run record's Log with its result, `Result: written` or `Result: failed, [reason]`, then one line closes the plan: `Write plan ran: [n] written, [m] failed.` (`docs/data-contract.md`, Run memory). Each plan line names its profile, section and change, so no two lines read the same, and a line tried again repeats its text exactly. **A line the last run could not save comes first.** Read the newest earlier weekly run record: each plan line whose last result is `failed` opens this run's plan, as written there.

**Any corporate event found is one line in the write plan**, typed per §2.5, with Talk or Implement judged per §2.5, and written to the competitor's Signal history when the plan runs. Exempt from the gate.

**Every new Signal history row is linked to its story, or to none** (`analysis-rules.md` §2.10). Read the story names first: the company's own, on its Signal history and in its `Story:` rows in the Evidence Registry, then every Name in the story list (`stories/`), so a step towards a story another company already tells takes that story's name. A row that is a step of an existing story takes that name in its Story cell, exactly. A row that is a second step towards the same thing as an earlier unnamed row opens a story: both rows get a new name. A row that answers a claim or a problem the company wrote about (an event, a delivery, a partnership or an acquisition that carries the thing, or its first named customer) links that row back into the story. Any other row keeps the cell empty. A webinar, a summit, a demo day, a launch event or a talk at a conference is typed Event. Two rows about one happening count as one step. Each story that gains a step is one more line in the same plan: its `Story: [name]` row, with the new step count and the date of its newest step (`docs/data-contract.md`, Run memory). A Signal history table with no Story column gets it in the same line, with empty cells on the older rows.

**The story list follows, in the same plan** (`templates/story-template.md`). A story that becomes visible this run gets its record in `stories/`: its fields, derived from its `Story:` rows, and its lede, open question and what it means for us, read against `about-us.md`. A story that gains a step on any company gets its record's derived fields and its three readings rewritten, and its Status turns `Growing`. Each record whose Latest step is now eight weeks old or more gets Status `Quiet`, and nothing else changes on it. A Not a story answer that leaves a story with no visible competitor sets its Status to `Hidden`, in the same plan as the answer's line. When `stories/` is missing, the plan creates it with the first record. A run with no visible story writes nothing there. **A story never claims more steps than its rows.** For each `TO LINK` line from `scripts/check-data.py` (a story whose step count on a company is higher than the Signal history rows that carry its name, archived rows included), the same plan fixes the data, whatever the run found this week. It writes the name in the Story cell of each older row that is a step of that story, judged as for a new row (§2.10); a row it names keeps its other cells as they were. When fewer rows are steps than the count says, the `Story:` row takes the steps found, with its first date and its Last checked from those steps, and the story's record gets its derived fields again in the same line. Below two steps the `Story:` row is deleted, and a record whose story no longer has three steps on any company is removed, so the story no longer shows. Several rows about one happening keep the name and still count one step, so more rows than steps is correct and gets no line. A `TO LINK` line never stops the run or the write pass, is never asked and is never a row of the improvement matrix.

**Every new Signal history row typed Signal or Event carries its threat**, in its Threat cell: the score this run gave that signal on the sheet, with its circle, in the sheet's form (`🔴 High 4/5`). It is the signal's own score, not the competitor's. A signal the run did not score, a corporate event and a positioning change leave the cell empty. The plan never fills the cell on a row written before, so an old row keeps its empty cell. Each new row also carries its Read date and a short Title, in the last two columns (`competitor-profile-template.md`, Signal history).

**A listed competitor with no profile gets a Starter profile, in the same plan.** The data check names them on its `NO PROFILE` line. Where the check is done by reading, or the profiles are on Notion, compare the same way: each name under a group heading of the competitor list against each profile's Name, case aside, and its file name. Each one is one line in the write plan: its starter profile, per Starter profile in `competitor-profile-template.md`, with the name and group the competitor list gives and nothing searched. It is the run's own upkeep: it never asks the operator first, and the profile publishes with the others in the write pass.

**A profile the plan changes gets its latest-signal fields rewritten** from its latest signal, in the same plan line (`competitor-profile-template.md`, The profiles hub).

**The read layer waits for the gate.** In the write pass, republish every profile the plan changed, per Publishing profiles in `operating-rules.md` §11, and the Stories page when the story list changed (`read-layer-adapters.md`, Stories page). On a Claude Artifact, check the drawn Stories page before publishing it: `python3 scripts/check-pages.py [page file]` (`docs/design-system.md`, R1 to R4, R7 and R8). A page that fails is redrawn with the page kit's components. When the page draws the story list faithfully and still fails, keep the data as it is, publish, and write the failing line in one Log line of the run record. On the first digest, no profile is published: the profiles first reach the chosen place with dig deeper (Phase 3).

**Any company named by a prospect that we do not track triggers a profile setup run**, per §1, regardless of the group outcome. A single mention in passing makes a company a profile, not a group placement.

**Any absence written to a profile meets the bar in §2.2.1 first.** Check whether the claim is bounded or unbounded before choosing how many paths it needs, name the paths in the finding, and record as Reported rather than Confirmed where the bar is not met.

### Step 8, format decision

Digest or Flash Report, decided here and stated to the operator with the candidates.

A Flash Report replaces the numbered digest when **all three** are true: the findings consolidate around one question rather than spreading across competitors, the question has a live business consequence, and the research is mission-depth rather than a weekly scan. If only the first is true, it stays a weekly digest with a strong lead story. A Flash Report is named, not numbered, and does not break the weekly sequence.

### Step 9, the candidate sheet. Fixed format, never skipped.

**This phase exists so the operator chooses. It is never abbreviated, never pre-decided, and never replaced by a finished selection.**

**The sheet does one job: the pick of three, or the keep question in a thin week.** It shows the run's health, the signals and the pick question, nothing else (`language-guidelines.md` Part 4, M1 to M4, M13 and M14; shapes in `templates/operator-message-blocks.md`). Everything that improves a later run waits for the improvements message, after the digest and the post are delivered (Phase 3). That covers the setup gaps, the notes on what a missing input changed, unread sources in detail, New on your radar, the numbered decisions, source proposals, the update line and the first digest's next-step choice. The write plan, versions, timing and files read go to the run record's Log only.

**The sheet's words come from the method.** Text written at run time, such as a Why it matters line, calls what the run found a signal, never a move. It names a competitor's placement by its group name, such as adjacent competitor, never by a tier or a bare group number. Words carried over from the operator's own earlier digest stay as written, inside quote marks.

**The sheet opens on its title and one health line**, asking nothing (M1 to M3):

```
**🎯 Pick three signals to lead digest #[N].**
[n] signals found, [start date] to [end date][. | , with gaps: [what is still missing, in a few words]. | , fewer than usual: [the cause, in a few words].]
```

- **The title** says the task. On a first digest it reads "Pick three signals to lead your first digest."
- **The health line** is one sentence: the number of signals that survived the recency gate, the window in dates, then, when the run is not Good, what it lacks, in plain words and with no advice. The verdict word itself (Good, Thin or Weak) stays in the run record and the readout, never on the sheet. Good: every check passed, and the sentence ends after the dates. Thin: the run is below the setup test (`operating-rules.md` §10.1), a gap weakened a signal, a gap is still open after the second search (Step 5.1), or a due identity look-back could not read the search results for a company. Weak: fewer than four signals survived the recency gate. After Thin, ", with gaps:" and after Weak, ", fewer than usual:", then a few words name what is still missing, every item that applies, always in this order: setup inputs missing, groups not read, sources not read, the identity look-back that could not read a company, then the time covered when it is more than one window. Each is named once: a source or group still not read after the second search, a direct competitor with no website on the list, an accepted gap (Step 5.2), named as "no website for [Company]", an identity look-back that could not read the search results for a company, named as "the identity look-back could not read [company]", or the setup inputs missing (M3), named by their plain names, such as "where a competitor could cost you deals", as in "5 signals found, 1 December to 7 December, with gaps: 3 groups and 2 EU sources not read." A source whose items the second search found elsewhere, and a gap it closed, are not named. When the run covers more than one window's worth of time, or the earlier conversation is gone and the sheet comes from new research, the line says so in a few words. A run below the setup test always names its gaps, never ends after the dates. **A setup input the operator skipped is their answer, never a gap**: the line says what the skip changes and that it was skipped, after the dates, never after ", with gaps:", so it never reads as a finding about the market. Where a competitor could cost you deals, skipped, reads ", ranked by threat only, since you skipped where a competitor could cost you deals", as in "5 signals found, 21 December 2025 to 20 December 2026, ranked by threat only, since you skipped where a competitor could cost you deals." Another skipped input reads ", [what it changes], since you skipped [its plain name]". A gap that was not skipped still follows, after ", with gaps:".
- **The full readout waits for a request.** The sheet ends on one Details line (M6). When the operator replies "details", the run shows the readout below, one Not read line per reason (M3), then asks the sheet's question again: the pick, or Keep these [n] in a thin week. The run record's Log keeps it either way.

```
Window: [start date and time] to [end date and time]. Not covered: [end] to publication.
Read: [n] competitors; topics: [each topic named].
Not read, [the reason in a few words]: [the sources that failed for it, by name]. | Not read: [source], [reason]. | Not read: none.
Quality: [Good | Thin | Weak]: [n] signals found, [one reason: the first item of the health line's order].
```

**A first digest** (no previous digest found in Step 2) says nothing of how far it looked back: the dates on the health line show it, such as "5 signals found, 21 December 2025 to 20 December 2026." It shows the legend of the codes once, in italic, under the health line, with only the codes the sheet's candidates show, each worded as the candidates write it, and no link: the sheet is a decision, and the guide's Reading the outputs section of `docs/using-the-system.md` is there when the operator asks:

```
🗣️ *Talk: announced, not shipped* · 🔧 *Implement: shipped* · *Threat to you:* 🔴 *High* · 🟡 *Moderate* · ⚪ *Low* · *Self-declared: the company's own words* · *Independent, verified: from a third party*
```

**Then the candidates**, each with exactly five fields, nothing else. A regulation finding whose score depends on our own coverage, when `about-us.md` has no status for that regulation, is scored on its other anchors only, without the coverage trigger, and the coverage ask waits for Phase 3 (`operating-rules.md` §10.3).


- **Claim**, one line, saying in plain words what changed and for whom. A competitor's own label for its AI, such as "agentic", is never the claim: the claim says what the AI does (`language-guidelines.md`, AI language). A competitor kept with its owner is named as setup's closing recap names it, "[Name], part of [Owner]".
- **Event date**, as read, with the source that reported it when it was not read on the company's own page ("10 September 2026, as reported by Example News"). The outlet named is the outlet of the Source link, never another one. A date inside the window gets no comment; a date not confirmed says so in plain words ("date not confirmed"), never a word on the window
- **Score**, both axes, both markers, then the score's anchor (`operating-rules.md` §10.1, Weight): the friction, the theme watch or the topic it struck, in the operator's words, such as "your topic Agencies reaching 50 staff". Whether Claude proposed the anchor is kept in the run record, never on the sheet. Format `🔧 Implement · 🔴 High 4/5 · [anchor]`. Implement needs evidence that the thing runs, shipped or live: a third party, or the live product seen by the run (`analysis-rules.md`, Axis 1); a claim read only in the company's own announcement is 🗣️ Talk
- **Why it matters**, one plain sentence: what the signal means for the operator, claiming no more than the run read: built from search results, a rank reads "the first [kind of change] we found this year", never "the only" or "the first ever", and, when it helps the choice, what it gives a reader that the other candidates do not, such as an escalated follow-up, an open OKR, a live deal, a theme watch struck, a documented archetype friction removed, or a claim sales can use this week
- **Source**, origin tag (`analysis-rules.md` §2.2) and the link, named by its outlet. One label per source: the certainty grade stays in the run record and the digest, so "Independent, verified" never sits next to a grade that reads as less checked

A corporate event, which is never scored (`analysis-rules.md` §2.5), keeps the five fields. Its Score field shows its Talk or Implement mark, judged per §2.5, then reads, in plain words, *Company change, no threat score*, such as `🗣️ Talk · Company change, no threat score`.

**One why line per candidate** (M16). The operator reads one plain sentence per candidate, and the run record keeps the full case for each.

**A weaker candidate beyond the first three is folded to one line, never hidden** (M17), written "**D. [claim]** · [score] · *Weaker: [why, in plain words]*": the claim, a full sentence on what changed and for whom, so the line alone can be judged, the score, and why it is weaker, in plain words the operator can judge (Low threat, "date not confirmed", "company not confirmed", or "one source, the company's own, with no link"). The sheet never says folded. It stays pickable on the same footing, and its full fields show when the operator asks. On a pick sheet, at least three candidates always show all five fields. Folding is about quality, so a candidate with a fold reason never takes one of the first three places, whatever its score: the first three are the candidates with no fold reason, in the order below, and a candidate with a fold reason comes after them, folded, in that same order among the rest. Only when fewer than three candidates have no fold reason do candidates with one move up, in that order, to fill the first three places, shown in full with their weak point in Why it matters (M17).

**Escalated follow-ups** are signals too, so they stay on the sheet when there are any: one line each, under a bold title, after the candidates. A follow-up that is already a candidate is not repeated there. Left out when there is none, and on a first digest.

**Spacing and order.** A divider (`---`) between two candidates, with a blank line on each side; one blank line between blocks; every block title in bold, on its own line, followed by a blank line, so it renders as a title and never runs into the line below. Each candidate's first line is its title: the letter and the claim, all in bold ("**A. Example Pay launched...**"), with no Claim label, followed by a blank line like every title; the other fields are labelled lines, each ending with a line break (two trailing spaces) so they render on separate lines, and the labels may be bold. Order of the sheet: the title and the health line, on a first digest the legend, the candidates, Escalated follow-ups when shown, the pick question, then the Details line.

**How many candidates.** More than there are slots, always, so there is a real choice. Take every scored finding that survived Step 5, in the order below, and show the first five. A finding scored 1 or 2 is shown only to reach four, never as a fifth. Then show the in-window corporate events of group 1 companies, unscored, newest first, except Positioning rows, which stay in the write plan (`analysis-rules.md` §3). **If fewer than four survive, the health line says so as a finding about the window**, and present what there is. Never pad the list with signals that failed Step 5 in order to reach a count.

**Order is mechanical, by threat score, highest first**, after the fold rule above. Equal scores follow this order: the lower group number first, with a finding that names no competitor, such as a regulation, after the companies; then Implement before Talk; then the newest event date; then the company name, A to Z. Unscored corporate events come after every scored candidate. That order is not a recommendation. Do not mark any candidate as recommended, preferred, the lead or the obvious three. Do not present a pre-selected top three for approval. The selection is the operator's and the sheet's job is to arm it.

No preamble, no methodology, no narrative, no partial page. No sentence says what the run did step by step (M8). This sheet is a decision document for one reader choosing three things, or keeping the one or two a thin week found. Completeness is the wrong default for it.

**Run the sufficiency check before the gate.** Apply `operating-rules.md` §10: search execution, Fill the gate and Weight. Trace any failure to its cause in order, setup then search execution then market. Search execution is judged after the second search (Step 5.1): only a gap it did not close counts. Its verdict is the health line; its fixes are rows of the improvements message (Phase 3). Do not report a quiet market until setup and search execution have passed.

**A Flash Report** decided in Step 8 is said in the pick question, in a few words: "This week reads as a Flash Report on [the question]." A weekly digest needs no line.

**The pick line closes the sheet**, then its silence line and the Details line (M9 to M11). The title already asks the question, so the pick line does not ask it again in bold: it says how to answer. When a candidate is folded, it reads "Reply with any three letters, weaker one included." with one folded, and "weaker ones included" with more. 🎯 is on the sheet's title only, once, since the pick chooses the edition's headline, its three things to remember.

```
Reply with any three letters.

*No answer: nothing is written until you pick.*

Details: reply "details" for the dates and sources behind each signal.
```

**A thin week: one or two candidates.** When only one or two candidates survive Step 5, there is nothing to pick from, so the sheet asks the operator to keep them for a short edition, or to fix what caused the thin week and scan this week again. It never asks for three. The title says how many: "**🎯 Two signals for digest #[N].**" or "**🎯 One signal for digest #[N].**" (on a first digest, "for your first digest"). The health line stays as above. Every candidate shows in full. The question replaces the pick question, before the Details line. Its options continue the letters after the candidates, so a reply never means two things (M12): with two candidates the options are C and D, with one they are B and C. With one candidate the question reads "**🎯 Keep this one for digest #[N]?**".

```
**🎯 Keep these [n] for digest #[N]?**
[One line: Quiet market. | The cause, in a few words.]

- **[next letter].** Short edition
- **[letter after].** Fix, then search again

*No answer: nothing is written. We wait for your reply.*
```

**The cause sits under the question, and no option is marked.** The sufficiency check traces the thin week to its cause, in order: setup, then search execution, then the market (`operating-rules.md` §10). The line under the question names it: when setup or search execution caused it, a fix can bring back what the market said; when the market itself was quiet, there is nothing to fix. Options carry no mark (M10), and with no answer nothing is written. The cause always sits on the line under the question, never in an option: labels stay at five words or fewer, each clear on its own (M10).

**An empty week: no candidate.** When no candidate survives Step 5, there is no sheet and no edition. The run sends one message instead:

```
**📭 No edition this week.**
Nothing new was worth sharing, [start date] to [end date]. [The market was quiet. | But we may have missed news: your setup [has no page where [company] posts dated news], every gap that applies, in the health line's order (above).]

- **A.** Skip this week
- **B.** [Search again | Fix, then search again]

*No answer: no edition is written. We wait for your reply.*

Details: reply "details" for the sources behind this week.
```

The empty week works the same way: the message names the cause, and no option is marked. When the market was quiet, nothing needs fixing, so B reads Search again: the run scans the same window again at once, from Step 3, with no fix message. Skipping writes only the run record: no edition, no hub row, no post options. The run record's Log says the week was skipped and why.

**Fix, then search again.** On that answer, the run names the one fix, in the operator's terms, and waits:

```
**🩹 [The fix, in a few words, such as: Add a page where Claimwise posts dated news, such as their blog].**
[How to do it, such as: Send us the link, or reply "done" once it's in your competitor list.]
Once we have it, we search [start date] to [end date] again.
Or reply "skip" to skip this week.

*No answer: we don't search again until you reply.*
```

A reply of skip is Skip this week. A reply with a link counts as done: the run shows the changed line of the file the fix names, writes it on the operator's yes, then goes on. When the operator says done, the run reads again the file the fix changed (Step 2), then scans the same window again from Step 3, and the second search of Step 5.1 runs again on the new scan, then shows a normal sheet, a thin-week sheet or the empty-week message, as the new search finds.

### Step 10, the gate protocol

**The write plan has run, and every listed competitor has been looked at, before the sheet shows.** Run the check script in sheet mode with `--record`, the run record of this run, and `--list` with `competitor-list.md`. This second run is a backstop: Step 5.1 already checked it. A FAIL naming a competitor with no Scan line means it was not looked at: scan it now (Step 4), put what it finds through Steps 5 to 7, rebuild the sheet, then run the check again. When the same competitor is named a second time, follow the gap 3 rule of Step 5.1: copy the name as the list gives it, or write that its sources could not be read, and go on. A FAIL on the write plan means a line has not run: the run writes the missing lines first, or logs each one that cannot be written as failed with its reason. No pick list shows until the check passes. Before the empty-week message, which has no sheet, the same check runs in record mode, with `--list`. Saving is the run's own job: it never asks the operator whether to save.

Present the sheet and wait.

**The gate closes on a clear pick.** A reply that names exactly three letters from the pick list, such as "A, C, D", is the pick: the writing starts with no second confirmation and no restatement. On the first digest, while the read layer line in `configuration.md` is empty, one question follows the pick, and it is the only question before the writing: where the digest lives, worded as Choosing a read layer in `operating-rules.md` §11 words it. Its context line names the three picks in a few words each, or the [n] kept in a thin week, so the operator sees them again, and its answer also confirms the three: the writing starts on it. Its option for an operator who is not sure only shows how the places differ, then asks again: the writing starts on the place picked next. The answer is written to the read layer line of `configuration.md` once, said in plain words in the result message, and never asked again. Once the line is set, on every later digest, the clear pick alone starts the writing. On a thin-week sheet, the Short edition answer keeps the [n] items shown and starts the writing the same way. Nothing else counts as a pick.

- **Partial agreement** ("the first two are good"): still at the gate. Restate the full three with the settled two fixed and the third named as open, then ask the single question that resolves it.
- **Modification** ("swap the third for Groundline"): apply it and restate the resulting three. A plain yes to that changed restatement is the confirmation. On the first digest, the where question carries the changed three instead, and its answer confirms them. Do not return to research, and do not treat a modification as a rejection.
- **More or fewer than three letters, or letters not on the sheet**: still at the gate. Restate what the reply names and ask the single question that makes it three.
- **Details**: show the full readout (Step 9), then ask the sheet's question again. Still at the gate.
- **Silence or an unrelated reply**: still at the gate. Do not proceed.
- **Anything unclear**: still at the gate. Ask. Never read ambiguity as confirmation, and never resolve it in the direction that lets the run continue.

**A restatement is only for a partial, changed or unclear reply, and it is short**: one bold line, the three letters each with a few words naming its signal, such as "**📝 Your three: A. Example Pay launch · B. Sample Group price cut · C. Exemplo partner deal. Write the digest?**", then the line *No answer: nothing is written. The run waits for you.* Nothing else rides on it: no other question. In a thin week it names the [n] kept, such as "**📝 Your two: A. Example Pay launch · B. Sample Group price cut. Write the digest?**", or with one, "**📝 Your signal: A. Example Pay launch. Write the digest?**" When the operator keeps only some of them, the restatement names those, and the edition is titled by that count; keeping none is the empty week, and its message follows.

**Picked is written to the topic log once the pick is settled**, through the write plan, on each topic's row for this run: how many of the picked signals came from that topic.

**Ask at most one question per turn, the one that actually blocks progress.** Everything else becomes a default you have chosen, said once, in the improvements message.

**If more than one conversation holds an unconfirmed set for the same window**, do not merge them. Name both and ask which is live.

Do not write the digest. Do not draft post options. Not in any permission mode, including auto.

---

## Phase 2, write, once the gate has closed

The write run does the core job in order, with nothing in between: the digest, written as a file and drawn on the place where it lives, then the result with its link, then the short version, ready to paste. Every suggestion waits for Phase 3.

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

### Step 2, draft

**Page title:** `Competitive Intelligence Digest #[N]`, with no date: the date of writing is stored once, in the date line, and the page shows it above the title. No em dash, anywhere, including the title.
**Save under:** the Weekly digest location in the Data table, then publish to each read layer through its adapter, per §11.

**A Flash Report** follows the same steps with three differences. Its title is `Flash Report: [the question]`, named and not numbered, with no date in it. Its structure is the section order in `flash-report-template.md`, which replaces the structure below. It is saved under the Flash report location in the Data table, and its Read layer addresses rows name the flash report as their output, never the weekly digest. On a Claude Doc it gets its own index doc. On a Claude Artifact it joins the one page that holds every edition, weekly, flash and monthly, as one more view. On Notion and in a shared file it sits on the home page or in the shared folder, as every output does.

**Structure, in order:** opening subtitle, legend, Three things to remember (the confirmed set; Two things or One thing in a thin week), This week in AI, Regulation watch, Follow-up tracker, Competitor pulse, Opportunities, Next week watch list, two closing lines, date line. The text names no author anywhere, the opening line included: who ran the run is saved once, in `data-by`, and only the page footer shows it. Section by section: `digest-template-structure.md`. Every part is written in its stored form there (Stored forms): item titles with no number and no final full stop, the What's for us callout, Follow-up rows opening with Open or Closed, quiet and unconfirmed competitors as rows under Other competitors, gap lines opening with one of the five gap words, each opportunity's kind on its own line, watch list rows as a bold title then what to watch.

The opening subtitle carries the window and the blind spot, per §2.1, and the week's direction in one plain clause when there is one. Say each thing once: no section intro restates its heading, a count, a threat level or the subtitle (`digest-template-structure.md`).

**The two closing lines** are drawn from the window's sharpest signal. Nothing is asked first. When the operator gives context for them at any point, such as the office mood or a running joke, use it. How the closing lines were drawn is told in one line after the fact, in the result message (Step 5, M14), such as "*Closing lines drawn from the Example Pay price cut. Send other context to change them.*"

**On a run the operator ran anyway** (Step 5.2), one gap line sits under the opening subtitle, for every reader, naming the problem and what it may hide, such as "*Could not be read: [Company]'s sources this week, so what it did may be missing.*" One line, whatever the number of causes.

**On a run below the setup test**, one plain line sits above the opening subtitle, for every reader: "First digest: setup is still thin, so this may miss signals that matter.", naming in plain words what is thin. Never dropped, and never softened into a footnote.

**The source file is plain Markdown.** Every element is drawn as the File column of `templates/read-layer-adapters.md` draws it: italic with `*`, bold with `**`, a line break with a backslash at the end of the line, a grey line as italic, a score and its markers as plain text. Never an HTML tag such as `<i>`, `<b>`, `<br />`, `<code>` or `<span>`: a Markdown preview, such as the file view in the Claude app, shows them as text. Read layers that need HTML or Notion markup get it from their adapter, at publishing.

### Step 3, pre-flight. Against the payload.

Run the formatting pre-flight from `language-guidelines.md` Part 1 **against the final write payload**, including anything composed during the write itself. Not against an earlier draft. Not from memory. The ticked list goes to the run record's Log, not the chat.

This is where the em dash scan, the inline markers, the grey italic subtitles, the visual legends, the two-axis displays and the source honesty tags are each checked one at a time, and the check script's payload mode confirms the file has no HTML tag and that every part is in its stored form (`digest-template-structure.md`, Stored forms).

If any item is unchecked, the document is not finished.

### Step 4, write and read back

Write the digest as a new dated file in its configured location, then draw it on the place where it lives: publish it to each configured read layer, per `operating-rules.md` §11. On the first digest, that place was chosen with the pick (Phase 1, Step 10). On Notion, the first digest builds the home page and the Competitor Profiles database first, without a question (`ci-system-setup`, Phase 2 Part B, and After the pick in §11), then publishes the edition under the home page. When the data lives in the Claude project, the profiles page is still updated, rebuilt with `scripts/render-profiles.py` on the local working folder when a rebuild is due, and published like on any other run (Phase 1, Data in the Claude project). When the read layer is `none`, only here, write the file, show the edition in the conversation and publish nothing. On the first digest, this pass publishes no profile: the profiles reach the chosen place with dig deeper (Phase 3), so the result asks for one share only. When the chosen place cannot be reached, such as Notion with no connection, the edition stays in the data folder and is shown in the conversation, and the result message names what is missing in one line; the next run publishes there. **Publishing, per read layer:**
1. Draw the edition from the one source file through that read layer's adapter (`templates/read-layer-adapters.md`): formatting changes, content never does. On a Claude Artifact, check the drawn page before publishing it: `python3 scripts/check-pages.py [page file] --view [view key]` for each new or changed view (`docs/design-system.md`, R1 to R4 and R7). A view that fails is redrawn with the page kit's components, never published as it is, and never fixed by adding a style of its own.
2. Find the output's index in the Read layer addresses collection (the weekly digest's, or the flash report's for a Flash Report) and publish the edition under it, adding it to the top of the index; create the index only when the collection has none for this read layer. On a Claude Doc the index is the output's one doc: republish the edition into it, on top, and keep the earlier ones below it, per `templates/read-layer-adapters.md`. On a Claude Artifact, weekly digests, flash reports and monthly reviews share one page: when the collection has an `index` row on this read layer for any of the three, that row's page is the index, and the run appends this output's own `index` row with the same address if it has none. The page is created only when none of the three has one. Add the edition as one more view, per Adding an edition on a Claude Artifact in `operating-rules.md` §11. When the page already holds this edition, the run stops there and publishes nothing. Never create a new page for an edition: a new page is visible to its owner only, and readers would hit a sign-in wall.
3. Append one Read layer addresses row for the edition, and one for the index when it was just created or, on a Claude Artifact, just reused from another kind of edition. When this step just created the page on a Claude Doc or a Claude Artifact, the result message says how to share it once (Step 5), per Sharing a Claude page in `operating-rules.md` §11: no separate share message is sent.
4. Read the published edition back and run the check script in parity mode against the source. On a Claude Doc, check only the newest edition: the part of the doc above the first line that opens with "Earlier edition". On a Claude Artifact, check only the new edition's view: add `--view` with its view key. Then check the same view against the page rules: `python3 scripts/check-pages.py [page] --view [view key]` (`docs/design-system.md`, R1 to R4 and R7); an older edition keeps the form it was published with. Where the script cannot be run, check the view against R1 to R4 and R7 by reading it, and say so in one Log line of the run record. A FAIL is fixed on that read layer before the link is handed over: fix the page. Never edit the operator's data, the source file, to make a check pass. When the page draws the source faithfully and the check still fails, keep the data as it is, publish and hand over the link. Write the failing check line in one Log line of the run record.
5. Hand the operator the link to the edition on each read layer (Step 5). The short version's Read more line gives that same address (Step 6).

**Read every write back before calling it done**, the file and the published edition. On Notion this is mandatory: Notion markdown fails silently, so inspect any toggle, callout, table or chip in the returned markdown. After a write that coincided with a connection warning or a timeout, read back before retrying; a reconnect can land the same write twice.

**Check the write plan before the result.** Run `python3 digest_check.py record` on the run record of this run. A plan line left without a result is written now, before the result message, or logged as failed with its reason. Each line logged as failed is tried once more here; a line that then works gets a new `Result: written` line below it. Every plan line the write pass runs, such as Picked on the topic log or a rename, goes in the Log the same way, and the closing count is written again before this check. It never waits for the improvements message, and it is never a row or a question there. What still fails is told once, in one counted line at the end of the improvements message, such as *Not saved this week: 2 changes, to Example Co's and Sample Group's profiles. The next run tries again.* When there is no row, it is sent alone, in bold. The next run reads it from the Log and tries it first.

### Step 5, the result

**One message delivers the digest**, in the result block shape (M1, M16): the digest is ready, its link, and, when this run created the page, how to share it once. It asks nothing, and nothing else rides on it: no versions, no timing, no log notes, no plugin update. The short version follows in its own message (Step 6).

On a Claude Doc or a Claude Artifact, when this run created the page, worded as below. A page or doc a run creates is private at first: only the operator can open it (`docs/using-the-system.md`, How do I share my page?). So the share line opens with ⚠️ and says how to change it, per Sharing a Claude page in `operating-rules.md` §11, in one line, and the result keeps three lines after its header (M16):

```
**📰 Digest #[N] is ready.**
[Link to the edition]
⚠️ Only you can open it for now. Share it once so your team can open it: select ••• next to its name, then Share. Your editions live in this [Claude Artifact], this one and every next one; to move them, just say so. [How to share]([System repository]/blob/main/docs/using-the-system.md#how-do-i-share-my-page)
*[What the digest's last section covers, in plain words (M14), such as: Its last section covers what the Example Pay price cut means for you; to cover another signal there, name it.]*
```

**Only when the run can read that the page is already shared does the ⚠️ line go.** When the tool that created the page reports who can open it, and others can, the share line keeps only where editions live, worded as below, with no ⚠️ and no How to share link. When the run cannot read who can open the page, the ⚠️ line stays: a page just created is private until the operator shares it. The same holds for the profiles page or doc dig deeper creates (Phase 3):

```
Your editions live in this [Claude Artifact], this one and every next one; to move them, just say so.
```

The result message on a page already shared is then worded as below, a message of its own:

```
**📰 Digest #[N] is ready.**
[Link to the edition]
Your editions live in this [Claude Artifact], this one and every next one; to move them, just say so.
*[What the digest's last section covers, in plain words (M14), such as: Its last section covers what the Example Pay price cut means for you; to cover another signal there, name it.]*
```

The share line says where editions now live, in words: that is how the operator learns what was saved, and no settings line is quoted (`operating-rules.md` §6). The line on the closing lines names the signal they draw on and how to change them, with no word of the method, such as closing lines or context, and says "just say so" or "just tell us" at most once in the message. The how-to-share link is named for what it opens, How to share, never Read more. On Notion, the share line reads: Your editions live in Notion, this one and every next one; to move them, just say so. Share it once so your team can open it: open your Competitive Intelligence home page, then invite your team with Notion's Share button.

With only here, the read layer `none`, the message says the data is yours, to read and use now, and that it is worth more once others read it: the operator can share it later by saying where it should live (Changing where editions live, `operating-rules.md` §11). Worded as below:

```
**📰 Digest #[N] is ready, here in this conversation.**
[The edition, in full]

It's yours to read and use today, and it's worth more once others read it: to share it later, just say where it should live.
*[What the digest's last lines draw on, in plain words (M14).]*
```

This is the one result that shows the edition as chat text, since only here has no other place (Read layer, `operating-rules.md` §11). The edition shown in full is not held to the 80 words of a short message (M16): only the lines around it count. The line on where editions live shows only on the first digest, when the read layer line was just written. On a later digest, the page already exists and is shared, so the message is the title, the link on each read layer, and the italic line on the closing lines. With only here, it is the title and the edition, with no line on sharing. Do not auto-post.

### Step 6, the short version, ready to paste

**Right after the result, one message gives the short version, ready to paste with the link.** It is the post for the team chat, so a reader with thirty seconds gets the point of the week. Up to three blocks, three angles on the same confirmed signals: what happened, the trend, what buyers will hear. Each block ends on Read more and the edition's address on its read layer, as plain text, so the operator copies one and pastes it as it is: a pasted Markdown link would show its brackets (`slack-message-template.md`, Read more, then the address). The bullets are the confirmed signals, one each (three, or fewer in a thin week), so the operator sees the picks again.

**It pastes into any chat tool, and it asks nothing about which tool.** No question about where it goes is ever asked. A ping line already in `configuration.md` keeps working: `slack` names the drafts Slack post options, `none` leaves this step out, and any other value, or none set, drafts them for any chat tool, per the template. With only here, the read layer `none`, this step is left out too: there is no page to link yet. It comes once the operator picks a place.

**An angle shows only when it is real** (M17): the trend option when every confirmed signal shares one pattern (at least two signals, never one), so its framing line fits each bullet; the buyer option when each signal maps to a question a buyer asks. Each keeps the template's shape: the title `📰 Competitive Intelligence Digest #[N]`, the same name as the edition's page title, with no date, since the chat shows when it was posted, one numbered bullet per confirmed signal, the 💬 line, then `Read more:` and the edition's address. Bullets talk about the market and the buyers, never about us. A bullet says what an AI does, never a label such as "agentic" (`language-guidelines.md`, AI language). A signal whose event date was not confirmed never reads as this week's news: its bullet ends on "(date not confirmed)".

**The 💬 line follows the Short message intent in `configuration.md`**, the same in every option. Write it only when the intent can be carried, per the template; otherwise leave it out. While the intent reads "not yet chosen", use the template's default and leave the choice to Phase 3. Once the intent is chosen, the template's intent lines show under the options: the intent used, then each other intent's line for this edition only. A closing line is offered only when the operator asks for one or `voice.md` sets a funny register.

Worded as below, with only the real angles:

```
**📣 Your short version, ready to paste**
Three angles on the same signals, for your team chat or email. Copy one: each Read more opens digest #[N].

**What happened**
[The post, in a code block]

**The trend**
[The post, in a code block]

**What buyers will hear**
[The post, in a code block]

[The intent line, once the intent is chosen, one italic line]
```

**On a first digest, the short version asks nothing.** Each angle is a ready-to-paste block under its name, with no letter, no question and no silence line, so it never competes with the question that follows it, the 4 things to set up today, whose letters are then the only codes open (M9, M12). With two angles, the line under the title reads "Two angles", and the missing angle's block is left out, with no line saying it is missing: the two angles are shown, and nothing else. A reply asking for a change, such as "the trend, shorter", rewrites that block and shows it again.

**On a later digest**, the improvements message after it asks by row number, so the angles keep their letters, and a reply can name one to change it:

```
**📣 Your short version, ready to paste**
Three angles on the same signals, for your team chat or email. Copy one: each Read more opens digest #[N].

**A.** What happened
[The post, in a code block]

**B.** The trend
[The post, in a code block]

**C.** What buyers will hear
[The post, in a code block]

[The intent line, once the intent is chosen, one italic line]

*No answer: nothing waits on it. To change one, reply with its letter and the change.*
```

With two angles there, the missing angle's option is left out and the other letters stay. The letters only name the options: copying one needs no reply. A reply naming a style swaps the 💬 line for this post only, and changes `configuration.md` only when the operator says so; then quote the changed line.

**The What's for us line** is written only when the user has switched it on in settings. It is off by default. When it is on, it follows the shape in the Slack template, and the human confirms its action at the gate.

### Step 7, missing profiles

**Missing profiles are built by the run.** In the turn that sent the result, every competitor this edition names that has a starter profile, or none, gets its full profile: the research and Output items 1 to 4 and 6 of `competitor-profile-setup`, by its route for a competitor on the competitor list, without its gate. On a first digest this runs once the 4 things to set up today message is sent; on a later digest, once the short version is sent and before the improvements message (Phase 3). Then up to 3 more starter profiles are filled in, group 1 first, then the oldest. The data check names the starters on its `STARTER` line. Each write is a write plan line, logged in the run record like the others, and the closing `Write plan ran` count is written again once they ran. On a first digest, each profile is written as a file in the data folder only, with no page: the profiles reach the chosen place with dig deeper (Phase 3), or at the next write pass. On a later digest, each profile is written as a file, then published per Publishing profiles in `operating-rules.md` §11, as every changed profile is. It is the run's own upkeep: it never asks the operator and never waits on an answer. Dig deeper, when the operator picks it later, starts from these files.

On a first digest, no line about these profiles is sent: the 4 things to set up today message is the last one of the turn, and dig deeper's own messages, when the operator picks it, say how many profiles there are and name any that could not be filled in. On a later digest, one line tells the operator what was done: a line at the end of the improvements message, in italic, just before the line on what was not saved (Step 4) when there is one, or, when no improvements message is sent, alone, in bold, at the end of the turn:

*[n] competitor profiles started with the basics, [m] filled in: [names of those filled in].*

[n] counts the starter profiles this run's research pass wrote, for competitors added to the list since the last run (Phase 1, Step 7); [m] counts the profiles this step filled in. A part with nothing to count is left out, so a week with no starter reads *[m] competitor profiles filled in: [names].*, and one profile is written in the singular. The line is left out when no profile was started or filled in. Past five names, the rest fold into a count, per M17. A profile that could not be filled in stays a starter, and the next run tries it first.

---

## Phase 3, improve your next run. One message, after the short version.

**On the first digest, one message follows the short version: four things to set up today.** It comes right after the short version, or after the result when there is no short version, and it is the last message of that turn: on a first digest, Step 7 sends no line. It asks nothing that blocks: it is the one open question of the turn, since the short version before it asks nothing, each item is opened by its letter, one at a time, and with no answer nothing changes. The four items and their order are fixed: the schedule first, since nothing runs weekly without it, then the two ways to improve the next digest, your own data before your inputs, since what we know about you ranks every signal, then dig deeper, the longest. Scheduling stays optional. Each option is its label alone, five words or fewer, with no line under it. Four short lines under the title say what the operator needs before picking: that nothing runs weekly until it is scheduled, so the operator never leaves believing the watch already runs; then what your own data, the inputs and dig deeper hold. Picking one keeps the others open, as each message an item opens shows (below), so this message does not say it. Dig deeper's line says what the profiles give, then the operator's own time apart from the run time, so the operator can judge it worth the wait. The whole message stays within the 80 words of a short message (M16). That nothing runs weekly is said once per message: here in the body, so this silence line reads only "nothing changes"; in dig deeper's handover in its silence line only. No time is promised for the four together. Worded as below, with [n] the tasks of Strengthen your own data, [first task] the first task as its row words it, its verb ending in -ing so the line reads as a sentence, such as "naming where a competitor could cost you deals", [names] the names under To sort in `competitor-list.md` (past five, the rest fold into a count), and [t] dig deeper's run time, worked out as its start line works it out (Dig deeper on every competitor, below):

```
**🛠️ 4 things to set up today**
Nothing runs weekly until you schedule it.
Your own data: [n] tasks of 5 minutes, such as [first task].
Your inputs include sorting your other competitors: [names].
Digging deeper shows where each competitor meets you: 1 minute from you, [t] minutes of run time.

**Next**
- **A.** Schedule the weekly run
- **B.** Strengthen your own data
- **C.** Improve your inputs
- **D.** Dig deeper on every competitor

*No answer: nothing changes.*
```

Where the profiles will live is said when they are ready, not here. The 1 minute from you is the pick and the one share of the profiles page; on Notion and with only here there is nothing to share, and it reads "nothing more from you". With no names to sort, the inputs sentence reads "Improving your inputs opens [n] ways to sharpen what we know.", [n] the rows of the improvement matrix; with no row either, it reads "Your inputs need nothing now." With no task on your own data, its line reads "Your own data needs nothing now."

Every message an item opens ends the same way, like dig deeper's handover: on the items of the 4 things to set up today not yet opened in this conversation, with their letters from that message, so a code keeps one meaning (M12), and the silence line *No answer: nothing changes.* An item already opened is left out; with all of them opened, the message ends on its last line, with no Next block. A message that asks its own question shows the remaining items with their letters only once that question is answered, so one question is open at a time (M9), and the letters keep their meaning (M12). The day of the weekly run leaves them out until it is answered. A table that asks for a row number, such as the tasks on your own data or the improvement matrix opened by C, names them in one plain line under the table, with no letters, such as "Improving your inputs and digging deeper stay open: they come back after your task.", and the message after the task shows them with their letters. A reply naming one of them in words still opens it.

- **A. Schedule the weekly run.** Claude creates the scheduled task itself: the operator only picks the day and time. Picking A asks when, in one message, worded as below. The line under the question says why the day matters, with Tuesday morning named as a common choice in the text, never as a marked option (M10), and links the section that explains it. Another day is never an option: a typed reply is the answer (M10), so the line under the question says to reply with it. Neither option is a day that section warns against, Monday or Friday. The options carry no mark, and their order says nothing about which is better:

```
**▶️ When should your weekly run happen?**
Pick a day your team is less busy: Tuesday morning is a common choice. [Why the day matters]([System repository]/blob/main/docs/using-the-system.md#which-day-should-the-weekly-run-happen)
For another day, reply with it, such as "Thursday 8:00".

**Next**
- **A.** Tuesday at 7:00
- **B.** Wednesday at 7:00

*No answer: nothing is scheduled.*
```

These letters belong to this question only while it is open; once it is answered, the 4 things keep their own letters. Each option names its time in the operator's time zone, 7:00, early enough that the research is done before the working day. A reply naming a day with no time reads as 7:00 that day; a reply naming no day asks the day and time in one line. Once the day is known, Claude creates the task in this project with the Claude app's scheduled tasks tool: the prompt `run competitive digest`, the chosen day and time, weekly, and the permission mode set to auto when the tool lets it be set. It then writes the task's row under Scheduled tasks in `configuration.md`, such as `| Weekly digest | Every Tuesday, 7:00 | Created by Claude on [date] |`: the day the operator picked is the confirmation, and the done line says the change in words (`operating-rules.md` §6). One line says it is done, the time followed by "your time" since the task runs in the operator's time zone, then the items not yet opened, worded as below:

```
**▶️ Your weekly run is scheduled: every Tuesday at 7:00 your time.** To change it, open Scheduled in this project.

**Next**
- **B.** Strengthen your own data
- **C.** Improve your inputs
- **D.** Dig deeper on every competitor

*No answer: nothing changes.*
```

When the session has no scheduled tasks tool, or creating the task fails, nothing is written to `configuration.md`, and one message gives the steps to create it by hand instead, worded as below, ending on the items not yet opened:

```
**▶️ Schedule your weekly run**
1. In this project, open Scheduled, then Add.
2. Write: run competitive digest
3. Pick [Tuesday at 7:00], and set the permission mode to auto.

**Next**
- **B.** Strengthen your own data
- **C.** Improve your inputs
- **D.** Dig deeper on every competitor

*No answer: nothing changes.*
```

A task Claude creates may stop and wait for approval on a website it reads, when the permission mode could not be set to auto: the message says nothing of it, and `docs/faq.md` tells the operator how to change the mode in Scheduled.

- **B. Strengthen your own data.** Picking it shows what setup found thin or missing in what the operator told us about their own company, as tasks of about 5 minutes each, in one table: the task, its time, what it improves in the next digest, and the document to add, such as a file to drop or a line to type. Its rows come from setup's record and the run's own reading of `about-us.md`, `watch-list.md` and `voice.md`: what you are not, About Us lines left thin (what you sell and to whom, your positioning words), where a competitor could cost you deals, why each topic matters, buyers who sign and block, your brand or writing guidelines, a website named after setup, and every item skipped at setup that is about your own company. A gap about your own company shows here only, even when it is also a setup condition (`operating-rules.md` §10.1), and never as a row of the improvement matrix. Eight rows at most, sorted by how much each one changes the next digest, the rest folded into one counted line (M17). Worded as below:

```
**🛠️ [n] tasks to strengthen your own data**
Each takes about 5 minutes and sharpens how the next digest reads you. Reply with a row number to start one.

| # | Task | Time | Benefit | Document to add |
|---|---|---|---|---|
| 1 | Say what [Company] is not | 5 min | Shows which competitors are coming toward you | A line typed here, such as "not for agencies" |
| 2 | Name where a competitor could cost you deals | 5 min | Ranks each signal by the deals it could cost | Your last lost-deal notes, or a line per risk |
| 3 | Send your brand or writing guidelines | 5 min | Writes the digest in your voice | A brand book or tone guide |

Improving your inputs and digging deeper stay open: they come back after your task.

*No answer: nothing changes.*
```

The table asks for a row number, so the items of the 4 things not yet opened are named under it in one plain line, with no letters, as above: here A was opened first. They come back with their letters once the task is done. A row picked opens setup's own question for that item, worded as `ci-system-setup` Step 1.7 words it, one at a time; every write shows the changed lines and runs on the operator's yes. When there is no task, picking B says "Your own data needs nothing now." in one line.

- **C. Improve your inputs.** Picking it opens the improvement matrix below, one row per suggestion, on what the run watches and where it reads: competitors, topics and their sources, sources not read, and open decisions. Sorting the other competitors into groups is one of the inputs rows (Names to sort, below), never an item of its own, and the sentence naming them shows only when `competitor-list.md` holds names under To sort. When the matrix has no row, the title still reads 4 things to set up today, and picking C says "Nothing to fix now." in one line.
- **D. Dig deeper on every competitor.** Picking it starts dig deeper, below, in the open, in the turn of that reply.

**On a later digest, once the short version is delivered and Step 7 has filled the profiles, one message gathers every small fix for the next run**: the improvement matrix of `templates/operator-message-blocks.md` (M15). It is never a gate. Ignoring it changes nothing in the next run's digest: each item keeps its current setting, and the ones that are asked again come back next week. When there is nothing to suggest, no message is sent. `TO FIX` lines of the same kind merge into one row of the improvement matrix. That row counts them and names each file and row or item. When the list is long, it folds to one counted line, per M17. No fault is left out. The matrix keeps at most eight rows, per M15. The action is the fix. What it improves is the page that shows that file. The time is "Under 5 min", in plain text. A `TO FIX` line never stops the run.

```
**🛠️ [n] small fixes for a better digest next week**

Each digest shows what it still lacks, like a missing source. A few minutes from you makes the next digest more complete.

| Action | What it improves | Time |
|---|---|---|
| [Verb first, one line] | [What changes for the operator, naming the signal or topic it touches] | Under 5 min |

*No answer: nothing changes. Reply with a row number to start one.*
```

**Rows.** Eight at most, sorted by impact, under-five-minute rows first within the same impact. Rows of the same kind merge into one, such as "Add sources for 2 topics". Beyond eight, the rest fold into one counted line: "[n] more fixes, ask to see them". A row names what it improves in this edition's terms when it can, such as "Ranks signal B against deals you could lose". The rows come from:

- **The sufficiency check.** One row per setup condition not met (`operating-rules.md` §10.1), the empty Evidence Registry excepted on a first digest, and one per gap that weakened a signal this edition: no places where a competitor could cost you deals, a direct competitor with no confirmed website, a group 1 company with no live path after the second search (companies with the same gap share one row, names in competitor-list order, such as "Add a dated source for [name], [name]: one place each publishes with dates, such as a LinkedIn page or a newsletter your sales team receives"; it never puts the run below the setup test), a regulation scored without our coverage, no lost deals to rank against, no buyer who signs and blocks, a topic with no source or no pace. Each action starts with a verb and says the fastest way, such as "Name 3 more competitors: ask your sales lead who came up in your last five deals". Tone and product direction never show here; they stay in setup's recap. On a first digest below the setup test, the first row is "Fill the setup gaps, then scan again", which reopens setup's questions on what is missing (`ci-system-setup` Step 1.7, step 5), one at a time, skipped ones included, then runs a new scan. It replaces the rows of the setup conditions not met, and of the gaps that weakened a signal because a setup condition was not met, such as no places where a competitor could cost you deals or a direct competitor with no confirmed website: each opens inside it, never as a row of its own. It counts as one row, so [n] in the line under Improve your inputs, "[n] ways to sharpen what we know", counts it once, with every other row of the matrix. On a first digest, a gap about the operator's own company, such as no places where a competitor could cost you deals, no buyer who signs and blocks or a topic with no why, is a task of Strengthen your own data (item B above), never a row here, and Fill the setup gaps reopens only the other gaps.
- **What this run learned** (internally: configuration deltas): what did not match the setup, stores used from their usual path with no Data table row (one row, "Save where your data lives"), every registry source and topic source still unread after the second search (Step 5.1), with the reason in plain words (the site showed a browser check, refused the page, the page no longer exists, the site blocks automated reading, the page moved, the site showed only an old stored copy), and an address found for a source a topic names without one. Sources with the same reason share one row. A registry row with no address shows only when it costs a live path.
- **The decisions**: source proposals, topic flags, a quiet market, changed identities, New on your radar names, names still To sort, stories that became visible this run, and open decisions on a profile (a group, threat or baseline decision waiting for the operator, which the edition never shows: `digest-template-structure.md`, Stored forms). Each is one row; open profile decisions share one, such as "Decide 2 open decisions on your profiles", which opens each decision as its profile words it. Picking the row opens its question, worded as below, one block at a time.
- **The update line or update note** (`operating-rules.md` §12), as the first row when one is due.
- **The 💬 intent**, while it reads "not yet chosen": one row, "Choose how your team post ends", which opens the template's question. The row counts as one ask, under Asked in the run record, and a row left unpicked counts as skipped. After the question is skipped twice in a row, the run stops asking and keeps the default, per the template: it says so once, in one line at the end of this message, sent for that line alone when there is no row. The setting changes only on the operator's yes.

**Picking a row.** The operator replies with a row number, or in words. The row opens its own decision block, one at a time, so a reply always belongs to one question. A reply in words counts the same as a letter. Every write that follows shows the changed lines and runs on the operator's yes. When the answer changes a profile already published this run, such as a merge, the changed profiles are republished, per Publishing profiles in `operating-rules.md` §11.

### Dig deeper on every competitor

**Dig deeper builds every competitor's profile, starting from the profile files the run already saved.** By the first digest, each competitor on the competitor list has its profile file in the data folder, a starter or a full one (Phase 1, Step 7, and Phase 2, Step 7). Dig deeper starts from that file and adds only what is missing, through the research and Output items 1 to 4 and 6 of `competitor-profile-setup`, by its route for a competitor on the competitor list, without its gate. It never builds a profile from scratch, and never redoes one already filled in this run. It covers all competitors, direct and in every other group, in competitor-list order, group 1 first. Each write goes through the write plan and is logged in the run record. It runs in the open, in the turn where the operator picks it, and asks nothing: a Claude conversation works only inside a turn, so nothing is promised for later. One line says it started, with how long it takes, sent alone before the work, and nothing else is said until the profiles are ready, at the end of the same turn. [t] is an estimate from this run's own pace: the minutes the research pass took per competitor, times the profiles still to fill in, rounded up to the next 5 minutes:

```
**🏢 Building your [n] competitor profiles now, about [t] minutes.** They show here once the last one is done.
```

**Then dig deeper shows the profiles on the place where the digest lives**, in the digest's style, per Dig deeper draws every profile in `operating-rules.md` §11: the profiles page on a Claude Artifact, the one profiles doc on a Claude Doc, one page per competitor in the Competitor Profiles database on Notion. One message hands them over, worded as below:

```
**🏢 Your [n] competitor profiles are ready.** | **🏢 [m] of your [n] competitor profiles are ready.**
[When one could not be filled in: what failed and its fix, in one line]
[Link to the profiles page or doc]
Each shows what the competitor claims, what it does as we read it, and where it meets you.
[The share line, the one-line form of the profiles version of Share this page once, `operating-rules.md` §11]

**Next**
- **A.** Schedule the weekly run
- **B.** Strengthen your own data
- **C.** Improve your inputs

*No answer: nothing runs weekly until you schedule it.*
```

The count is honest: [n] counts every competitor on the list, and when a profile could not be filled in, the headline reads "[m] of your [n]", [m] the profiles filled in. The failure sits right under the headline, one line per reason (M3), with the fix the operator can make now, such as "Shopform could not be filled in: we have no website for it. Send its website, or say to use Example Group's, the owner you named with it." A profile that could not be filled in stays as it was. The result keeps three lines after its headline (M16), the failure lines aside (M3). It ends on the items of the 4 things to set up today not yet opened in this conversation, with their letters from that message, so a code keeps one meaning (M12), and promises nothing a schedule has not set up: no "next run" is named, and nothing says the profiles stay up to date, while no weekly run is scheduled. Its silence line says nothing runs weekly while Schedule the weekly run is still open; once it was opened, that option is left out and the silence line reads *No answer: nothing changes.* With all three opened, the message ends on the share line, with no Next block. The message is sent once dig deeper has added the last profile. The share line shows only when dig deeper created the profiles page or doc; this message carries it, so the profiles version of Share this page once (`operating-rules.md` §11, Sharing a Claude page), which owns its words, is not sent on its own. A profiles page or doc dig deeper just created is private at first, so the share line reads "⚠️ Only you can open this [page] for now. Share it once so your team can open it: select ••• next to its name, then Share.", [page] reading page on a Claude Artifact and doc on a Claude Doc; only when the run can read that it is already shared is the share line left out (Phase 2, Step 5). On Notion, the profiles sit under the home page and are shared with it, so the share line is left out. With only here, the profiles stay with the digest, nothing is published, and the headline and the link line read: **🏢 Your [n] competitor profiles are ready.** They're yours: ask for any competitor's profile and it shows here.

On a later digest, while dig deeper has not run, the improvement matrix carries one row for it, "Dig deeper on every competitor", which starts it.

### The decision rows, worded

The blocks below are worded for a weekly digest. Times follow the cadence: "next week" reads as the next run, such as "in two weeks" or "next month" (the monthly check included), and "the last two weeks" reads as the span of the last two runs.

**When a regulation topic has no source** (Step 3), the matrix carries one row for it, such as "Use the better sources found for \"[topic]\"". Topics with a proposal share one row. A topic with a source proposal this run is not also flagged for No source, and the sufficiency rows drop its Where it moves row. The quiet-market proposal skips a topic with a proposal this run or a recorded answer to one.

Picking the row opens one block per topic, in the setup message shape: the bold header, which carries the point, one line, the sources, then the next-step block. Sources show by name only; their addresses, reasons and any note on how they are read stay in the run record's Log. Each block is asked on its own, one topic at a time, so a reply always belongs to one block. A reply in words counts the same as a letter, such as "follow all", "1 and 3" or "not now". Worded as below:

```
**🔗 Better sources for [topic].**
Our usual searches miss the official updates on this topic. These places publish them first:

1. [Name]
2. [Name]
3. [Name]

- **A.** Follow all [N]
- **B.** Follow some
- **C.** Not now

To follow some, reply with their numbers, such as "1 and 3".
*No answer: nothing changes. We suggest them again next week.*
```

Every answer keeps the wide search: A and B add the sources first, before it (Named source first). A and B show the changed Where it moves line of `watch-list.md`, with each address, in the order given, and write it on the operator's yes; B asks for the numbers when they are not in the reply. C, or no answer, writes nothing to the watch list, and the topic is proposed again on the next run. Every answer, Not now included, goes in the run record under Asked.

**A topic the topic log flags** (Step 3) is one row, such as "Review 2 topics that found nothing". Picking it opens one question per topic, in `watch-list.md` order, each asked on its own, one block at a time. A flag with no answer keeps its Cause with no Operator choice on its topic log row, and the next run flags it again if the cause still holds. Worded by cause, with the topic's name as `watch-list.md` writes it and the time in the operator's cadence (weeks, or months for a monthly digest).

Nothing found (No source):

```
**🎚️ Nothing new on [topic] in the last two weeks.**
Following a site that covers it would help.

- **A.** Suggest one for me
- **B.** Keep as is

*No answer: nothing changes. We ask again if it stays empty.*
```

Everything found sits under the noise floor (Too broad):

```
**🎚️ All [N] [topic] items we found in [M] weeks were [what they were, such as general news recaps], which you asked us to skip. So you got nothing useful on [topic].**

- **A.** Refocus the [topic] search
- **B.** Keep as is

We show you the new search terms before using them.
*No answer: nothing changes. We ask again next week.*
```

Quieter than its pace:

```
**🎚️ Nothing on [topic] in [M] weeks, though it usually moves every [week | month | quarter].**
We may be searching for it the wrong way.

- **A.** Change how we search
- **B.** Stop watching [topic]
- **C.** Keep as is

We show you the new search terms before using them.
*No answer: nothing changes. We ask again next week.*
```

Never picked:

```
**🎚️ [topic] came up [N] times in your last [M] digests, and you never picked it to lead your digest. It may matter less to you now.**

- **A.** Suggest a replacement for [topic]
- **B.** Keep watching [topic]

If you pick A, [topic] stays until you approve the new topic.
*No answer: nothing changes. We ask again next week.*
```

**A flagged topic's answer is written to its topic log row** as Operator choice, through the write plan: Suggest one for me is add source, Refocus is narrow, Change how we search is refine, Stop watching is retire, Suggest a replacement is replace, and Keep as is or Keep watching is keep. For add source, the run looks for places that publish on the topic, as the source search of Step 3 does, and asks with the Better sources block; the operator may also reply with an address. For narrow and refine, the run drafts the new search terms. For replace, it drafts one new topic, and the old topic stays until the operator approves the new one. Then, for every answer but keep, show the changed lines of `watch-list.md` and write them on the operator's yes (`docs/data-contract.md`, content documents). A new source goes on the topic's Where it moves line.

**When the market has been quiet for too many digests in a row** (`operating-rules.md` §10.2, Quiet digests before a proposal in `configuration.md`), the matrix carries one row for it, such as "Your market has been quiet for 3 weeks". It never shows on a first digest. The run record's Quiet market line notes whether Fill the gate failed on market grounds when the sheet is shown, whether or not the gate closes, once per window: a rescan of the same window adds a new line, which counts instead, and keeps an answer already given in that window without asking again. It names the reason with this run's numbers, and offers one input to widen the watch, in this order: a source for the first topic in `watch-list.md` order that has none, unless a sufficiency row, a topic flag or a source proposal already names that topic; otherwise more competitors from the sales team. Picking the row opens it, worded as below:

```
**📉 Your market has been quiet for [N] weeks.**
[This run's numbers, such as: Only 2 updates were worth sharing this week, and 2 of your 3 direct competitors published nothing.] [Your topics can still bring news when competitors are quiet. | Your sales team may meet competitors you don't follow yet.]

- **A.** [Also watch official [topic] pages | I'll name more competitors]
- **B.** Send it every two weeks
- **C.** Change nothing

*No answer: nothing changes. We ask again after the next quiet week.*
```

When the digest already runs every two weeks, B reads "Send it every month". When it already runs monthly, B is left out, and C keeps its letter. A slower rhythm (B) shows the changed cadence line of `configuration.md`, writes it on the operator's yes, and reminds the operator to change the scheduled task to match. A wider watch (A) asks one line next, the names or the source, then shows the changed lines of `competitor-list.md` or `watch-list.md` and writes them on yes. Every answer is one dated Quiet market line under Your answers in `configuration.md` (keep, slower rhythm or wider watch), confirmed in one line as `docs/data-contract.md`, Run memory, sets it, and the count starts again from it. A slower rhythm or a wider watch is also written where it belongs, as above. An unanswered proposal records nothing, and the next quiet digest proposes again.

**When a story becomes visible this run** (`analysis-rules.md` §2.10), with three steps or more, the matrix carries one row, such as "Check 2 new stories on your profiles". The story already shows: this is the level You decide when ready (`language-guidelines.md` M14). Picking the row opens one block per story, worded as below:

```
**🧵 New story: [company], [story name]**

[Company] took [N] steps towards one thing since [month]:

- [date], [step in a few words] 🗣️
- [date], [step in a few words] 🗣️
- [date], [step in a few words] 🔧

It now shows on their profile, and the digest follows each new step.

**Next:**
- **A.** Keep following it
- **B.** Not a story

*No answer: it keeps showing.*
```

A, or no answer, writes nothing. B writes one dated line under Your answers in `configuration.md`, `- Not a story: [company], [story], [date]`, confirmed in one line as `docs/data-contract.md`, Run memory, sets it. The story leaves the profile at its next change, and no later run shows it or asks again.

**When a tracked company changed identity** (`analysis-rules.md` §2.2.3), the matrix carries one row, such as "Confirm 2 companies that changed: a sale and a rename". Picking it opens one question per company, in `competitor-list.md` order, by group then as listed. One with no answer is asked on the next run, and the company is still not reported as quiet. Each names the change with its date, worded as below; its source stays in the run record's Log. A change found by the look-back, dated before the window, adds "(found late)" after its date. The letters never change. No option carries a mark, even when Absorbed competitors in `configuration.md` is set (M10).

Bought:

```
**🏷️ [Company] was bought by [buyer] on [date][ (found late)].**
[It now sells under [buyer]'s name. | It still sells as its own product.]

- **A.** Follow [buyer] instead
- **B.** Follow both as one company
- **C.** Keep [company] only

*No answer: we keep following [company] and ask again next week.*
```

Renamed:

```
**🏷️ [Company] is now called [new name], since [date][ (found late)].**
[Its new website is [address].]

- **A.** Call it [new name]
- **B.** Keep the name [company]

*No answer: nothing changes. We ask again next week.*
```

Website lost:

```
**🔗 [Company]'s website now belongs to another company.**
We could not find their new one.

- **A.** I'll send it
- **B.** Stop following [company]
- **C.** Follow from news only

*No answer: we keep following [company] from news only and ask again next week.*
```

What each answer does, per `analysis-rules.md` §2.2.3, each shown as changed lines of `competitor-list.md` and the profiles and written on the operator's yes:
- **Follow [buyer] instead** merges the bought company into the buyer; **Follow both as one company** keeps both profiles, linked. When Absorbed competitors is not yet chosen, the answer is also written to Absorbed competitors in `configuration.md`, with the changed line shown.
- **Call it [new name]**: the company is renamed, with its new website when the line names one.
- **I'll send it**: one line next asks for the address, then it replaces the old one.
- **Stop following [company]**: the company leaves the list; its profile and registry rows stay as history.
- **Keep [company] only**, **Keep the name [company]** or **Follow from news only**: nothing is written to the list. A company whose website was lost is searched by its name from then on. One dated line under Your answers in `configuration.md` keeps the answer, confirmed in one line as `docs/data-contract.md`, Run memory, sets it, and the same sign is not asked again.

**Old names from before an update** are renamed at the start of the run, without asking (`operating-rules.md` §9, Old names after an update). They never get a row in the matrix and the operator never sees a message about them.

**New on your radar.** Companies the run found that are not on the competitor list (companies in your space, `analysis-rules.md` §1.1) show as one row, such as "Look at 2 companies new on your radar", only when the evidence collected ties them to the operator: a signal on a topic or on a theme watch, or the same buyer and job (§1.2). This is the radar bar in `analysis-rules.md` §1.2, lower than the 4-of-4 bar for a competitor suggestion, because the radar only asks. Picking the row shows each name with one line on what it did and why it concerns the operator, then **each radar name is asked about once per run, with the method's groups only** (`analysis-rules.md` §1.3): "Add [name] to your competitors? **A.** Direct competitors · **B.** Adjacent competitors · **C.** Partners and influencers · **D.** Emerging and niche · **E.** Alternatives buyers already use · **F.** Not sure · **G.** Not a competitor". Never "to watch", which is not a group. Each is answered by its number and letter; anything unanswered keeps the current setup. The answer is the confirmation: write it to `competitor-list.md` and show the changed lines. A group places the name in that group; an answer of direct follows the setup's competitor rules, and the website check of `ci-system-setup` Step 1.5 when the name is ambiguous. Not sure writes nothing to the list: only the operator's yes puts a company on it (`analysis-rules.md` §1.1). Not a competitor puts the name, dated, under Not competitors in `competitor-list.md`, confirmed in one line as `docs/data-contract.md`, Run memory, sets it: it is never shown on the radar again, and the operator can remove the line at any time. A not sure name stays a radar name, and can show on the radar again with its seen count.

A name already shown on the radar of a previous edition carries *(seen N times)*, from its Radar row in the Evidence Registry, read in Step 2, plus one for this run unless the row's Last checked already falls in this window, after a rescan, and shown when the row is opened. Every radar name listed in the improvements message adds one to its row, or gets a new row with Seen 1 time, dated this run, written when the message is shown, once per window. A name under Not competitors in `competitor-list.md` is never shown, nor a company named in this run's identity decisions, which already asks about it. At most three names, the ones tied to the operator most closely. A radar name is never a candidate's competitor field, never counted toward the setup test, and never put on the list without the operator's answer (§1.1).

**Names to sort.** When `competitor-list.md` holds names under To sort, the matrix carries one row, "Sort [n] companies into groups", on the first digest and once more after. Picking it opens one message under the 🗂️ header. Each name to sort gets one line with what this run found on it (a signal, a page, or nothing found; for a name with no website, a finding is marked as possibly about another company, per `analysis-rules.md` §2.2.2), plus the setup note when its To sort line carries one ("Looks close to you" or "Looks far from what you do", `ci-system-setup` Step 1.5), which replaces the questions setup no longer asks, then a pick of its group in plain words. The written options list all six: adjacent competitors, partners and influencers, emerging and niche, alternatives buyers already use, direct, not sure. The panel per name carries the first four, and direct or not sure are typed. At most four names per message. Not sure keeps a name to sort. A name placed direct gets the website check of `ci-system-setup` Step 1.5 when its name is ambiguous. One line on why: "Placing them sharpens what gets reported and when." The operator's pick is the confirmation: write the placements to `competitor-list.md` and show the changed lines. Never a gate: the digest is already done, and a skipped name stays to sort and is offered again in the next run's matrix, once.

**A regulation scored without our coverage** (`operating-rules.md` §10.3) is one row, "Tell us your coverage of [rule]", which asks: covered, partial or not. The answer is written to `about-us.md` on the operator's yes, and the next run scores with it.

---

## Analytics, once posting is automated

Engagement analytics waits until posting is automated: while the operator pastes the post by hand, the weekly run logs no reactions, replies or views, and never guesses them.

---

## Gotchas

Real failures from past runs. Each one looked reasonable at the time.

- A line that sums up a group, such as "other names covered by topic searches", scans no one. Each listed competitor gets its own Scan line, from its own sources (15 Dec 2026: 15 of 25 competitors skipped this way).
- The scan check of Step 5.1 runs before any score, not at the end. On 22 Dec 2026 one run never ran it and another ran it after the sheet was built; the `Scan check: PASS` line in the run record now shows it ran in time.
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
p.add_argument("mode", choices=["sheet", "payload", "parity", "record"])
p.add_argument("file")
p.add_argument("--topics", default="", help="topic names from the watch list, comma separated")
p.add_argument("--teams", default="", help="team names from the about-us file, comma separated")
p.add_argument("--whats-for-us", default="off", choices=["on", "off"], help="the What's for us line setting in configuration.md")
p.add_argument("--rendered", default="", help="parity mode: the edition as published on a read layer, markdown or HTML")
p.add_argument("--sections", default="", help="section headings the payload must contain, separated by |")
p.add_argument("--view", default="", help="parity mode, a page on a Claude Artifact: the view key to check, a competitor identifier or an edition's view key")
p.add_argument("--fields", default="", help="parity mode, profile on Notion: the page properties as returned, a JSON object")
p.add_argument("--scans-only", action="store_true", help="record mode, Step 5.1: check only the Scan lines, before the write plan has run")
p.add_argument("--list", default="", help="sheet and record modes: the competitor list; the check passes only once every listed competitor has its Scan line (Step 4, Step 5.1)")
p.add_argument("--record", default="", help="sheet mode: this run's run record; the sheet passes only once its write plan has run (Step 7, Step 10)")
a = p.parse_args()
t = open(a.file, encoding="utf-8-sig").read()
err = []
notes = []  # faults in the store itself, not between the store and its render: printed, never failing
def need(ok, msg):
    if not ok: err.append(msg)
for i, line in enumerate(t.splitlines(), 1):
    need(a.scans_only or chr(8212) not in line, f"em dash on line {i}")
teams = [x.strip() for x in a.teams.split(",") if x.strip()]
topics = [x.strip() for x in a.topics.split(",") if x.strip()]
def write_plan(rec):
    # The write plan runs at the end of the research pass (Step 7): every line has its result before the sheet shows.
    # A line tried again keeps its last result. The last Write plan ran line must match the results.
    rl = [l.rstrip() for l in rec.splitlines()]
    last = {}
    for l in rl:
        if re.match(r"^- Write plan line: ", l):
            key = re.sub(r"\s*Result:.*$", "", l)
            if re.search(r"Result: written\.?$", l):
                last[key] = "written"
            elif re.search(r"Result: failed, \S", l):
                last[key] = "failed"
            else:
                need(False, "write plan line without a result (written, or failed with its reason): " + l[19:80])
    done = {"written": 0, "failed": 0}
    for v in last.values():
        done[v] += 1
    ran = [m for m in (re.match(r"^- Write plan ran: (\d+) written, (\d+) failed\.?$", l) for l in rl) if m]
    need(ran, "the run record has no 'Write plan ran: [n] written, [m] failed.' line: run the write plan before the sheet")
    if ran:
        w, f = int(ran[-1].group(1)), int(ran[-1].group(2))
        need((w, f) == (done["written"], done["failed"]), f"write plan ran says {w} written, {f} failed, but the lines show {done['written']} written, {done['failed']} failed")
def clean(name):
    # A name as a reader writes it: a link as its text, no parenthetical, no bold, no final full stop.
    name = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", name)
    name = re.sub(r"\s*\([^)]*\)", "", name)
    return name.strip().strip("*").strip()
def forms(name):
    # The bullet whole, cut before a note, then cut at a comma: a name holding a comma still matches.
    c = clean(name)
    out = [c, re.split(r":| - | – ", c)[0], re.split(r":|,| - | – ", c)[0]]
    return [x.strip().rstrip(".").strip().lower() for x in out if x.strip()]
def listed(text):
    # The names under the group headings of the competitor list: 1 to 5, To sort, or an older Tier heading.
    names, under, entries = [], False, False
    def add(raw):
        f = forms(raw)
        if f and f[1] not in (n[1][1] for n in names):
            names.append((re.split(r":|,| - | – ", clean(raw))[0].strip(), f))
    for line in text.splitlines():
        h = re.match(r"^#{2,4} +(.*)$", line)
        if h:
            t = h.group(1).strip()
            under = bool(re.match(r"(?:[1-5] · |To sort\b|Tier \d\b)", t))
            # A group heading in another form would hide its names from the check: say so rather than pass.
            need(under or not re.match(r"(?:\d|Group\b|Tier\b)", t, re.I), f"the competitor list heading '{t[:40]}' is not read as a group: write it '### N · [group name]' so its competitors are checked")
            entries = False
            continue
        if not under:
            continue
        # A competitor written as a bold line of its own, with its details as bullets under it.
        b = re.match(r"^\*\*(.+?)\*\*(.*)$", line.strip())
        if b and not b.group(1).rstrip().endswith(":") and not b.group(2).startswith(":"):
            entries = True
            add(b.group(1))
            continue
        m = re.match(r"^[-*] +(.+?)\s*$", line)
        # A detail bullet ("- **Category:** ...") under a bold name is not a competitor.
        if m and not entries and not re.match(r"^\*\*[^*]+:\*\*|^\*\*[^*]+\*\*:", m.group(1)):
            add(m.group(1))
    return names
FILLER = re.compile(r"covered by|topic search|company searches|other names|as above|see above|same as|same search|included in|sweep|combined search|not scanned|not looked|skipped|not checked|topic pass|not opened", re.I)
# Found that says the company was not looked at at all.
NOT_DONE = re.compile(r"^(?:not scanned|not looked at|not checked|skipped|covered by|see above|same as above|included in)\b", re.I)
# A search engine is not a source of the company's own.
ENGINE = re.compile(r"\b(?:google|bing|duckduckgo|yahoo|search\.brave|ecosia)\.[a-z.]+", re.I)
# Looked at names a source of the company's own: an address such as name.com or name.com/news, or a search carrying it.
OWN = re.compile(r"\b[a-z0-9][a-z0-9-]*\.[a-z]{2,}\b", re.I)
EMPTY = re.compile(r"^(?:n/?a|none|tbd|todo|\?|-+|\.+|…)?$", re.I)
def own(looked, name):
    # An address other than a search engine's or, for a company with no website yet, a search for its name in quotes.
    if OWN.search(ENGINE.sub("", looked)):
        return True
    return any(name.lower() in q.lower() for q in re.findall(r'["\u201c]([^"\u201d]+)["\u201d]', looked))
def scans(rec, list_text):
    # Step 4: one Scan line per listed competitor, with what was looked at and what was found. A summary line never counts.
    have = {}
    for l in rec.splitlines():
        m = re.match(r"^- Scan: (.+?)\. Looked at: (.*?)\. Found: (.*?)\s*$", l.rstrip())
        if m:
            for f in forms(m.group(1)):
                have[f] = (m.group(2).strip(), m.group(3).strip().rstrip(".").strip())
    names = listed(list_text)
    need(names, "no listed competitor found under a group heading of the competitor list (### 1 · to ### 5 ·, ### To sort): the scan cannot be checked")
    seen = {}
    for n, f in names:
        got = next((have[x] for x in f if x in have), None)
        if got:
            seen.setdefault(got[0].lower(), []).append(n)
        if not got:
            need(False, f"no Scan line for {n}: scan it, then write '- Scan: {n}. Looked at: [its own sources or search]. Found: [what].' (Step 4)")
        elif EMPTY.match(got[0]) or EMPTY.match(got[1]):
            need(False, f"the Scan line for {n} needs what was looked at and what was found")
        elif got[1].lower().startswith("could not be read"):
            # Its sources could not be read: the line says so and the health line names it (Step 5.1, gap 3).
            # This line always passes, so a run is never left without a next move.
            pass
        elif FILLER.search(got[0]) or not own(got[0], n):
            w = FILLER.search(got[0])
            need(False, f"the Scan line for {n} names no source of its own ('{got[0][:60]}'{', because of the words ' + repr(w.group(0)) if w else ''}): look at {n} on its own, and name its website or the page opened, or with no website yet a search for \"{n}\" (Step 4)")
        elif NOT_DONE.match(got[1]):
            need(False, f"the Scan line for {n} says it was not looked at ('{got[1][:60]}'): look at {n} on its own, or write 'Found: could not be read: [the reason]' (Step 4)")
    for v, ns in seen.items():
        need(len(ns) <= 3, f"{len(ns)} Scan lines say they looked at the same thing ('{v[:60]}'): each competitor is looked at on its own sources (Step 4)")
    return len(names)
def scan_order(rec, n):
    # Step 6 scores only after the Step 5.1 scan check passed: its line comes before the write plan (Step 7).
    # A Scan check line counts when it covers today's list and comes before the last write plan: a search again
    # after a fix adds its own Scan check, then its own write plan, below the first ones.
    lines = rec.splitlines()
    ran = [k for k, l in enumerate(lines) if l.strip().startswith("- Write plan ran:")]
    start = ran[-2] + 1 if len(ran) > 1 else 0
    wp = next((k for k in range(start, len(lines)) if re.match(r"^- Write plan (?:line|ran):", lines[k].strip())), len(lines))
    done = [re.match(r"^- Scan check: PASS, (\d+) of (\d+) listed competitors\.$", l.strip()) for l in lines[:wp]]
    ok = any(m and int(m.group(1)) == n and int(m.group(2)) == n for m in done)
    need(ok, f"the run record needs '- Scan check: PASS, {n} of {n} listed competitors.' before its write plan lines: run the Step 5.1 scan check before scoring, copy its line into Progress, then rebuild from scoring (Step 6)")

if a.mode == "record":
    # Step 5.1 checks the scans before scoring, when the write plan has not run yet: --scans-only skips it.
    need(not a.scans_only or a.list, "--scans-only needs --list competitor-list.md")
    if not a.scans_only:
        write_plan(t)
    if a.list:
        n = scans(t, open(a.list, encoding="utf-8-sig").read())
        if a.scans_only:
            if not err:
                print(f"- Scan check: PASS, {n} of {n} listed competitors.")
        else:
            scan_order(t, n)
if a.mode == "sheet" and a.record:
    write_plan(open(a.record, encoding="utf-8-sig").read())
    if a.list:
        rec = open(a.record, encoding="utf-8-sig").read()
        scan_order(rec, scans(rec, open(a.list, encoding="utf-8-sig").read()))
if a.mode == "sheet":
    lines = [l for l in t.splitlines() if l.strip()]
    # Candidates are the lettered claims ("**A. claim**"); the thin-week answer options ("**A.** ...") are not.
    cands = re.split(r"^(?:\*\*)?[A-Z]\. ", t, flags=re.M)[1:]
    first = lines[0] if lines else ""
    if len(cands) >= 3:
        need(len(lines) > 1 and re.match(r"^\*\*🎯 Pick three signals to lead (digest #\d+|your first digest)\.\*\*$", first), "the sheet must open on its title: Pick three signals to lead digest #[N].")
    else:
        # A thin week (Step 9): one or two candidates are kept for a short edition, never picked as three.
        word = {1: "One signal", 2: "Two signals"}.get(len(cands), "")
        need(bool(word) and re.match(r"^\*\*🎯 " + word + r" for (digest #\d+|your first digest)\.\*\*$", first), f"a sheet with {len(cands)} candidate(s) opens on its thin-week title: {word or '[n] signals'} for digest #[N].")
        keep = re.search(r"(?m)^\*\*🎯 Keep (these (\d+)|this one) for (digest #\d+|your first digest)\?\*\*$", t)
        need(keep, "a thin-week sheet asks: Keep these [n] for digest #[N]? (Keep this one, with one candidate)")
        kept = (int(keep.group(2)) if keep.group(2) else 1) if keep else None
        need(not keep or kept == len(cands), f"the thin-week question keeps {kept} but the sheet shows {len(cands)} candidate(s)")
        need(not keep or (keep.group(2) is None) == (len(cands) == 1), "one candidate is asked as: Keep this one for digest #[N]?")
        # The keep options continue the letters after the candidates (M12): C and D with two, B and C with one.
        opts = re.findall(r"(?m)^- \*\*([A-Z])\.\*\* ", t)
        want = [chr(ord("A") + len(cands)), chr(ord("A") + len(cands) + 1)]
        need(opts == want, f"the thin-week options are lettered {' and '.join(want)}, after the candidates, not {' and '.join(opts) or 'none'}")
        need(not re.search(r"Which three|three letters|Pick three", t), "a thin-week sheet never asks for three")
    # No option carries a mark (M10), on a thin-week or a normal sheet: only option lines ("- **A.** ...") are read.
    # The mark is read as the message check reads it (scripts/check-messages.py, MARK and LOOSE_MARK): bracketed,
    # round or square, after an arrow, or after a comma, colon, dash, em dash or middle dot at the end; a star too.
    opt_lines = re.findall(r"(?m)^- \*\*[A-Z]\.\*\*.*$", t)
    mark_words = r"(?:suggested|recommended|suggest|recommend|default|best|preferred|your setting|our pick)"  # words an option never carries
    marked = re.compile(r"[(\[]\s*(?:suggested|recommended|your setting|default|best|preferred|our pick|my pick|top pick)\s*[)\]]"  # never on an option
                        r"|(?:\u2190|<-)\s*[*_]*\s*" + mark_words + r"\b"
                        r"|(?:[,;:]|\s[-\u2013]\s|\s*[\u2014\u00b7]\s*)\s*[*_]*\s*" + mark_words + r"\b(?=[\s*_.!)]*(?:$|\u00b7))"
                        r"|\u2b50", re.I)
    need(not any(marked.search(l) for l in opt_lines), "no option on a pick sheet carries a mark: options are never marked, silence says what happens")
    # One sentence (Step 9): the dates alone, or the dates then what the run lacks. The older two-sentence form,
    # "[dates]. Good run." or "Thin run: ...", is still read, for sheets written before.
    need(len(lines) > 1 and (re.match(r"^\d+ signals? found, [^.]+ to [^.]+\.$", lines[1].rstrip())
                             or re.match(r"^\d+ signals? found, [^.]+ to [^.,]+, (with gaps|fewer than usual): .+\.$", lines[1].rstrip())
                             or re.match(r"^\d+ signals? found, .+ to .+?\. (Good run\.|(Thin|Weak) run: [^.]+(\.[^.]+)*\.)$", lines[1].rstrip())),
         "the title needs one health line, one sentence: [n] signals found, [dates]. | [n] signals found, [dates], with gaps: ... | [n] signals found, [dates], fewer than usual: ...")
    # The sheet does one job, the pick: improvement blocks wait for the message after the result.
    for banned in ["How you can improve quality today", "What this run learned", "New on your radar", "We're building your memory", "Writing layer read", "Low quality run", "What do you want to do next"]:
        need(banned not in t, f"sheet carries '{banned}', which belongs after the result")
    # A search that stopped is resumed before any sheet is shown (Step 5.1): it is never a Thin reason.
    need(not (len(lines) > 1 and re.search(r"\bstop(ped|s)?\b", lines[1], re.I) and re.search(r"\b(search|pass|research)\b", lines[1], re.I)), "a stopped search is never named on the health line: it is resumed before the sheet (Step 5.1)")
    need(not (len(lines) > 1 and re.search(r"look[\s\u2010\u2011-]?backs?", re.sub(r"identity look[\s\u2010\u2011-]?back could not read", "", lines[1], flags=re.I), re.I)), "the health line names the identity look-back only as \"the identity look-back could not read [company]\": a due look-back runs before the pick (Step 5.1)")
    need(not re.search(r"^(Window|Read|Not read|Quality)[:,]", t, re.M), "the full readout waits for a request: the sheet shows the health line only")
    need(not re.search(r"Search incomplete", t), "an incomplete search shows no pick list")
    need(len(lines) > 1 and lines[-1].startswith("Details: "), "the sheet ends on a Details line")
    for n, c in enumerate(cands, 1):
        # A weaker candidate folds to one line only from the fourth on, on a sheet of three or more (Step 9):
        # the first three, and every candidate of a thin week, show in full.
        if n >= 4 and len(cands) >= 3 and re.search(r"\b(Weaker|Folded):", c.split("\n", 1)[0]):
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
    # Stored forms (digest-template-structure.md, Stored forms): each part in one form, so a page shows it as it is.
    lines = [l.rstrip() for l in body.splitlines()]
    EMOJI = re.compile("[\\u2600-\\u27bf\\U0001f000-\\U0001faff\\u2b00-\\u2bff]")
    GAPS = ["Not scanned", "Stopped early", "Could not be read", "Not confirmed", "Missing"]
    ROW = re.compile(r"^\*[^*·]+ · (Quiet|Unconfirmed) · [^*]{3,}\*\\?$")
    KIND = re.compile(r"^\*(Sales point|Content angle|Product signal)\*\\$")
    def section(name):
        out, on = [], False
        for l in lines:
            if re.match(r"^#{1,2} ", l):
                on = name.lower() in l.lower()
                continue
            if on:
                out.append(l)
        return out
    def grey(l):
        return re.fullmatch(r"\*[^*].*[^*]\*\\?|\*[^*]\*\\?", l.strip()) is not None
    # The page title: the digest's number or the flash report's question, never a date.
    h1 = next((l.strip() for l in lines if l.startswith("# ") and re.search(r"Digest\b|Flash Report", l)), "")
    if h1:
        DATE = r"(\d{1,2} \w+ \d{4}|\w+ \d{1,2}, \d{4}|\d{4}-\d{2}-\d{2})"
        need(re.fullmatch(r"# Competitive Intelligence Digest #\d+", h1) or (h1.startswith("# Flash Report: ") and not re.search(r",?\s*" + DATE + r"\s*$", h1)), f"the page title is 'Competitive Intelligence Digest #[N]' or 'Flash Report: [the question]', with no date: {h1}")
        sub = next((l for l in lines[lines.index(h1) + 1:] if l.strip() and l.strip() != "---"), "")
        need(not EMOJI.search(sub), "the opening subtitle carries an emoji")
    need(not re.search(r"So what for us", body), "the callout is named What's for us, never So what for us")
    # Item titles: bold, alone on their line, ending in a hard line break; no number, no final full stop.
    for name in ["things to remember", "This week in AI", "Regulation watch", "Opportunities", "ways to play"]:
        for l in section(name):
            s0 = l.strip()
            need(not re.match(r"^\d+[.)]\s+\*\*[^*]+\*\*\\?$", s0), f"{name}: an item title carries a number: {s0[:50]}")
            m = re.match(r"^\*\*(.+?)\*\*", s0)
            if m:
                tt = EMOJI.sub("", m.group(1)).strip()
                need(not re.match(r"^\d+[.)]\s", tt), f"{name}: an item title carries a number: {tt[:50]}")
                need(not tt.endswith("."), f"{name}: an item title ends with a full stop: {tt[:50]}")
                need(re.fullmatch(r"\*\*(?:[^*]|\*[^*]+\*)+\*\*\\", s0) or re.match(r"^\d+[.)]\s", s0), f"{name}: an item title stands alone on its line and ends with a backslash: {s0[:50]}")
    # The lead section is titled by its count (Step 9, a thin week): One thing, Two things or Three things to remember.
    other = next((l for l in lines if re.match(r"^#{1,2} .*\bto remember\b", l) and not re.search(r"\b(One thing|Two things|Three things) to remember", l)), "")
    need(not other, f"the lead section is titled One thing, Two things or Three things to remember, not: {other.lstrip('# ').strip()}")
    lead = next((l for l in lines if re.match(r"^#{1,2} .*\b(One thing|Two things|Three things) to remember", l)), "")
    if lead:
        count = {"one thing": 1, "two things": 2, "three things": 3}[re.search(r"(One thing|Two things|Three things)", lead).group(1).lower()]
        got = sum(1 for l in section("to remember") if re.match(r"^\*\*", l.strip()))
        need(got == count, f"'{lead.lstrip('# ').strip()}' holds {got} item(s): the title's count and the items must match")
    # What's for us callout, under the lead items: always under a High 4 or 5 lead (analysis-rules.md §3), one OKR line at most.
    items, cur = [], None
    for l in section("to remember"):
        if re.match(r"^\*\*", l.strip()):
            cur = [l]
            items.append(cur)
        elif cur is not None:
            cur.append(l)
    for it in items:
        txt = "\n".join(it)
        if re.search(r"🔴 High [45]/5", txt):
            need(re.search(r"(?m)^> \*\*What's for us\.\*\* ", txt), f"a High 4 or 5 lead carries a What's for us callout: {it[0].strip()[:50]}")
    block = []
    for l in section("to remember") + [""]:
        if l.startswith(">"):
            block.append(l)
            continue
        if block:
            need(block[0].startswith("> **What's for us.** "), f"a callout opens with > **What's for us.** : {block[0][:50]}")
            for q in block[1:]:
                need(q.startswith("> OKR: "), f"a callout's second line is > OKR: [the OKR]: {q[:50]}")
            need(len(block) <= 2, "a callout holds its text and one OKR line at most")
            need(all(q.endswith("\\") for q in block[:-1]), "every callout line but the last ends with a backslash")
        block = []
    # Follow-up tracker: one line per row, Open or Closed first, Open rows first.
    seen_closed = False
    for l in section("Follow-up tracker"):
        s0 = l.strip()
        if s0 and s0 != "---" and not grey(s0):
            m = re.match(r"^\*\*(Open|Closed)\*\* · ", s0)
            need(m, f"Follow-up tracker: a row opens with Open or Closed: {s0[:50]}")
            if m:
                need(not re.match(r"^\*\*(Open|Closed)\*\* · [^.]*?\b(Still open|Escalating|Resolved)\b", s0), f"Follow-up tracker: readers see only Open or Closed: {s0[:50]}")
                need(not (m.group(1) == "Open" and seen_closed), "Follow-up tracker: Open rows come before Closed rows")
                seen_closed = seen_closed or m.group(1) == "Closed"
        need(not re.match(r"^\W*(Still open|Escalating|Resolved)\b", s0.lstrip("*|> ")), f"Follow-up tracker: readers see only Open or Closed: {s0[:50]}")
    # Competitor pulse: quiet and unconfirmed competitors are rows under Other competitors, never entries.
    pulse = section("Competitor pulse")
    lab = [i for i, l in enumerate(pulse) if re.fullmatch(r"\*\*Other competitors\*\*", l.strip())]
    for i, l in enumerate(pulse):
        s0 = l.strip()
        if re.search(r"· (Quiet|Unconfirmed) ·", s0) or re.search(r"No significant update", s0):
            need(lab and i > lab[0], f"Competitor pulse: a quiet or unconfirmed competitor is a row under Other competitors: {s0[:50]}")
    entries = re.split(r"(?m)^### ", "\n".join(pulse[:lab[0]] if lab else pulse))[1:]
    for e in entries:
        content = [x.strip() for x in e.split("\n")[1:] if x.strip() and x.strip() != "---"]
        if content and all(grey(x) for x in content):
            need(content == ["*Nothing else this week.*"], f"Competitor pulse: an entry with no news is a row under Other competitors: {e.split(chr(10))[0][:40]}")
    if lab:
        after = [l.strip() for l in pulse[lab[0] + 1:] if l.strip() and l.strip() != "---"]
        need(after, "Competitor pulse: Other competitors has no row")
        for s0 in after:
            need(ROW.match(s0), f"Competitor pulse: an Other competitors row reads *[Name] · Quiet or Unconfirmed · [note]*: {s0[:50]}")
        need(all(x.endswith("\\") for x in after[:-1]), "Competitor pulse: every Other competitors row but the last ends with a backslash")
        st = [m.group(1) for m in (ROW.match(x) for x in after) if m]
        need(st == sorted(st, key=lambda w: w != "Quiet"), "Competitor pulse: Quiet rows come before Unconfirmed rows")
        # Unconfirmed competitors that share a reason are one row naming them; a Quiet row names one competitor.
        nts = {}
        for s0 in after:
            m = re.match(r"^\*([^*·]+) · (Quiet|Unconfirmed) · ([^*]+)\*\\?$", s0)
            if not m:
                continue
            need(m.group(2) == "Unconfirmed" or ", " not in m.group(1), f"Competitor pulse: a Quiet row names one competitor, with its own last signal: {s0[:50]}")
            if m.group(2) == "Unconfirmed":
                k = " ".join(re.sub(r"[^\w\s]", " ", m.group(3).lower()).split())
                need(k not in nts, f"Competitor pulse: Unconfirmed competitors that share a reason are one row naming them all, '*{nts.get(k, '?')}, {m.group(1).strip()} · Unconfirmed · <note>*': {s0[:50]}")
                nts[k] = m.group(1).strip()
    # Gap lines open with one of five words. Closing lines and open questions are findings, not gaps.
    last_h2 = max([i for i, l in enumerate(lines) if l.startswith("## ")] or [0])
    closing = next((i for i in range(last_h2, len(lines)) if lines[i].strip() == "---"), len(lines))
    skip = set(range(closing, len(lines)))
    # The closing lines are the last grey lines of the page, before the date line, divider or not.
    tail = [i for i, l in enumerate(lines) if l.strip()]
    k = len(tail) - 2
    while k >= 0 and grey(lines[tail[k]].strip()) and not lines[tail[k]].lstrip().startswith("🌟"):
        skip.add(tail[k])
        k -= 1
    on = False
    for i, l in enumerate(lines):
        if l.startswith("## "):
            on = "open questions" in l.lower()
        if on:
            skip.add(i)
    for i, l in enumerate(lines):
        s0 = l.strip()
        if grey(s0) and not ROW.match(s0):
            inner = s0.rstrip("\\").strip("*").strip()
            opens = [g for g in GAPS if inner.startswith(g + ":") or re.match(re.escape(g) + r", [^:]+: \S", inner)]
            starts = [g for g in GAPS if re.match(re.escape(g) + r"\b", inner)]
            need(i in skip or not starts or opens, f"a gap line opens with one of {', '.join(GAPS)} and a colon: {inner[:60]}")
            # "Missing" alone is an ordinary word mid-sentence; the other four name a gap wherever they sit.
            mid = [g for g in GAPS[:4] if g.lower() in inner.lower()]
            need(i in skip or not mid or opens, f"a gap line opens with one of {', '.join(GAPS)} and a colon: {inner[:60]}")
    # Gaps that share their opening word and reason inside one block (up to the next heading or bold label) are one
    # line (digest-template-structure.md, Gap line).
    seen, norm = {}, lambda x: " ".join(re.sub(r"[^\w\s]", " ", x.lower()).split())
    for i, l in enumerate(lines):
        s0 = l.strip()
        if s0.startswith("#") or re.fullmatch(r"\*\*[^*]+\*\*\\?", s0):
            seen = {}
            continue
        if not grey(s0) or ROW.match(s0):
            continue
        inner = s0.rstrip("\\").strip("*").strip()
        g = next((g for g in GAPS if inner.startswith(g + ":") or inner.startswith(g + ", ")), None)
        if not g:
            continue
        rest = inner[len(g):]
        m = re.match(r", ([^:]+): ", rest)
        why = m.group(1) if m else (rest[1:].split(", ", 1)[1] if ", " in rest[1:] else "")
        if why:
            key = (g, norm(why))
            need(key not in seen, f"two gap lines in one block share their opening word and reason; write them once, '{g}, {why.rstrip('.')}: <A>, <B>.': {inner[:60]}")
            seen[key] = i
    # Theme Watch: a theme the run could not read is a gap line under the table, never a row.
    for m in re.finditer(r"(?m)^\|\s*\**Theme[^\n]*\n\|[\s|:-]+\n((?:\|[^\n]*\n?)*)", t):
        for r_ in m.group(1).splitlines():
            c = [x.strip() for x in r_.strip().strip("|").split("|")]
            need(not any(re.match(r"\W*(?:" + "|".join(GAPS) + r")\b", re.sub(r"[*_`]", "", x)) for x in c[1:]), f"Theme Watch: an unread theme is a gap line under the table, not a row: {c[0][:40]}")
    # Opportunities: the kind on its own line, then the title.
    opp = section("Opportunities")
    titles = 0
    for i, l in enumerate(opp):
        s0 = l.strip()
        if s0.startswith("**"):
            titles += 1
            above = next((x.strip() for x in reversed(opp[:i]) if x.strip()), "")
            need(KIND.match(above), f"Opportunities: the kind (Sales point, Content angle or Product signal) sits on its own line before the title, ending with a backslash: {s0[:50]}")
    need(titles == sum(1 for l in opp if KIND.match(l.strip())), "Opportunities: one kind line per opportunity")
    # Next week watch list: a bold title on its own line, then what to watch under it.
    wl, after_title = [], False
    for l in section("Next week watch list"):
        s0 = l.strip()
        if grey(s0) or s0.startswith("🌟"):
            break
        wl.append(s0)
    for s0 in wl:
        if not s0 or s0 == "---":
            continue
        if re.fullmatch(r"\*\*[^*]+[^*:]\*\*\\", s0):
            need(not after_title, "Next week watch list: what to watch is missing under a title")
            after_title = True
        else:
            need(after_title and not s0.startswith("**"), f"Next week watch list: a row is a bold title alone on its line ending with a backslash, then what to watch: {s0[:50]}")
            after_title = False
    need(not after_title, "Next week watch list: what to watch is missing under the last title")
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
    view_page = raw
    if a.view:
        # A Claude page holds every edition, or every profile, as a view: keep only this one.
        # The view is the element carrying data-view="KEY" (an older page: <section id="v-KEY">), read to its own closing tag.
        body = None
        mv = re.search(r'(?is)<(div|section)\b[^>]*\bdata-view="' + re.escape(a.view) + r'"[^>]*>', raw) or re.search(r'(?is)<(section)\b[^>]*\bid="v-' + re.escape(a.view) + r'"[^>]*>', raw)
        if mv:
            depth, tag = 1, mv.group(1).lower()
            for m in re.finditer(r"(?i)<(/?)" + tag + r"\b[^>]*>", raw[mv.end():]):
                depth += -1 if m.group(1) else 1
                if not depth:
                    body = raw[mv.end():mv.end() + m.start()]
                    break
        need(body is not None, f"no view for {a.view} on the rendered page")
        raw = "<html><body>" + (body or "") + "</body></html>"
    view_page = raw
    # A Claude page drawn by the page kit (docs/design-system.md) shows the stored content in its components:
    # a section title is an eyebrow, a competitor heading is a linked item title, Talk or Implement and the threat
    # are a meta line ("High threat 4"), a Follow-up row is a status word, an Other competitors row is a table row.
    # Each is read back into the stored form before comparing, so a dropped or changed part still fails.
    kit = bool(re.search(r'<section\b[^>]*class="sec"', raw)) and ('class="eyebrow"' in raw or 'class="t52"' in raw)
    if kit and a.view and mv:
        # Every word a reader can see on the view is read (docs/design-system.md, section 3, R6): the parts the
        # comparison below does not read as stored text are checked here against the stored edition, the run's date
        # or the kit's one wording. Hidden or commented text, words in a tooltip, the title, date line and covers
        # line, the key, the side rail and every Read date.
        import datetime
        from html.parser import HTMLParser
        MON = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
        DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        # The kit's one wording for each word a tooltip explains, and for the key (docs/design-system.md, section 3, R6).
        DEFS = {"Confirmed": "Confirmed: we are confident this is accurate, whoever said it.",
                "Reported": "Reported: credible, but not fully verified yet.",
                "Inferred": "Inferred: our own reading, not stated by a source.",
                "Our reading": "What we conclude from the evidence, not what they say."}
        KEY = ["Implement: they shipped it", "Talk: they said it"]
        CHROME = {"Download PDF", "Copy link", "Send by email", "Post to Slack", "Copy the page text"}
        DM = r"\d{1,2}(?: and \d{1,2})? (?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*(?: \d{4})?"
        # A source's own date, as its tooltip shows it: one note on when the source is dated, nothing else.
        SNOTE = re.compile(r"(?:(?:Dated|Seen|Checked|Edited|Modified|Published|Updated|Newest item) " + DM + r"(?:, year not shown)?|Undated(?:, read " + DM + r")?)\.?")

        class N:
            def __init__(s, tag, at, up):
                s.tag, s.at, s.up, s.kids = tag, at, up, []
            def cls(s):
                return (s.at.get("class") or "").split()
            def has(s, c):
                return c in s.cls()
            def iter(s):
                yield s
                for k in s.kids:
                    if isinstance(k, N):
                        yield from k.iter()
            def text(s):
                return " ".join("".join(k if isinstance(k, str) else " " + k.text() + " " for k in s.kids).split())
            def ups(s):
                x = s.up
                while x is not None:
                    yield x
                    x = x.up
            def first(s, f):
                return next((x for x in s.iter() if x is not s and f(x)), None)

        class B(HTMLParser):
            VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr", "use"}
            def __init__(s):
                super().__init__(convert_charrefs=True)
                s.root = s.cur = N("#root", {}, None)
                s.notes = []
            def handle_starttag(s, tag, at):
                n = N(tag, {k: (v if v is not None else "") for k, v in reversed(at)}, s.cur)
                n.dup = len({k for k, v in at}) < len(at)
                s.cur.kids.append(n)
                if tag not in s.VOID:
                    s.cur = n
            def handle_startendtag(s, tag, at):
                s.cur.kids.append(N(tag, {k: (v if v is not None else "") for k, v in at}, s.cur))
            def handle_endtag(s, tag):
                x = s.cur
                while x is not None and x.tag != tag:
                    x = x.up
                if x is not None and x.up is not None:
                    s.cur = x.up
            def handle_data(s, d):
                if s.cur.tag not in ("script", "style"):
                    s.cur.kids.append(d)
            def handle_comment(s, d):
                s.notes.append(d)

        vb = B()
        vb.feed(raw)
        vb.close()
        V = vb.root
        vat = dict(re.findall(r'([\w-]+)="([^"]*)"', mv.group(0)))
        isp = t.startswith("---\n")
        wtoks = lambda x: re.findall(r"[a-z0-9]+", html.unescape(x).lower().replace("’", "'"))
        def dmy(x):
            # Day and month of each date written "24 Nov", "24 November 2026", "2026-11-24"; the year when given.
            out = []
            for m in re.finditer(r"\b(\d{4})-(\d{2})-(\d{2})\b|\b(\d{1,2})(?: and (\d{1,2}))? (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*(?: (\d{4}))?\b|\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* (\d{1,2}),? (\d{4})\b", x):
                if m.group(1):
                    got = [(int(m.group(3)), int(m.group(2)), int(m.group(1)))]
                elif m.group(6):
                    mo = MON.index(m.group(6).lower()) + 1
                    yr = int(m.group(7)) if m.group(7) else None
                    got = [(int(m.group(4)), mo, yr)] + ([(int(m.group(5)), mo, yr)] if m.group(5) else [])
                else:
                    got = [(int(m.group(9)), MON.index(m.group(8).lower()) + 1, int(m.group(10)))]
                for d in got:
                    # A day that no month holds (31 Nov, 2026-13-01) is not a date: it is left for the words check.
                    if real(d):
                        out.append(d)
            return out
        def real(d, yr=2000):
            try:
                datetime.date(d[2] or yr, d[1], d[0])
                return True
            except ValueError:
                return d[:2] == (29, 2) and d[2] is None
        def before(d):
            # The day before d, with no year when d has none.
            try:
                b_ = datetime.date(d[2] or 2001, d[1], d[0]) - datetime.timedelta(days=1)
            except ValueError:
                return d
            return (b_.day, b_.month, b_.year if d[2] else None)
        same = lambda d, e: d[:2] == e[:2] and (d[2] is None or e[2] is None or d[2] == e[2])
        pub = None
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", vat.get("data-published", "")):
            y_, m_, d_ = map(int, vat["data-published"].split("-"))
            try:
                pub = datetime.date(y_, m_, d_)
            except ValueError:
                pub = None
        need(isp or pub is not None, "the view carries no data-published date (or not a real day), so its date line and Read dates cannot be checked")
        pubd = (pub.day, pub.month, pub.year) if pub else None
        body_src = re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S)
        sec_of = lambda n: next((x for x in n.ups() if x.tag == "section"), None)
        stories = lambda n: any(x.tag == "section" and x.at.get("id", "").endswith("--stories") for x in n.ups())

        # Hidden or commented: a reader never sees it, so it must not hold words (C3). The view's own hidden is
        # the page script's, opened when the view is shown.
        for c in vb.notes:
            need(not re.search(r"\w", c), "text in an HTML comment, which a reader never sees: " + " ".join(re.sub(r"<[^>]+>", " ", c).split())[:60])
        for n in V.iter():
            if n is V:
                continue
            gone = "hidden" in n.at or n.tag in ("template", "noscript") or re.search(r"display\s*:\s*none|visibility\s*:\s*hidden", n.at.get("style", ""), re.I)
            if gone and n.text():
                need(False, "text a reader never sees (hidden or display:none): " + n.text()[:60])
            elif n.text():
                # The kit styles a page from its own classes: an inline style may only set spacing or the link line,
                # since any other (opacity, size, colour, position, clipping) can hide words from a reader.
                odd = [d_.split(":")[0].strip().lower() for d_ in n.at.get("style", "").split(";") if d_.strip()]
                odd = [d_ for d_ in odd if not re.fullmatch(r"text-decoration|margin(?:-\w+)?|padding(?:-\w+)?", d_)]
                # A negative margin can push words off the page.
                odd += ["a negative %s" % d_.split(":")[0].strip() for d_ in n.at.get("style", "").split(";") if re.match(r"\s*margin", d_, re.I) and "-" in d_.split(":", 1)[-1]]
                need(not odd, "a style the page kit does not give (%s), which can hide words from a reader: %s" % (", ".join(odd), n.text()[:60]))
            if n.at.get("title", "").strip():
                need(False, "a browser tooltip (title) the page check cannot compare: " + n.at["title"][:60])
            if n.has("vr") and n.text():
                need(False, "words inside a divider, which the page kit hides: " + n.text()[:60])
            if n.tag == "span" and n.text() and any(x.has("when") for x in n.ups()) and any(x.has("er") for x in n.ups()):
                need(False, "words in a part the page kit hides (.er .when span): " + n.text()[:60])
            if n.tag in ("style", "script", "link", "iframe", "object", "embed"):
                need(False, "a <%s> inside the view, which can change or hide what a reader sees; the page kit keeps them outside every view" % n.tag)
            if n.at.get("alt", "").strip():
                need(False, "words in an image's alt text, which the page check cannot compare: " + n.at["alt"][:60])
            if n.tag == "svg" and n.text():
                need(False, "words inside a drawing (svg), which the page check cannot compare: " + n.text()[:60])
            if n.tag in ("aside", "footer") and sec_of(n) is not None and n.text():
                need(False, "an %s inside a section holds words the page check cannot compare: %s" % (n.tag, n.text()[:60]))

        # The words of the stored source lines (an edition's [Origin] lines, a profile point's Sources and Dated).
        NOTEW = {"dated", "undated", "read", "year", "not", "shown", "and", "to"}
        slines = [l for l in t.splitlines() if re.search(r"\[(?:Self-declared|Independent)|^- (?:Sources|Dated):|✅|🟠|◽", l.strip())]
        def seg(name):
            # The stored words that go with one source: on an edition, its line from its name to the next origin;
            # on a profile, the Sources and Dated lines of the point that names it.
            nt, out, dts = wtoks(name), set(), []
            if not nt:
                return out, dts
            if isp:
                for blk in re.split(r"(?m)^(?=#{3,4} )", body_src):
                    sl_ = re.search(r"(?m)^- Sources: (.*)$", blk)
                    if sl_ and " ".join(nt) in " ".join(wtoks(re.sub(r"\]\([^)]*\)", "]", sl_.group(1)))):
                        both = " ".join(re.findall(r"(?m)^- (?:Sources|Dated): (.*)$", blk))
                        out |= set(wtoks(both))
                        dts += dmy(re.sub(r"\]\([^)]*\)", "]", both))
                return out, dts
            for l in slines:
                lt_ = wtoks(re.sub(r"\]\([^)]*\)", "]", l))
                for i in range(len(lt_) - len(nt) + 1):
                    if lt_[i:i + len(nt)] == nt:
                        j = i + len(nt)
                        while j < len(lt_) and lt_[j] not in ("self", "independent"):
                            j += 1
                        out |= set(lt_[i:j])
                        dts += dmy(" ".join(lt_[i:j]).title().replace(" And ", " and "))
            return out, dts
        # Tooltips (C1): a word tooltip holds the kit's one definition of its word; a source tooltip holds only the
        # source's own date note (its date is compared with the stored source line below); a story tooltip's names
        # are compared with the stored line (Stories that built). Any other tooltip fails: the check cannot read it.
        for n in V.iter():
            if not n.has("pop") or stories(n):
                continue
            tip = next((x for x in n.ups() if x.has("tip")), None)
            word = ""
            if tip is not None:
                u = next((k for k in tip.kids if isinstance(k, N) and k.tag in ("u", "a")), None)
                word = u.text() if u is not None else ""
            tx = n.text()
            if word in DEFS:
                need(tx == DEFS[word], "the %s tooltip says '%s', not the page kit's words: %s" % (word, tx[:60], DEFS[word]))
            elif any(x.tag == "table" and x.has("sty") for x in n.ups()):
                okl = all(k.has("li2") and k.text() == " ".join(b_.text() for b_ in k.iter() if b_.tag == "b") for k in n.kids if isinstance(k, N))
                need(okl and not "".join(k for k in n.kids if isinstance(k, str)).strip(), "a story tooltip holds more than the competitors' names: " + tx[:60])
            elif any(x.has("src") for x in n.ups()):
                # A dating note the run stored with the source ("about 8 October 2026", "from its upload path") may
                # stand after the note's first word: every other word must be in the stored source lines.
                lead = re.match(r"(?:Dated|Seen|Checked|Edited|Modified|Published|Updated|Newest item|Undated)\b", tx)
                own, odts = seg(word)
                # One note, and every date in it is a date its own stored source line gives.
                need(not re.search(r"[.!?]\s+\S", tx), "a source tooltip holds more than one note: " + tx[:60])
                need(all(any(same(d, e) for e in odts) for d in dmy(tx)), "a source tooltip names a date its stored source line does not: " + tx[:60])
                more = [w for w in wtoks(re.sub(DM, " ", tx)) if w not in own and w not in NOTEW]
                lw = lead.group(0).lower().split()[0] if lead else ""
                # The note's first word follows the stored line: Seen, Checked, Edited... only when the stored source says so.
                need(bool(lead) and not more and (lw in ("dated", "undated") or lw in own),
                     "a source tooltip says '%s', but its stored source line does not: %s" % (tx[:60], " ".join(more) or lw))
            elif tx in CHROME or all(p_ in CHROME for p_ in re.split(r"\s{2,}|(?<=[a-z])\s(?=(?:Send|Post|Copy) )", tx)):
                pass
            else:
                need(False, "a tooltip the page check cannot compare with the stored edition: " + tx[:60])

        # The stored opening: the title, then everything up to the first section.
        h1s = list(re.finditer(r"(?m)^# (.+)$", body_src))
        h1k = [m for m in h1s if re.search(r"Digest|Flash Report|Monthly|Reality check", m.group(1))] or h1s
        sh1 = h1k[-1] if h1k else None
        opening = body_src[sh1.end():].split("\n## ", 1)[0] if sh1 else ""
        main_ = V.first(lambda x: x.has("main")) or V
        ti = main_.first(lambda x: x.has("t52"))
        need(ti is not None, "the view has no title (t52)")
        if ti is not None:
            if isp:
                nm = re.search(r'(?mi)^"?name"?:\s*"?(.*?)"?\s*$', t.split("\n---\n", 1)[0])
                want = nm.group(1) if nm else ""
            else:
                want = re.sub(r"[*_`]", "", sh1.group(1)).strip() if sh1 else ""
            need(ti.text() == want, "the title reads '%s', but the stored title is '%s'" % (ti.text()[:60], want[:60]))
            # The date line (C2), just above the title on an edition: the run's date.
            sib = [k for k in ti.up.kids if isinstance(k, N)]
            prev = sib[sib.index(ti) - 1] if sib.index(ti) > 0 else None
            if not isp and pub is not None:
                dl = prev.text() if prev is not None and prev.has("eyebrow") else ""
                m = re.fullmatch(r"(?:(\w+day) )?(\d{1,2}) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*(?: (\d{4}))?(?: W(\d{1,2}))?", dl)
                ok = bool(m) and int(m.group(2)) == pub.day and MON.index(m.group(3).lower()) + 1 == pub.month \
                    and (not m.group(1) or m.group(1) == DAYS[pub.weekday()]) and (not m.group(4) or int(m.group(4)) == pub.year) \
                    and (not m.group(5) or int(m.group(5)) == pub.isocalendar()[1])
                need(ok, "the date line reads '%s', not the run's date %s %d %s, week %d" % (dl[:40], DAYS[pub.weekday()], pub.day, MON[pub.month - 1].capitalize(), pub.isocalendar()[1]))
        # The covers line (C2): the window the stored opening states. Beside it, a blind spot names the day the
        # window ends (after) or the day after it, or the run's date; any other note holds only the opening's words
        # and dates. Nothing else may sit in the line.
        if not isp:
            sysl = main_.first(lambda x: x.has("sys"))
            MN = r"(January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)"
            cov = re.search(r"(?:Covering|Covers) (\d{1,2})(?: " + MN + r")?(?: (\d{4}))? to (\d{1,2}) " + MN + r"(?: (\d{4}))?", opening)
            sd = []
            if cov:
                y2 = int(cov.group(6)) if cov.group(6) else None
                sd = [(int(cov.group(1)), MON.index((cov.group(2) or cov.group(5))[:3].lower()) + 1, int(cov.group(3)) if cov.group(3) else y2),
                      (int(cov.group(4)), MON.index(cov.group(5)[:3].lower()) + 1, y2)]
            odates = dmy(opening)
            otoks = set(wtoks(re.sub(r"\b(\w{3})[a-z]*\b", r"\1 \g<0>", opening))) | {"covers", "to"}
            if sysl is not None:
                loose_ = "".join(k for k in sysl.kids if isinstance(k, str)).strip()
                need(not loose_, "the line under the title holds words outside its parts: " + loose_[:60])
                for k in sysl.kids:
                    if isinstance(k, N) and k.text() and not k.has("u"):
                        need(False, "the line under the title holds a part the page kit does not draw: " + k.text()[:60])
            us_ = [k for k in sysl.kids if isinstance(k, N) and k.has("u")] if sysl is not None else []
            need(not cov or sum(1 for u in us_ if u.text().startswith("Covers ")) == 1, "the line under the title must show the stored window once, as 'Covers <start> to <end>'")
            for u in us_:
                x = u.text()
                if x.startswith("Covers "):
                    pd = dmy(re.sub(r"^Covers (\d{1,2}) to", lambda m_: "Covers %s %s to" % (m_.group(1), (cov.group(5) if cov else "")), x))
                    need(re.fullmatch(r"Covers " + DM + " to " + DM, x) is not None and len(pd) == 2 and len(sd) == 2 and all(same(p_, s_) for p_, s_ in zip(pd, sd)), "the covers line reads '%s', but the stored edition covers %s" % (x[:40], cov.group(0) if cov else "no window"))
                elif x.startswith("Blind spot"):
                    ds = dmy(x)
                    ok_ = len(ds) == 1 and re.fullmatch(r"Blind spot (?:after )?" + DM, x) is not None and len(sd) == 2
                    if ok_:
                        end_ = sd[1]
                        ok_ = same(ds[0], end_) if x.startswith("Blind spot after") else (same(before(ds[0]), end_) or (pubd is not None and same(ds[0], pubd)))
                    need(ok_, "the blind spot reads '%s', but the stored window ends %s" % (x[:40], "%d %s" % (sd[1][0], MON[sd[1][1] - 1].capitalize()) if sd else "nowhere"))
                else:
                    ds = dmy(x)
                    need(all(any(same(d, e) for e in odates) for d in ds), "the line under the title names a date the stored opening does not: " + x[:60])
                    rest = [w for w in wtoks(re.sub(DM, " ", x)) if w not in otoks]
                    need(not rest, "the line under the title holds words the stored opening does not: %s (%s)" % (x[:60], " ".join(rest)))

        # The key (C2): the kit's one wording, in this order.
        for k in V.iter():
            if k.has("key"):
                got = [s_.text() for s_ in k.kids if isinstance(s_, N)]
                need(got == KEY and not "".join(s_ for s_ in k.kids if isinstance(s_, str)).strip(), "the key reads '%s', not the page kit's: %s" % (" | ".join(got)[:80], " | ".join(KEY)))
        # The side rail (C2): a pick names its item's title; every other link names its section as the section's
        # title does (a long title may be cut to its first words, or, when long, named by its first word and words
        # the section holds); every link opens a part of the view, once. Nothing else in the rail holds words but
        # its own title and the key.
        ids = {x.at["id"]: x for x in V.iter() if x.at.get("id")}
        for rl in [x for x in V.iter() if x.has("rail")]:
            seen = []
            for k in rl.iter():
                if k.tag == "a" and "data-to" in k.at:
                    to, lt = k.at["data-to"], k.text()
                    tg = ids.get(to)
                    need(to not in seen, "the side rail links twice to " + to)
                    seen.append(to)
                    if tg is None:
                        need(False, "the side rail links '%s' to nothing on the view" % lt[:40])
                        continue
                    if k.has("pick"):
                        h = tg.first(lambda x: x.tag in ("h3", "h4"))
                        need(h is not None and wtoks(h.text()) == wtoks(lt), "the side rail names a pick '%s', but its item is titled '%s'" % (lt[:50], h.text()[:50] if h else "nothing"))
                    else:
                        # The section's title: its eyebrow, its toggle's summary, or its callout's bold title.
                        e = tg.first(lambda x: x.has("eyebrow") or x.tag == "summary" or (x.tag == "b" and x.up.has("fu")))
                        et, lw = wtoks(e.text() if e else ""), wtoks(lt)
                        NEG = {"no", "not", "never", "without", "nor", "longer", "none"}
                        short_ = len(et) >= 5 and len(et) > len(lw) + 2 and len(lw) >= 2 and et[:1] == lw[:1] and set(lw) <= set(wtoks(tg.text())) \
                            and (NEG & set(et)) <= set(lw)
                        need(bool(lw) and ((et[:len(lw)] == lw and (len(lw) == len(et) or len(lw) >= 2)) or short_), "the side rail names a section '%s', but the section is titled '%s'" % (lt[:50], (e.text() if e else "nothing")[:50]))
            def rail_words(n, ok=False):
                # Text in the rail is read only inside a link to the view, the key, or the rail's own title.
                if isinstance(n, str):
                    if n.strip() and not ok:
                        need(False, "the side rail holds words that are not a link to the view: " + n.strip()[:60])
                    return
                if n.tag == "a":
                    need("data-to" in n.at, "the side rail holds a link that does not open a part of the view: " + n.text()[:60])
                    ok = True
                if n.has("key"):
                    ok = True
                if n.has("eyebrow") and n.has("ink"):
                    need(n.text() in ("In this edition", "On this page"), "the side rail's title reads '%s', not In this edition or On this page" % n.text()[:40])
                    ok = True
                for c_ in n.kids:
                    rail_words(c_, ok)
            rail_words(rl)

        # Run data the page script prints in the footer: who ran it in the kit's wording, and the version alone.
        # Read from the parsed view tag, as a browser reads it (any quoting or case, the first of a repeated name).
        vb_ = B()
        vb_.feed(mv.group(0))
        vb_.close()
        vn_ = vb_.root.kids[0] if vb_.root.kids and isinstance(vb_.root.kids[0], N) else None
        need(vn_ is not None and not getattr(vn_, "dup", False), "the view's own tag cannot be read once, as a browser reads it (missing or a repeated attribute)")
        vat = dict(vat, **{k: v for k, v in (vn_.at.items() if vn_ is not None else []) if k in ("data-by", "data-version")})
        if "data-by" in vat:
            need(vat["data-by"].strip() in ("a run with the operator", "a scheduled run"), "the view's data-by, printed in the footer, reads '%s', not 'a run with the operator' or 'a scheduled run'" % vat["data-by"][:60])
        if "data-version" in vat:
            need(bool(re.fullmatch(r"v\d+(?:\.\d+)*", vat["data-version"].strip())), "the view's data-version, printed in the footer, holds more than a version: " + vat["data-version"][:60])
        for n in V.iter():
            # The back link names its parent, a Copy button shows only its icon.
            if n.tag == "a" and n.has("back"):
                need(n.text() == ("Competitors" if isp else "All editions"), "the back link reads '%s', not '%s'" % (n.text()[:60], "Competitors" if isp else "All editions"))
            if n.tag == "button" and n.has("cp"):
                need(not n.text(), "a Copy button shows words: " + n.text()[:60])
            # The kit draws no form field in a view: a value, placeholder or label would be words the run never stored.
            if n.tag in ("input", "select", "option", "textarea"):
                need(False, "a form field (%s) inside the view" % n.tag)
            for at_ in ("value", "placeholder", "label"):
                if re.search(r"\w", n.at.get(at_, "")):
                    need(False, "words in a %s attribute inside the view: %s" % (at_, n.at[at_][:60]))
            # A cut-off story name shows its data-full as a popup: it must be the name itself.
            if n.has("sn") and "data-full" in n.at:
                need(" ".join(n.at["data-full"].split()) == n.text(), "a story name's popup reads '%s', not the name '%s'" % (n.at["data-full"][:60], n.text()[:60]))

        # The view's footer, outside its sections: who ran it (data-by) and the kit's credit line, nothing else.
        for f_ in [x for x in V.iter() if x.tag == "footer" and sec_of(x) is None]:
            fw = set(wtoks(vat.get("data-by", ""))) | {"by", "made", "with", "competitive", "intelligence", "v", "an", "open", "source", "system", "license", "see", "it", "on", "github", "a", "run", "the", "operator"}
            extra_ = [w for w in wtoks(f_.text()) if w not in fw and not re.fullmatch(r"v?\d+", w)]
            need(not extra_, "the footer holds words beyond who ran it and the credit line: " + " ".join(extra_)[:60])

        # Read dates (C4): on an edition the run reads its sources on its own date; on a profile each point shows
        # its own stored Read date.
        pts = {}
        if isp:
            for blk in re.split(r"(?m)^(?=#{3,4} )", body_src)[1:]:
                tl = re.match(r"#{3,4} (.+)", blk).group(1)
                rd_ = re.search(r"(?m)^- Read: (\S+)", blk)
                pts.setdefault(" ".join(wtoks(tl)), []).append(dmy(rd_.group(1))[0] if rd_ and dmy(rd_.group(1)) else None)
        # Every "Read <date>" in a source line, in any part or case, is a Read date.
        reads = []
        for sl_ in [x for x in V.iter() if x.has("src")]:
            # A source's own date note in its tooltip ("Undated, read 19 Oct") is the tooltip's, checked above.
            def bare(n):
                return " ".join((k if isinstance(k, str) else ("" if k.has("pop") else bare(k))) for k in n.kids)
            bt = " ".join(bare(sl_).split())
            for m_ in re.finditer(r"(?i)\bread\s+(" + DM + ")", bt):
                reads.append((sl_, m_.group(0)))
            # A Read date in any other form ("Read 2026-11-29", "Read Nov 29") is not how the kit writes it.
            for m_ in re.finditer(r"(?i)\bread\s+(\S+)", bt):
                if re.search(r"\d|^(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)", m_.group(1), re.I) and not re.match(r"(?i)read\s+" + DM, bt[m_.start():]):
                    need(False, "a Read date not written as the page kit writes it ('Read 10 Sep 2026'): " + bt[m_.start():m_.start() + 30])
        for sp, rtxt in reads:
            ds = dmy(rtxt)
            if not isp:
                need(len(ds) == 1 and pubd is not None and same(ds[0], pubd), "a source line reads '%s', not the run's date %s" % (rtxt[:30], "%d %s" % (pub.day, MON[pub.month - 1].capitalize()) if pub else "?"))
            else:
                it = next((x for x in sp.ups() if x.tag == "article" or x.has("it")), None)
                h = it.first(lambda x: x.tag in ("h3", "h4")) if it is not None else None
                st_ = pts.get(" ".join(wtoks(h.text())), []) if h is not None else []
                need(len(ds) == 1 and any(s_ is not None and same(ds[0], s_) for s_ in st_), "a source line reads '%s', but the point '%s' stores Read %s" % (rtxt[:30], h.text()[:40] if h else "?", ", ".join("%d %s" % (s_[0], MON[s_[1] - 1]) for s_ in st_ if s_) or "nothing"))
    if kit and not t.startswith("---\n"):
        # A toggle titled other than Details (the monthly Working record, design-system.md I4) holds reader content, not
        # an item's note: it is read back as its title line and its content, open, and compared like any section.
        def opened(x):
            while True:
                m = re.search(r"(?is)<details\b[^>]*>\s*<summary\b[^>]*>(?!\s*Details\s*</summary>)(.*?)</summary>", x)
                if not m:
                    return x
                depth, k, e_start = 1, len(x), len(x)
                for e in re.finditer(r"(?i)<(/?)details\b[^>]*>", x[m.end():]):
                    depth += -1 if e.group(1) else 1
                    if depth == 0:
                        e_start, k = m.end() + e.start(), m.end() + e.end()
                        break
                x = x[:m.start()] + "<div><p>" + m.group(1) + "</p>" + x[m.end():e_start] + "</div>" + x[k:]
        raw = opened(raw)
    if kit and not t.startswith("---\n"):
        # Blocks an edition draws in their own form (docs/design-system.md, section 5) are read back into the stored
        # form before any comparison, so a dropped or changed part still fails.
        def whole(x, start):
            # The element opening at start, to its own closing tag.
            m = re.match(r"<(\w+)\b", x[start:])
            depth, k = 1, len(x)
            for e in re.finditer(r"<(/?)" + m.group(1) + r"\b[^>]*>", x[start + m.end():]):
                depth += -1 if e.group(1) else 1
                if depth == 0:
                    k = start + m.end() + e.end()
                    break
            return k
        def cut_cls(x, cls):
            while True:
                m = re.search(r'<(\w+)\b[^>]*class="(?:[^"]*\s)?' + cls + r'(?:\s[^"]*)?"[^>]*>', x)
                if not m:
                    return x
                x = x[:m.start()] + x[whole(x, m.start()):]
        txt = lambda x: " ".join(html.unescape(re.sub(r"<[^>]+>", " ", x)).split())
        DATE = r"\b\d{1,2}\s+(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\b|\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\s+\d{4}\b|\b\d{4}-\d{2}-\d{2}\b"
        # Stories that built (L3): Story, Signals, Status; under the name the latest step and "N competitors" with
        # their names in a tooltip. Stored: - **<story>**, step <n>: <latest step>. Told by <A> and <B>. <Status>.
        def sty(m):
            tb = m.group(0)
            th = [txt(c) for c in re.findall(r"(?is)<th\b[^>]*>(.*?)</th>", tb)]
            need(th == ["Story", "Signals", "Status"], "Stories that built: the stories table has the columns %s, not Story, Signals, Status" % ", ".join(th))
            out = ""
            for r_ in re.findall(r"(?is)<tr\b[^>]*>(.*?)</tr>", re.sub(r"(?is)<thead\b.*?</thead>", "", tb)):
                c = re.findall(r"(?is)<td\b[^>]*>(.*?)</td>", r_)
                if len(c) != 3:
                    need(False, "Stories that built: a row has %d cells, not 3" % len(c))
                    continue
                # The narrow-screen line repeats the Signals and Status cells, word for word.
                # Every element carrying the class nar is read, whatever its tag or other classes: exactly one, a plain
                # <span class="nar">, whose words repeat the Signals and Status cells.
                nar, cell = [], c[0]
                while True:
                    mn = re.search(r'<(\w+)\b[^>]*class="([^"]*\bnar\b[^"]*)"[^>]*>', cell)
                    if not mn:
                        break
                    en_ = whole(cell, mn.start())
                    nar.append((mn.group(1).lower(), mn.group(2).split(), txt(cell[mn.start():en_])))
                    cell = cell[:mn.start()] + cell[en_:]
                sig_, st_ = txt(c[1]), txt(c[2])
                need(len(nar) == 1, "Stories that built: a row needs one narrow-screen line, not %d" % len(nar))
                need(all(tg == "span" and cl == ["nar"] and x == "%s signal%s · %s" % (sig_, "" if sig_ == "1" else "s", st_) for tg, cl, x in nar), "Stories that built: the narrow-screen line differs from the Signals and Status cells: %s" % " | ".join(x for _, _, x in nar)[:60])
                names = [txt(b) for pop in re.findall(r'(?is)<span class="pop">(.*?)</span>\s*</span>', cell) for b in re.findall(r"(?is)<b>(.*?)</b>", pop)]
                plain = txt(cut_cls(cell, "pop"))
                nm = re.search(r'(?is)<(\w+)\b[^>]*class="cn"[^>]*>(.*?)</\1>', cell)
                name = txt(nm.group(2)) if nm else ""
                n = re.search(r"(?:\s*·\s*)?\b(\d+) competitors?\s*$", plain)
                need(bool(nm) and bool(n), "Stories that built: a row needs the story name, then its latest step and 'N competitors': %s" % plain[:60])
                need(not n or int(n.group(1)) == len(names), "Stories that built: '%s' says %s competitors but its tooltip names %d" % (name, n.group(1) if n else "?", len(names)))
                step = plain[len(name):n.start() if n else len(plain)].strip(" ·") if plain.startswith(name) else plain
                need(not re.search(DATE, step), "Stories that built: a date under the story name '%s': %s" % (name, step[:60]))
                told = ", ".join(names[:-1]) + " and " + names[-1] if len(names) > 1 else "".join(names)
                out += "<p><b>%s</b>, step %s: %s. Told by %s. %s.</p>" % (name, txt(c[1]), step.rstrip("."), told, txt(c[2]))
            return out
        raw = re.sub(r'(?is)<table class="tb sty">.*?</table>', sty, raw)
        # Theme Watch (I1 per active theme, C6 for quiet and unread themes) is read back into its stored table, rows
        # in the order the page draws them: active themes, then quiet ones, then the themes not read.
        TWH = ["Theme watch", "Activity this cycle", "Since last cycle", "Reading"]
        GAPW = r"(?:Not scanned|Stopped early|Could not be read|Not confirmed|Missing)\b"
        def tw(m):
            blk = m.group(0)
            rows_ = []
            for art in re.findall(r"(?is)<article\b.*?</article>", blk):
                # The copy button is an icon: any words in it are text a reader sees that the stored row does not hold.
                need(all(not txt(b_) for b_ in re.findall(r"(?is)<button\b.*?</button>", art)), "Theme Watch: words inside a button: %s" % " ".join(txt(b_) for b_ in re.findall(r"(?is)<button\b.*?</button>", art))[:60])
                art = re.sub(r"(?is)<button\b.*?</button>", "", art)
                # One title, at most one meta line, at most one facts list, each fact named once.
                nti = re.findall(r"(?is)<h[3-6]\b[^>]*>(.*?)</h[3-6]>", art)
                nme = re.findall(r'(?is)<div\b[^>]*class="[^"]*\bmeta\b[^"]*"', art)
                need(len(re.findall(r'class="[^"]*\bdot\b', art)) <= 1, "Theme Watch: '%s' draws more than one threat dot" % txt((re.findall(r"(?is)<h[3-6]\b[^>]*>(.*?)</h[3-6]>", art) or ["?"])[0]))
                nfa = re.findall(r'(?is)<dl\b', art)
                dts = [txt(x) for x in re.findall(r"(?is)<dt\b[^>]*>(.*?)</dt>", art)]
                need(len(re.findall(r"(?is)<dd\b", art)) == len(dts), "Theme Watch: '%s' has a fact value with no fact name of its own" % (txt(re.search(r"(?is)<h[3-6]\b[^>]*>(.*?)</h[3-6]>", art).group(1)) if re.search(r"(?is)<h[3-6]\b", art) else "?"))
                need(len(nti) == 1 and len(nme) <= 1 and len(nfa) <= 1 and len(dts) == len(set(dts)), "Theme Watch: '%s' must hold one title, one meta line and one facts list, each fact once: %d titles, %d meta lines, %d facts lists, facts %s" % (txt(nti[0]) if nti else "?", len(nti), len(nme), len(nfa), ", ".join(dts)))
                ti_ = re.search(r"(?is)<h[3-6]\b[^>]*>(.*?)</h[3-6]>", art)
                me = re.search(r'(?is)<div class="meta">(.*?)</div>', art)
                parts = [txt(x) for x in re.findall(r"(?is)<span\b[^>]*>(.*?)</span>", me.group(1))] if me else []
                marks_ = [x for x in parts if x in ("Talk", "Implement")]
                lv = [re.fullmatch(r"(High|Moderate|Low) threat ([1-5])", x) for x in parts]
                lv = [x for x in lv if x]
                new = "New signal" in parts
                need(len(parts) == len(marks_) + len(lv) + new and len(marks_) <= 1 and len(lv) == 1, "Theme Watch: the meta line of '%s' must be Talk or Implement, the threat, then New signal: %s" % (txt(ti_.group(1)) if ti_ else "?", " | ".join(parts)))
                if lv:
                    band = {"1": "Low", "2": "Low", "3": "Moderate", "4": "High", "5": "High"}[lv[0].group(2)]
                    need(band == lv[0].group(1), "Theme Watch: '%s' is not the level of %s" % (lv[0].group(0), lv[0].group(2)))
                facts = dict((txt(a_), txt(b_)) for a_, b_ in re.findall(r"(?is)<dt\b[^>]*>(.*?)</dt>\s*<dd\b[^>]*>(.*?)</dd>", art))
                need(set(facts) <= {"Activity this cycle", "Since last cycle"}, "Theme Watch: '%s' shows facts other than Activity this cycle and Since last cycle: %s" % (txt(ti_.group(1)) if ti_ else "?", ", ".join(facts)))
                # Nothing else may sit in the item: what the stored row does not hold must not be on the page.
                rest_ = re.sub(r"(?is)<h[3-6]\b[^>]*>.*?</h[3-6]>|<div class=\"meta\">.*?</div>|<p>.*?</p>|<dl class=\"facts\">(?:\s*<dt\b[^>]*>.*?</dt>\s*<dd\b[^>]*>.*?</dd>)*\s*</dl>", " ", art, count=0)
                need(not txt(rest_), "Theme Watch: '%s' holds text that is not its title, meta line, reading or facts: %s" % (txt(ti_.group(1)) if ti_ else "?", txt(rest_)[:60]))
                need(not (new and "Since last cycle" in facts), "Theme Watch: a new signal shows no Since last cycle")
                body_ = " ".join(txt(x) for x in re.findall(r"(?is)<p>(.*?)</p>", re.sub(r"(?is)<dl\b.*?</dl>", "", art)))
                mk = ({"Talk": "🗣️ Talk · ", "Implement": "🔧 Implement · "}[marks_[0]] if marks_ else "") + (
                    "%s %s %s/5 · " % ({"High": "🔴", "Moderate": "🟡", "Low": "⚪"}[lv[0].group(1)], lv[0].group(1), lv[0].group(2)) if lv else "")
                rows_.append([txt(ti_.group(1)) if ti_ else "", facts.get("Activity this cycle", ""), "New signal" if new else facts.get("Since last cycle", ""), mk + body_])
            outer = re.sub(r"(?is)<article\b.*?</article>", "", blk[blk.find(">") + 1:blk.rfind("</div>")])
            need(not txt(re.sub(r'(?is)<p class="gl">.*?</p>', " ", outer)), "Theme Watch: text outside its items and grey lines: %s" % txt(re.sub(r'(?is)<p class="gl">.*?</p>', " ", outer))[:60])
            # Unread themes are gap lines stored under the table (one per opening word and reason): read back as
            # the same lines after it, in order.
            after = ""
            for g in re.findall(r'(?is)<p class="gl">(.*?)</p>', outer):
                alert = "#i-alert" in g
                g = txt(g)
                q = re.match(r"Quiet this cycle: (.+?)\.?$", g)
                if q and not alert and not after:
                    rows_ += [[n_.strip(), "Nothing this cycle", "", "⚪ Quiet"] for n_ in q.group(1).split(", ")]
                elif alert and re.match(GAPW + r"(?:, [^:]+)?: \S", g):
                    after += "<p>%s</p>" % html.escape(g)
                else:
                    need(False, "Theme Watch: a grey line that is neither the quiet themes nor a gap line after them: %s" % g[:60])
            return "<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>" % ("".join("<th>%s</th>" % h for h in TWH), "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % html.escape(c) for c in r_) for r_ in rows_)) + after
        if re.search(r'<div class="tw">', raw):
            while True:
                m_ = re.search(r'<div class="tw">', raw)
                if not m_:
                    break
                e_ = whole(raw, m_.start())
                raw = raw[:m_.start()] + tw(type("M", (), {"group": lambda self, *_: raw[m_.start():e_]})()) + raw[e_:]
            # The stored rows in the same order: active, then quiet.
            def order(m):
                ls = m.group(0).splitlines(True)
                hd, rest = ls[:2], ls[2:]
                act = next((i for i, c in enumerate(hd[0].strip().strip("|").split("|")) if c.strip().lower().startswith("activity")), 1)
                def kind_(l):
                    c = [x.strip() for x in l.strip().strip("|").split("|")]
                    if any(re.match(r"\W*" + GAPW, re.sub(r"[*_`]", "", x)) for x in c[1:]):
                        return 2
                    return 1 if act < len(c) and re.match(r"\W*Nothing\b", c[act]) else 0
                return "".join(hd + sorted(rest, key=kind_))
            t = re.sub(r"(?m)^\|\s*\**Theme[^\n]*\n\|[\s|:-]+\n(?:\|[^\n]*\n?)*", order, t)
    kit_src, kit_page = t, raw
    # The score legend line (rules/language-guidelines.md, score legend): only its marks and their short meanings, nothing else.
    LEGSEG = r"(?:(?:🗣|🔧|🔴|🟡|⚪|✅|🟠|◽)\ufe0f? ?)?(?:Talk|Implement|High|Moderate|Low|Self-declared|Independent, verified|Independent|Confirmed|Reported|Inferred)(?:: [^·.()\n]{1,60}| \([^·.()\n]{1,30}\)| \d(?:-\d)?)?\.?"
    islegend = lambda x: bool(re.fullmatch(r"🗣\ufe0f? ?Talk\b.*", re.sub(r"[*_]", "", x).strip())) and bool(re.fullmatch(LEGSEG + r"(?: · " + LEGSEG + r")+", re.sub(r"[*_]", "", x).strip()))
    # A verdict is compared on its mark and words: case, emphasis and the comma after the mark are not compared.
    vnorm = lambda x: " ".join(re.sub(r"^(Talk|Implement)\s*[,:;.]?\s*", r"\1 ", re.sub(r"[*_`]", "", x).strip()).lower().split())
    if kit:
        raw = re.sub(r'(?is)(<section\b[^>]*class="sec"[^>]*>)\s*<p class="eyebrow">(.*?)</p>', r"\1<h2>\2</h2>", raw)
        raw = re.sub(r'(?is)<h4\b[^>]*>\s*<a\b[^>]*class="cn"[^>]*>(.*?)</a>\s*</h4>', r"<h3>\1</h3>", raw)
        if t.startswith("---\n"):
            # A profile view. Its top (name, marks, last scan, lede, facts) draws the profile's fields: it is the header.
            # Where we win and Do not fight here are titled blocks; a point's title is its own line (h4, or a label).
            # The Stories section is drawn from the stories store, not from the profile, so it is not compared.
            raw = re.sub(r"(?is)<footer\b.*?</footer>|<aside\b.*?</aside>", "", raw)
            raw = re.sub(r'(?is)<section\b[^>]*id="[^"]*--stories"[^>]*>.*?</section>', "", raw)
            first = re.search(r'(?is)<section\b[^>]*class="sec', raw)
            if first:
                raw = "<header>" + raw[:first.start()] + "</header>" + raw[first.start():]
            raw = re.sub(r'(?is)(<section\b[^>]*>)\s*<div class="fu win[^"]*">\s*(?:<button\b.*?</button>)?\s*<b>(.*?)</b>', r"\1<h2>💚 \2</h2><div>", raw)
            raw = re.sub(r'(?is)(<section\b[^>]*>)\s*<div class="fu nof[^"]*">\s*(?:<button\b.*?</button>)?\s*<b>(.*?)</b>', r"\1<h2>⚠ \2</h2><div>", raw)
            # A bet (Bets reading, I1) holds its parts under labels (How we know, How committed they are): they are
            # its bold lines, not point titles.
            raw = re.sub(r'(?is)<article class="it bet">.*?</article>', lambda m: re.sub(r'(?is)<p class="lab">(.*?)</p>', r"<p>\1</p>", m.group(0)), raw)
            raw = re.sub(r'(?is)<p class="lab">(.*?)</p>', r"<h3>\1</h3>", raw)
            # A decision's title is its first sentence (ending at a full stop or a question mark), or all of it.
            raw = re.sub(r'(?is)<div class="fu[^"]*">\s*(?:<button\b.*?</button>)?\s*<b>(?:Decided|Open decision)</b>\s*(.*?(?:\?(?=\s|<)|(?=\.\s)|(?=\s*</div>)))\.?', r'<div><h3>\1</h3>', raw)
            raw = re.sub(r"(?is)<h4\b[^>]*>(.*?)</h4>", r"<h3>\1</h3>", raw)
            def clm(m):
                out = ""
                for r_ in re.findall(r"(?is)<tr\b[^>]*>(.*?)</tr>", m.group(1)):
                    c = re.findall(r"(?is)<td\b[^>]*>(.*?)</td>", r_)
                    if len(c) >= 2:
                        src = re.search(r'(?is)<div class="src">.*</div>', c[0])
                        claim = re.sub(r'(?is)<span class="d0">.*?</span>|<div class="src">.*</div>', "", c[0])
                        mark = re.search(r"\b(Talk|Implement)\b", re.sub(r"<[^>]+>", " ", c[1]))
                        out += "<h3>%s</h3><p>%s</p><div>%s</div>" % (claim, "Claim mark: " + mark.group(1) if mark else "", src.group(0) if src else "")
                return out
            raw = re.sub(r'(?is)<table class="tb clm">(.*?)</table>', clm, raw)
        def meta(m):
            x = html.unescape(re.sub(r"<[^>]+>", " ", m.group(1)))
            ti = re.search(r"\b(Talk|Implement)\b", x)
            th = re.search(r"\b(High|Moderate|Low) threat (\d)\b", x)
            if ti and not th and kit and t.startswith("---\n") and not re.search(r"\b(?:Self-declared|Independent)\b", x):
                return "<p>Mark: %s</p>" % ti.group(1)
            if th and not ti and kit and t.startswith("---\n"):
                return "<p>Threat: %s %s/5</p>" % (th.group(1), th.group(2))
            if not (ti and th):
                return m.group(0)
            return "<p>%s %s · %s %s %s/5</p>" % ({"Talk": "🗣️", "Implement": "🔧"}[ti.group(1)], ti.group(1), {"High": "🔴", "Moderate": "🟡", "Low": "⚪"}[th.group(1)], th.group(1), th.group(2))
        raw = re.sub(r'(?is)<div class="meta">(.*?)</div>', meta, raw)
        # A Reality check verdict is drawn as its mark, then its words (v3w, v3s): read back as the stored Verdict line.
        raw = re.sub(r'(?is)<p class="v3w">(.*?)</p>\s*(?:<p class="v3s">(.*?)</p>)?', lambda m: "<p>Verdict: %s</p>" % vnorm(html.unescape(re.sub(r"<[^>]+>", " ", m.group(1) + " " + (m.group(2) or "")))), raw)
        raw = re.sub(r'(?is)<div class="fr">\s*<span class="sw[^"]*">(.*?)</span>\s*<p>(.*?)</p>\s*</div>', r"<p>\1 · \2</p>", raw)
        def cmp(m):
            rows = re.findall(r"(?is)<tr\b[^>]*>(.*?)</tr>", m.group(1))
            # A link in a row (a Who owns whom source) reads as it is stored, [name](address).
            mdl = lambda c: re.sub(r'(?is)<a\b(?![^>]*class="cn")[^>]*href="(https?://[^"]+)"[^>]*>(.*?)</a>', lambda k: "[%s](%s)" % (re.sub(r"<[^>]+>", "", k.group(2)).strip(), k.group(1)), c)
            cells = lambda r: [re.sub(r"\s+,", ",", " ".join(html.unescape(re.sub(r"<[^>]+>", " ", mdl(c))).split())) for c in re.findall(r"(?is)<td\b[^>]*>(.*?)</td>", r)]
            # An Other competitors row: every name it gives is its own link to its own profile anchor.
            txt = lambda x: " ".join(html.unescape(re.sub(r"<[^>]+>", " ", x)).split())
            for r in rows:
                tds = re.findall(r"(?is)<td\b[^>]*>(.*?)</td>", r)
                if len(tds) < 2 or not re.search(r"\b(Quiet|Unconfirmed)\s*$", txt(tds[1])):
                    continue
                names = [x.strip() for x in txt(tds[0]).split(",") if x.strip()]
                lk = [(h, txt(n)) for h, n in re.findall(r'(?is)<a\b(?=[^>]*class="cn")[^>]*href="[^"#]*#([^"]*)"[^>]*>(.*?)</a>', tds[0])]
                own = lambda x: re.sub(r"[^a-z0-9]+", "-", x.lower()).strip("-")
                need([n for _, n in lk] == names and all(h == own(n) for h, n in lk),
                     "Other competitors: each name in the row '%s' needs its own link to its own profile" % ", ".join(names)[:80])
            return "".join("<p>%s</p>" % " · ".join(cells(r)) for r in rows)
        raw = re.sub(r'(?is)<table class="tb cmp">(.*?)</table>', cmp, raw)
        # The page's own key (side rail) and footer stand in for the stored legend line and closing stamp.
        t = re.sub(r"(?m)^\*?Legend:?\*?[^\n]*\n", "", t)
        head, sep, rest = t.partition("\n## ")
        head = "".join(l for l in head.splitlines(True) if not islegend(l))
        t = head + sep + rest
        t = re.sub(r"(?m)^[*_]?(?:Created )?(?:\d{1,2} [A-Z][a-z]+|[A-Z][a-z]+ \d{1,2},) \d{4} · v[\d.]+(?: · [^\n]*?)?[*_]?\s*$", "", t)
    if kit and not t.startswith("---\n"):
        # An edition's certainty is drawn as its word with a tooltip (Confirmed, Reported, Inferred); the chip's emoji is not drawn.
        # An "Independent, verified" origin is drawn as Independent with the word Confirmed. The words must match in order.
        cw = lambda x: [m.group(1) or "Confirmed" for m in re.finditer(r"(?:✅|🟠|◽)\ufe0f?\s*(Confirmed|Reported|Inferred)\b|\[Independent, verified\](?![^\n]*?(?:✅|🟠|◽))", x)]
        pw = re.findall(r"(?is)<u>\s*(Confirmed|Reported|Inferred)\s*</u>", raw)
        need(cw(t) == pw, f"certainty differs between source and rendered: source {cw(t)} vs rendered {pw}")
        t = re.sub(r"(?:✅|🟠|◽)\ufe0f?\s*(?=Confirmed\b|Reported\b|Inferred\b)", "", t)
    if kit and t.startswith("---\n"):
        # What they are is the profile's lede, drawn at the top of the view: its words must be there.
        wta = re.search(r"(?ms)^## [^\n]*What they are[^\n]*\n(.*?)(?=^## |^#{2,4} (?:\*\*)?[^\w\n*]*(?:Working record\b|Signal history)|\Z)", t)
        if wta:
            top = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", raw.split("</header>")[0])).split())
            # A --- divider is not reader text. An aside in the section (a decision note) is drawn in the top too, as its own block.
            flat = lambda x: " ".join(re.sub(r"[*_`\\]", "", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", x)).split())
            # A date reads the same whatever its form: the page draws "October 23, 2026" as "23 Oct 2026".
            _mo = "January February March April May June July August September October November December".split()
            _mi = lambda w: next(i for i, m in enumerate(_mo) if m.lower().startswith(w.lower()[:3])) + 1
            _md = r"(?:%s)[a-z]*" % "|".join(m[:3] for m in _mo)
            _dates = lambda x: re.sub(r"\b(\d{1,2}) (%s)\.? (\d{4})\b" % _md, lambda m: "%s-%02d-%02d" % (m.group(3), _mi(m.group(2)), int(m.group(1))),
                                      re.sub(r"\b(%s)\.? (\d{1,2}), (\d{4})\b" % _md, lambda m: "%s-%02d-%02d" % (m.group(3), _mi(m.group(1)), int(m.group(2))), x))
            _flat0 = flat
            flat = lambda x: _dates(_flat0(x))
            body = re.sub(r"(?m)^---\s*$", "", wta.group(1))
            parts = re.split(r"(?s)<aside>.*?</aside>", body)
            parts += ["\n".join(l for l in a.splitlines() if l.strip() and not re.fullmatch(r"[^\w\s]{1,3}", l.strip()))
                      for a in re.findall(r"(?s)<aside>(.*?)</aside>", body)]
            topf = flat(top)
            need(all(flat(x) in topf for x in parts), "What they are is not drawn at the top of the profile view")
            t = t[:wta.start()] + t[wta.end():]
            t = re.sub(r"(?m)^## [^\n]*What they are[^\n]*\n", "", t)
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
        # The latest-signal fields should match the newest Signal history row, when the profile has that table. They are
        # derived fields, never required for a profile to be well shaped (docs/data-contract.md), and the page draws them
        # as stored: a mismatch is a TO FIX line for the next run that changes the profile, not a parity fault.
        fd = {k: v.strip().strip('"') for k, v in fields}
        sh = re.search(r"(?s)^## [^\n]*Signal history\n(.*?)(?=^## |\Z)", t, re.M)
        srows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in (sh.group(1) if sh else "").splitlines() if re.match(r"\|\s*\d{4}-\d{2}-\d{2}\s*\|", l)]
        if srows and "latest_signal_on" in fd:
            top = max(srows, key=lambda c: c[0])
            if [fd.get("latest_signal_on", ""), fd.get("latest_signal", ""), fd.get("latest_signal_graded", "")] != [top[0], top[2], top[3]]:
                notes.append(f"TO FIX: latest-signal fields differ from the newest Signal history row: {top[0]}, {top[2]}, {top[3]}. Fix: the next run that changes the profile rewrites them from that row")
    # On a profile, Signal history and the Working record are kept for the system, not drawn as reader sections (competitor-profile-template.md), so parity skips them: their headings, rows, links and callouts. Other outputs keep every section.
    # A store still in the old form (competitor-profile-template.md, Moving to the item shape) can hold them under a lower
    # heading, such as "#### **Working record: ...**" then "### Signal history": cut from there to the next reader section.
    UNDRAWN = r"#{2,4} (?:\*\*)?[^\w\n*]*(?:Working record\b(?=[^\w\n]*(?::|$))|Signal history\s*(?:\*\*)?[ \t]*$)"
    undrawn = lambda x: re.sub(r"(?ms)^" + UNDRAWN + r"[^\n]*\n.*?(?=^#{1,2} (?!(?:\*\*)?[^\w\n*]*(?:Working record\b|Signal history))|\Z)", "", x)
    if profile:
        # On Notion they sit in one closed toggle at the bottom of the profile page, titled Working record (read-layer-adapters.md).
        raw = re.sub(r"(?is)<(details|toggle)\b[^>]*>\s*(?:<summary\b[^>]*>)?\s*Working record\b.*</\1>", "", raw)
    if profile:
        t, raw = undrawn(t), undrawn(raw)
    if kit and profile:
        # The old form keeps Where we win and Do not fight here as Notion asides (an emoji line, a bold title, then bold
        # point labels): read as the item form the page draws (C2, C3), a section with its points under it.
        def oldaside(m):
            inner_ = re.sub(r"^\s*[\U0001F000-\U0001FAFF\u2600-\u27BF]\ufe0f?\s*\n", "", m.group(1))
            ti_ = re.match(r"\s*\*\*(Where we win|Do not fight here)\*\*\s*\n", inner_)
            if not ti_:
                return inner_
            body_ = re.sub(r"(?m)^\*\*([^*\n]+)\*\*\s*$", r"### \1", inner_[ti_.end():])
            return "## %s %s\n%s" % ("💚" if ti_.group(1) == "Where we win" else "⚠️", ti_.group(1), body_)
        oldasides = lambda x: re.sub(r"(?ms)^<aside>\s*\n(.*?)^</aside>[ \t]*$", oldaside, x)
        t = oldasides(t)
    # A Notion page (its body as the Notion API returns it) or a Claude doc (exported as Markdown), told from the render
    # itself: Notion writes its own tags (<span color=...>, <callout>, <toggle>, <table header-row=...>, <p />); a doc
    # writes its section titles in bold (## **Title**) and no HTML block tags. The five blocks with a drawn form of their
    # own (flash What users actually say; monthly Stories that built, Who owns whom, Theme Watch; profile Bets reading)
    # are drawn there from the read layer guide's pieces (templates/read-layer-adapters.md). Each is read back into its
    # stored form, as for a Claude page, and compared line by line, word by word, so a dropped or changed row, quote,
    # score or tag fails. A Theme Watch drawn as a Notion <table> is not one of these forms: it is read as drawn and
    # fails, as on main.
    lnotion = not kit and bool(re.search(r'<span color="|<callout\b|<toggle>|<table header-row=|^<p />', raw, re.M))
    ldoc = not kit and not lnotion and bool(re.search(r"(?m)^#{2,3} \*\*", raw)) and not re.search(r"(?i)<(?:html|body|section|div|article|h[1-6]|p)\b", raw)
    if lnotion:
        # The page body as Notion's fetch really returns it: <b> for bold, a grey line as <i><span color="gray">, split
        # into several spans around each link and line break, \[ \] escapes, chips as <code>, an OKR line in
        # <span color="blue">. Read into one form first: bold as **, each grey line one <span color="gray">*...*</span>.
        GSEG = r'<i><span color="gr[ae]y">(?:(?!</span>).)*</span></i>|\[<i><span color="gr[ae]y">(?:(?!</span>).)*</span></i>\]\([^)\s]*\)|<span color="gr[ae]y"><br\s*/?></span>'
        def grun(m):
            x = re.sub(r'<span color="gr[ae]y"><br\s*/?></span>', "\n", m.group(0))
            x = re.sub(r'<i><span color="gr[ae]y">((?:(?!</span>).)*)</span></i>', r"\1", x)
            return "<br>".join('<span color="gray">*%s*</span>' % p_.strip() for p_ in x.split("\n") if p_.strip())
        raw = re.sub(r"(?:%s)+" % GSEG, grun, raw)
        raw = re.sub(r"(?s)<b>(.*?)</b>", r"**\1**", raw)
        raw = re.sub(r"(?s)<code>(.*?)</code>", r"\1", raw)
        raw = re.sub(r'(?s)<span color="blue">(.*?)</span>', r"\1", raw)
        raw = raw.replace("\\[", "[").replace("\\]", "]")
    if ldoc:
        # A Claude doc as its Markdown export really returns it: the doc title as a "# " line and a byline (date and
        # author) under it, &#91; and \[ \] escapes, a quote's continuation lines without ">", each callout a one-cell
        # table. The title and byline are the doc's own, not the edition's; a callout is read as its cell's words.
        ls_, out_ = raw.split("\n"), []
        k_ = next((n for n, l in enumerate(ls_) if l.strip()), len(ls_))
        if k_ < len(ls_) and ls_[k_].startswith("# "):
            ls_ = ls_[k_ + 1:]
            k_ = next((n for n, l in enumerate(ls_) if l.strip()), len(ls_))
            if k_ < len(ls_) and re.fullmatch(r"[A-Z][a-z]{2,8}\.? \d{1,2}, \d{4} · \S.*", ls_[k_].strip()):
                ls_ = ls_[k_ + 1:]
        n = 0
        while n < len(ls_):
            s = ls_[n].strip()
            c1 = re.fullmatch(r"\|(.*)\|", s)
            if c1 and "|" not in c1.group(1).replace("\\|", "") and n + 1 < len(ls_) and re.fullmatch(r"\|\s*:?-{3,}:?\s*\|", ls_[n + 1].strip()):
                out_.append(c1.group(1).strip())
                n += 2
                continue
            if s and not s.startswith(">") and out_ and out_[-1].startswith(">") and out_[-1].rstrip().endswith("\\"):
                out_.append("> " + s)
            else:
                out_.append(ls_[n])
            n += 1
        raw = "\n".join(out_).replace("&#91;", "[").replace("&#93;", "]").replace("\\[", "[").replace("\\]", "]")
    if lnotion or ldoc:
        BGAP = r"(?:Not scanned|Stopped early|Could not be read|Not confirmed|Missing)\b"
        bold1 = lambda l: re.fullmatch(r"\*\*([^*]+)\*\*", l.strip().rstrip("\\").strip())
        def bgrey(l):
            # A grey line's words (Notion: <span color="gray">, italic inside; doc and stored: an italic line), or None.
            s = l.strip().rstrip("\\").strip()
            m = re.fullmatch(r'<span color="gr[ae]y">(.*)</span>', s)
            if m:
                s = m.group(1).strip()
            m2 = re.fullmatch(r"\*(?!\*)(.*?)(?<!\*)\*", s) or re.fullmatch(r"_(?!_)(.*?)(?<!_)_", s)
            return (m2.group(1) if m2 else s).strip() if (m or m2) else None
        bnorm = lambda l: " ".join((bgrey(l) if bgrey(l) is not None else l.strip().rstrip("\\").strip()).replace("\ufe0f", "").split())
        def blines(seg):
            # The render's lines, one per stored line: <br> and a doc's hard break split a line, a quote keeps its
            # marker on each line, empty paragraphs, callout tags and table rules drop. Each is (grey or not, words).
            out = []
            for l in seg:
                s = l.strip()
                if not s or s == "<p />" or re.match(r"</?callout\b", s) or re.fullmatch(r"\|[\s|:-]+\|?", s):
                    continue
                c1 = re.fullmatch(r"\|([^|]*)\|", s)
                if c1:
                    s = c1.group(1).strip()
                q = s.startswith(">")
                for k, p_ in enumerate(re.split(r"<br\s*/?>", s)):
                    p_ = p_.strip().rstrip("\\").strip()
                    if q:
                        # A continuation may already carry its own marker ("<br>> where"): one marker per line.
                        p_ = "> " + re.sub(r"^(?:>\s*)+", "", p_)
                    if p_ and p_ != ">":
                        out.append((bgrey(p_) is not None, bnorm(p_)))
            return out
        stored_ = lambda seg: [bnorm(l) for l in seg if l.strip() and l.strip() != "<p />"]
        def bstories(seg):
            # Stories that built, drawn as a table (Story, Signals, Status): under the name, the latest step and
            # "N competitors: names". Stored: - **<story>**, step <n>: <latest step>. Told by <A> and <B>. <Status>.
            j = "\n".join(seg)
            # Notion returns a table as <table> rows or, as its fetch does, as a pipe table; a doc always as a pipe table.
            htab = lnotion and bool(re.search(r"(?i)<tr\b", j))
            if htab:
                rows_ = [[x.strip() for x in re.findall(r"(?is)<t[dh]\b[^>]*>(.*?)</t[dh]>", tr)] for tr in re.findall(r"(?is)<tr\b[^>]*>(.*?)</tr>", j)]
            else:
                rows_ = [[x.strip() for x in l.strip().strip("|").split("|")] for l in seg if l.strip().startswith("|") and not re.fullmatch(r"\|[\s|:-]+\|?", l.strip())]
            rest_ = re.sub(r"(?is)<table\b.*?</table>", "", j) if htab else "\n".join(l for l in seg if not l.strip().startswith("|"))
            out = []
            if rows_:
                need([bnorm(x).replace("*", "") for x in rows_[0]] == ["Story", "Signals", "Status"], "Stories that built: the stories table has the columns %s, not Story, Signals, Status" % ", ".join(rows_[0]))
            for c in rows_[1:]:
                if len(c) != 3:
                    need(False, "Stories that built: a row has %d cells, not 3" % len(c))
                    continue
                m = re.fullmatch(r"\W*\*\*([^*]+)\*\*\s*<br\s*/?>\s*(.*)", c[0], re.S)
                sub_ = bnorm(m.group(2)) if m else ""
                n = re.fullmatch(r"(.*?) · (\d+) competitors?: (.+)", sub_)
                need(bool(m and n), "Stories that built: a row needs the story name, then its latest step and 'N competitors: names': %s" % bnorm(c[0])[:60])
                if not (m and n):
                    continue
                names = [x.strip() for x in n.group(3).split(",") if x.strip()]
                need(int(n.group(2)) == len(names), "Stories that built: '%s' says %s competitors but names %d" % (m.group(1), n.group(2), len(names)))
                told = ", ".join(names[:-1]) + " and " + names[-1] if len(names) > 1 else "".join(names)
                out.append("- **%s**, step %s: %s. Told by %s. %s." % (m.group(1).strip(), bnorm(c[1]), n.group(1).rstrip("."), told, bnorm(c[2])))
            return out + [x for _, x in blines(rest_.splitlines())]
        def bowners(seg):
            # Who owns whom, drawn as title-pairs: the bold company and status, then the grey note.
            # Stored: - **<Company>** · <status> · <note, with its date>, [<source>](<url>).
            ls, out, k = blines(seg), [], 0
            while k < len(ls):
                g, x = ls[k]
                if not g and re.fullmatch(r"\*\*[^*]+\*\* · [^·]+", x) and k + 1 < len(ls) and ls[k + 1][0]:
                    out.append("- %s · %s" % (x, ls[k + 1][1]))
                    k += 2
                    continue
                out.append(x)
                k += 1
            return out
        def bbets(seg):
            # Bets reading, drawn as one item per bet: the bold bet, a grey meta line (evidence classes · distance),
            # its title-pairs, What it means for us as the blue callout, then the grey Read line.
            ls, out, cur = blines(seg), [], None
            for k, (g, x) in enumerate(ls):
                b = bold1(x)
                if b and not g and k + 1 < len(ls) and ls[k + 1][0] and not re.match(r"Read\b", ls[k + 1][1]):
                    cur = {"t": b.group(1), "m": None, "r": None, "p": []}
                    out.append(cur)
                    continue
                if cur is None:
                    out.append(x)
                    continue
                if g and cur["m"] is None and not cur["p"]:
                    cur["m"] = x
                elif g and re.fullmatch(r"Read:? \S+", x):
                    cur["r"] = x.split(None, 1)[1]
                else:
                    cur["p"].append(x)
            res = []
            for c in out:
                if isinstance(c, str):
                    res.append(c)
                    continue
                ev, _, ds = (c["m"] or "").rpartition(" · ") if " · " in (c["m"] or "") else (c["m"] or "", "", "")
                res += ["### " + c["t"]] + (["- Evidence: " + ev] if ev else []) + (["- Distance: " + ds] if ds else []) + (["- Read: " + c["r"]] if c["r"] else []) + c["p"]
            return res
        def bwatch(ls, i, side):
            # Theme Watch, from its title line: the stored table (rows active then quiet, as the page draws them) and the
            # gap lines under it. Drawn: one item per active theme (bold theme, grey meta line, reading, grey Activity
            # line), the quiet themes on one grey line, then the gap lines. Returns the end line and the stored form.
            j, tab, gaps = i + 1, [], []
            drawn = side == "r" and not any(l.strip().startswith("|") for l in ls[i + 1:i + 4] if l.strip())
            if not drawn:
                while j < len(ls) and (not ls[j].strip() or ls[j].strip().startswith("|") or (bgrey(ls[j]) is not None and re.match(r"\W*" + BGAP, bgrey(ls[j])))):
                    s = ls[j].strip()
                    if s.startswith("|"):
                        tab.append([x.strip() for x in s.strip("|").split("|")])
                    elif s:
                        gaps.append(bnorm(s))
                    j += 1
                head_, body_ = tab[:2], tab[2:]
                quiet_ = lambda c: len(c) > 1 and bool(re.match(r"\W*Nothing\b", c[1]))
                body_ = sorted(body_, key=quiet_)
            else:
                nxt = lambda k: next((m for m in range(k + 1, len(ls)) if ls[m].strip() and ls[m].strip() != "<p />"), len(ls))
                head_, body_, quiet = [["Theme watch", "Activity this cycle", "Since last cycle", "Reading"], ["---"] * 4], [], []
                while j < len(ls):
                    s = ls[j].strip()
                    if not s or s == "<p />":
                        j += 1
                        continue
                    g = bgrey(s)
                    b = bold1(s)
                    if b and nxt(j) < len(ls) and bgrey(ls[nxt(j)]) is not None and re.search(r"\bthreat \d\b", bgrey(ls[nxt(j)])):
                        k = nxt(j)
                        parts = [x.strip() for x in bgrey(ls[k]).replace("\ufe0f", "").split(" · ")]
                        mk = [re.sub(r"^\W+", "", x) for x in parts if re.sub(r"^\W+", "", x) in ("Talk", "Implement")]
                        lv = [m for m in (re.fullmatch(r"(\W*)(High|Moderate|Low) threat ([1-5])", x) for x in parts) if m]
                        new = "New signal" in parts
                        need(len(parts) == len(mk) + len(lv) + new and len(mk) <= 1 and len(lv) == 1, "Theme Watch: the meta line of '%s' must be Talk or Implement, the threat, then New signal: %s" % (b.group(1), " | ".join(parts)))
                        if lv:
                            need({"1": "Low", "2": "Low", "3": "Moderate", "4": "High", "5": "High"}[lv[0].group(3)] == lv[0].group(2), "Theme Watch: '%s' is not the level of %s" % (lv[0].group(0), lv[0].group(3)))
                            need(lv[0].group(1).strip() == {"High": "🔴", "Moderate": "🟡", "Low": "⚪"}[lv[0].group(2)], "Theme Watch: '%s' must show the marker %s for %s" % (lv[0].group(0), {"High": "🔴", "Moderate": "🟡", "Low": "⚪"}[lv[0].group(2)], lv[0].group(2)))
                        reading, act, since, k = [], "", "", k + 1
                        while k < len(ls):
                            s2 = ls[k].strip()
                            if not s2 or s2 == "<p />":
                                k += 1
                                continue
                            g2 = bgrey(s2)
                            if g2 is not None and g2.startswith("Activity this cycle:"):
                                a_ = bnorm(s2)[len("Activity this cycle:"):].strip()
                                act, _, since = a_.partition(" · Since last cycle: ")
                                k += 1
                                break
                            if g2 is not None or (bold1(s2) and nxt(k) < len(ls) and bgrey(ls[nxt(k)]) is not None):
                                break
                            reading.append(bnorm(s2))
                            k += 1
                        need(not (new and since), "Theme Watch: a new signal shows no Since last cycle")
                        marks_ = ({"Talk": "🗣 Talk · ", "Implement": "🔧 Implement · "}[mk[0]] if mk else "") + ("%s %s %s/5 · " % ({"High": "🔴", "Moderate": "🟡", "Low": "⚪"}[lv[0].group(2)], lv[0].group(2), lv[0].group(3)) if lv else "")
                        body_.append([b.group(1).strip(), act.strip(), "New signal" if new else since.strip(), marks_ + " ".join(reading)])
                        j = k
                        continue
                    if g is not None and re.match(r"Quiet this cycle: ", g) and not quiet and not gaps:
                        quiet = [x.strip() for x in re.sub(r"\.$", "", bnorm(s)[len("Quiet this cycle: "):]).split(", ") if x.strip()]
                        body_ += [[x, "Nothing this cycle", "", "⚪ Quiet"] for x in quiet]
                        j += 1
                        continue
                    if g is not None and re.match(r"\W*" + BGAP, g):
                        gaps.append(bnorm(s))
                        j += 1
                        continue
                    break
            row_ = lambda c: "| " + " | ".join(bnorm(x) for x in c) + " |"
            return j, [bnorm(ls[i])] + [row_(c) for c in head_[:1]] + [row_(c) for c in body_] + gaps
        BSTART = [
            ("What users actually say", r"#{2,3} .*\bWhat users (?:actually )?say\b.*", True),
            ("Bets reading", r"#{2,3} .*\bBets reading\b.*", True),
            ("Stories that built", r"\*\*\W*Stories that built\*\*\\?", False),
            ("Who owns whom", r"\*\*Who owns whom\*\*\\?", False),
            ("Theme Watch", r"(?:\*\*[^*]*\bTheme Watch\b[^*]*\*\*|#{2,4} .*\bTheme Watch\b.*)\\?", False),
        ]
        def bread(text, side):
            # The text with each block in its stored form, and each block's stored form by name, in order.
            ls, out, found, i = [], [], [], 0
            for l in text.split("\n"):
                # On Notion a Title-pair may hold the bold title and the block's first line in one paragraph, joined by
                # <br>: what follows the <br> is read as the block's first line.
                br_ = re.match(r"(.*?)<br\s*/?>(.*)", l.strip())
                if br_ and any(re.fullmatch(p_, br_.group(1).strip(), re.I) for n, p_, h in BSTART if n in ("Stories that built", "Who owns whom")):
                    ls += [br_.group(1).strip(), br_.group(2).strip()]
                else:
                    ls.append(l)
            while i < len(ls):
                hit = next(((n, h) for n, p_, h in BSTART if re.fullmatch(p_, ls[i].strip(), re.I)), None)
                if not hit:
                    out.append(ls[i])
                    i += 1
                    continue
                name, heading = hit
                if name == "Theme Watch":
                    j, form = bwatch(ls, i, side)
                else:
                    j = i + 1
                    while j < len(ls):
                        s = ls[j].strip()
                        if re.match(r"#{1,%d} " % (2 if name == "Bets reading" else 6), s) or s == "---" or re.match(r"</?toggle\b", s) or (not heading and bold1(s)):
                            break
                        j += 1
                    seg = ls[i + 1:j]
                    asis = side == "s" or (name == "Bets reading" and any(l.startswith("### ") for l in seg)) or (name in ("Stories that built", "Who owns whom") and any(l.strip().startswith("- **") for l in seg))
                    if asis:
                        form = stored_(seg)
                    elif name == "What users actually say":
                        form = [x for _, x in blines(seg)]
                    elif name == "Bets reading":
                        form = bbets(seg)
                    elif name == "Stories that built":
                        form = bstories(seg)
                    else:
                        form = bowners(seg)
                    form = ([] if heading else [bnorm(ls[i])]) + form
                    if heading:
                        out.append(ls[i])
                found.append((name, form))
                out += [""] + form + [""]
                i = j
            return "\n".join(out), found
        t, sb = bread(t, "s")
        raw, rb = bread(raw, "r")
        bwords = lambda l: " ".join(re.sub(r"[*\\]", " ", l.replace("\ufe0f", "")).split())
        for name in dict.fromkeys(n for n, _ in sb + rb):
            sf, rf = [f for n, f in sb if n == name], [f for n, f in rb if n == name]
            if len(sf) != len(rf):
                need(False, "%s: on %s, the block stands %d times in the source and %d times on the page" % (name, "Notion" if lnotion else "a Claude doc", len(sf), len(rf)))
                continue
            for a_, b_ in zip(sf, rf):
                a_, b_ = [bwords(x) for x in a_], [bwords(x) for x in b_]
                if a_ != b_:
                    at = next((k for k in range(min(len(a_), len(b_))) if a_[k] != b_[k]), min(len(a_), len(b_)))
                    sw, pw = (a_[at] if at < len(a_) else "").split(), (b_[at] if at < len(b_) else "").split()
                    w_ = next((k for k in range(min(len(sw), len(pw))) if sw[k] != pw[k]), min(len(sw), len(pw)))
                    need(False, "%s differs between source and %s, read back into its stored form, at line %d, word %d: source '%s', page '%s'" % (name, "Notion" if lnotion else "the Claude doc", at + 1, w_ + 1, " ".join(sw[max(0, w_ - 4):w_ + 6]) or "none", " ".join(pw[max(0, w_ - 4):w_ + 6]) or "none"))
        PORD = ["Read", "Dated", "Threat", "Talk/Implement", "Story", "Origin", "Certainty", "Sources", "Verdict", "Status"]
        def pparts(x):
            # A profile item's parts in one order, Dated left out: the page draws no Dated part.
            ls, out = x.split("\n"), []
            k = 0
            while k < len(ls):
                run = []
                ispart = lambda l: bool(re.match(r"- (%s): " % "|".join(re.escape(p_) for p_ in PORD), l.strip()))
                while k < len(ls) and ispart(ls[k]):
                    run.append(ls[k].strip())
                    k += 1
                    # Blank lines between an item's parts (the meta line and the source line are paragraphs) are not a break.
                    nb = next((m for m in range(k, len(ls)) if ls[m].strip() and ls[m].strip() != "<p />"), len(ls))
                    if nb < len(ls) and ispart(ls[nb]):
                        k = nb
                if run:
                    out += sorted((r_ for r_ in run if not r_.startswith("- Dated: ")), key=lambda r_: PORD.index(r_[2:].split(":", 1)[0]))
                    continue
                out.append(ls[k])
                k += 1
            return "\n".join(out)
        if profile:
            # A profile's items are drawn per the Item row of the read layer guide: the title as a bold paragraph, the
            # body, one meta line (Talk or Implement, the threat, the story), then one source line (origin and
            # certainty, Read <date>, the links); a reality check item adds its Verdict line. Each section's fixed
            # subtitle is drawn under its title. Where we win and Do not fight here are the green and yellow callouts,
            # holding their title, subtitle and items; a doc export joins a callout into one paragraph. The positioning
            # block is a quote: Positioning, Currently, Previously, then the reading. Each is read back into its parts.
            SUBS = {"What changed since we last looked?", "Do they deliver what they claim?", "What do they say about themselves?", "What can we verify?", "Where are they heading?", "What do they build towards over time?", "Where do we hold the advantage?", "Where are they ahead?", "What we cannot answer yet", "How do we compare?", "What would make them more dangerous?"}
            WIN = {"Where we win": "💚", "Do not fight here": "⚠️"}
            SRCL = r"(?:(Self-declared|Independent(?:, verified)?)\s+)?(?:(?:✅|🟠|◽)\s*(Confirmed|Reported|Inferred)\s+)?Read (\d{4}-\d{2}(?:-\d{2})?|[Uu]ndated)(?:,\s*(.+))?"
            META = r"(?:(?:🗣|🔧)\s*(Talk|Implement))?\s*(?:·\s*)?(?:(?:🔴|🟡|⚪)\s*(High|Moderate|Low) ([1-5])/5)?(?:\s*·\s*(.+))?"
            ls, pre = raw.split("\n"), []
            k = 0
            while k < len(ls):
                s = ls[k].strip()
                co = re.match(r'<callout\b[^>]*\bicon="([^"]*)"', s)
                if co and re.match(r"(💚|⚠)", co.group(1)):
                    # A Notion green or yellow callout: its bold title is the section.
                    k += 1
                    while k < len(ls) and not ls[k].strip():
                        k += 1
                    b = bold1(ls[k]) if k < len(ls) else None
                    if b and b.group(1).strip() in WIN:
                        pre.append("## %s %s" % (WIN[b.group(1).strip()], b.group(1).strip()))
                        k += 1
                    continue
                dc = re.match(r"(💚|⚠)️?\s*\*\*(Where we win|Do not fight here)\*\*\s*(.*)$", s)
                if dc:
                    # A doc callout, its paragraphs joined into one: the title, the italic subtitle, then each item
                    # (its bold title, its body, its source line).
                    pre.append("## %s %s" % (WIN[dc.group(2)], dc.group(2)))
                    rest = dc.group(3)
                    sub_ = re.match(r"\*(?!\*)([^*]+)\*\s*", rest)
                    if sub_:
                        pre.append("*%s*" % sub_.group(1).strip())
                        rest = rest[sub_.end():]
                    bt = list(re.finditer(r"\*\*([^*]+)\*\*", rest))
                    if not bt or rest[:bt[0].start()].strip():
                        pre.append(rest[:bt[0].start() if bt else len(rest)].strip())
                    for n_, mi in enumerate(bt):
                        pre.append("**%s**" % mi.group(1).strip())
                        it = rest[mi.end():bt[n_ + 1].start() if n_ + 1 < len(bt) else len(rest)].strip()
                        ms = re.match(r"(.*?)\s*(" + SRCL + r")$", it)
                        body_, sl = (ms.group(1), ms.group(2)) if ms else (it, "")
                        pre += [x for x in (body_.strip(), sl.strip()) if x]
                    k += 1
                    continue
                if s == "</callout>" and any(re.match(r"## (💚|⚠)", p_) for p_ in pre[-40:]):
                    k += 1
                    continue
                pre.append(ls[k])
                k += 1
            out, sec, fresh, k = [], "", False, 0
            while k < len(pre):
                l = pre[k]
                s = l.strip()
                if s.startswith("## "):
                    sec, fresh = s, True
                    out.append(l)
                    k += 1
                    continue
                if not s or s == "<p />" or s == "---":
                    out.append(l)
                    k += 1
                    continue
                g = bgrey(s)
                if fresh and g is not None and " ".join(g.split()) in SUBS:
                    fresh = False
                    k += 1
                    continue
                fresh = False
                if "Bets reading" in sec or "What they are" in sec:
                    out.append(l)
                    k += 1
                    continue
                if s.startswith(">"):
                    # The positioning block: Positioning, then Currently, Previously, the reading.
                    q = []
                    while k < len(pre) and pre[k].strip().startswith(">"):
                        q.append(re.sub(r"^>\s*", "", pre[k].strip()))
                        k += 1
                    pcs = [bnorm(p_) for p_ in re.split(r"<br\s*/?>|\\\s*(?:\n|$)", "\n".join(q)) for p_ in [p_.strip()] if p_]
                    pcs = [p_ for x in pcs for p_ in x.split("\n") if p_.strip()]
                    if pcs and re.fullmatch(r"\*\*Positioning\*\*", pcs[0]):
                        for p_ in pcs[1:]:
                            mq = re.match(r"(Currently|Previously): (.*)$", p_)
                            out.append("- %s: %s" % ({"Currently": "Quote", "Previously": "Previously"}[mq.group(1)], mq.group(2)) if mq else "- Reading: " + p_)
                    else:
                        out += ["> " + x for x in q]
                    continue
                x = bnorm(s)
                b = bold1(s)
                if b and g is None:
                    out.append("### " + b.group(1).strip())
                    k += 1
                    continue
                mm = re.fullmatch(META, x)
                if mm and (mm.group(1) or mm.group(2)):
                    out += (["- Threat: %s %s/5" % (mm.group(2), mm.group(3))] if mm.group(2) else []) + (["- Talk/Implement: " + mm.group(1)] if mm.group(1) else []) + (["- Story: " + mm.group(4).strip()] if mm.group(4) else [])
                    k += 1
                    continue
                ms = re.fullmatch(SRCL, x)
                if ms:
                    out += ["- Read: " + ms.group(3)] + (["- Origin: " + ms.group(1)] if ms.group(1) else []) + (["- Certainty: " + ms.group(2)] if ms.group(2) else []) + (["- Sources: " + ms.group(4).strip()] if ms.group(4) else [])
                    k += 1
                    continue
                mv = re.fullmatch(r"Verdict: (.+)", x)
                if mv:
                    out.append("- Verdict: " + mv.group(1))
                    k += 1
                    continue
                out.append(l)
                k += 1
            raw = "\n".join(out)
            t, raw = pparts(t), pparts(raw)
        # Every word of the stored edition or profile, in order, is on the page, and the page holds no other word: a
        # dropped or changed line, callout, quote, score or tag fails. Compared as lowercase words (accented letters
        # kept), numbers and the signs % € $ £ + and minus (a hyphen counts only before a number, so list marks and
        # rules do not), after the blocks and items are read back; the page title (a page property on Notion, the
        # doc's own title) is left out, and so are link addresses, compared below.
        def wstream(x):
            x = re.sub(r"(?m)^# [^\n]*$", "", html.unescape(x)).replace("’", "'").replace("‘", "'")
            x = re.sub(r"\[([^\]]*)\]\([^)\s]*\)", r"\1", x)
            return re.findall(r"[^\W_]+(?:'[^\W_]+)?|[%€$£+−]|(?<![\w-])-(?=[\d€$£])", re.sub(r"<[^>]+>", " ", x).lower())
        ws, wr = wstream(t), wstream(raw)
        if ws != wr:
            at = next((k for k in range(min(len(ws), len(wr))) if ws[k] != wr[k]), min(len(ws), len(wr)))
            need(False, "words differ between source and %s, at word %d: source '%s', page '%s'" % ("Notion" if lnotion else "the Claude doc", at + 1, " ".join(ws[max(0, at - 5):at + 8]) or "none", " ".join(wr[max(0, at - 5):at + 8]) or "none"))
        mdl = lambda x: re.findall(r"\]\((https?://[^)\s]+)\)", x)
        need(mdl(t) == mdl(raw), "link targets differ between source and %s" % ("Notion" if lnotion else "the Claude doc"))
    raw_full, body = raw, re.sub(r"(?is)<(script|style)\b.*?</\1>", "", raw)
    r = undrawn(plain(raw)) if profile else plain(raw)
    noemoji = lambda x: re.sub(r"[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]", "", x) if kit else x
    heads = lambda x: [" ".join(noemoji(h).replace("**", "").split()) for h in re.findall(r"^#{2,3} +(.+)$", x, re.M)]
    # A mark and its threat are compared as one score. A lone mark (an entry with no threat score) is its own line,
    # "🗣️ Talk" in the source and the word alone in a kit page's meta line: compared too, so a page that drops or
    # flips it fails.
    scores = lambda x: [("Mark: " + m.group(1)) if m.group(1) else m.group(0) for m in re.finditer(r"(?:🗣️|🔧)[^\n·]*·\s*(?:🔴|🟡|⚪)[^\n]*?\d/5|(?m:^[ \t]*(?:(?:🗣️|🔧)[ \t]*)?(Talk|Implement)[ \t]*$)", x)]
    if kit and profile:
        # A stored profile point keeps its marks as parts (- Threat: High 4/5, - Talk/Implement: Implement); the page draws them as one meta line.
        # A claim's row shows only its Talk or Implement (the claims table of docs/design-system.md), so a claim is compared on that mark.
        def pscores(x):
            out, claims = [], False
            for blk in re.split(r"(?m)^(?=#{2,3} )", x):
                if blk.startswith("## "):
                    claims = "What they claim" in blk.split("\n", 1)[0]
                th = re.search(r"(?m)^- Threat: (High|Moderate|Low) (\d)/5", blk)
                ti = re.search(r"(?m)^- Talk/Implement: (Talk|Implement)", blk)
                vd = re.search(r"(?m)^- Verdict: (.+)$", blk)
                if vd:
                    out.append("Verdict: " + vnorm(vd.group(1)))
                # The old form: a quote block that opens with the bold verdict line, drawn as written.
                out += ["Verdict: " + v.strip() for v in re.findall(r"(?m)^>\s*\*\*Verdict: (.+?)\*\*\s*$", blk)]
                if claims and ti and blk.startswith("### "):
                    out.append("Claim mark: " + ti.group(1))
                elif ti and not th and blk.startswith("### "):
                    out.append("Mark: " + ti.group(1))
                elif th and not ti and blk.startswith("### "):
                    out.append("Threat: %s %s/5" % (th.group(1), th.group(2)))
                elif th and ti:
                    out.append("%s %s · %s %s %s/5" % ({"Talk": "🗣️", "Implement": "🔧"}[ti.group(1)], ti.group(1), {"High": "🔴", "Moderate": "🟡", "Low": "⚪"}[th.group(1)], th.group(1), th.group(2)))
            return out
        scores = lambda x, _s=scores: pscores(x) if x is t else re.findall(r"(?:🗣️|🔧)[^\n·]*·\s*(?:🔴|🟡|⚪)[^\n]*?\d/5|(?:Claim mark|Mark): (?:Talk|Implement)|Threat: (?:High|Moderate|Low) \d/5|Verdict: [^\n]+", x)
    for i, line in enumerate(r.splitlines(), 1):
        need(chr(8212) not in line, f"rendered: em dash on line {i}")
    need(heads(t) == heads(r), f"section headings differ: source {heads(t)} vs rendered {heads(r)}")
    # A line is compared as the reader sees it: a link as its text, a chip without its backticks. So a page that draws
    # the stored line faithfully passes, and the stored line is never edited to pass (operating-rules.md §11).
    drawn = lambda l: re.sub(r"`([^`\n]*)`", r"\1", re.sub(r"\[([^\]\n]*)\]\([^)\s]*\)", r"\1", l))
    legends = lambda x: [" ".join(noemoji(re.sub(r"^\s*(?:>\s*)?(?:\d+\.\s+|[-*]\s+)?", "", drawn(l))).replace("*", "").replace("\\" if kit else "*", "").strip(" _").split()) for l in x.splitlines() if " · " in l and not re.search(r"\d/5", l)
                         and not (kit and re.search(r"^\s*\||\]\(|`|\b(?:Self-declared|Independent)\b", l))]
    # On a kit page a table row, and a sources line (links, chips, origin words), are compared as a row or as reader
    # text, not here.
    need(legends(t) == legends(r), "legend lines differ between source and rendered")
    if not re.search(r"(?i)<a\s[^>]*\bhref=", raw_full):
        # A Markdown render keeps its links as written: since a line is compared by its link text, its link
        # targets are compared too, in order, so a changed or dropped address still fails.
        ltargets = lambda x: [u for l in x.splitlines() if " · " in l and not re.search(r"\d/5", l)
                              and not (kit and re.search(r"^\s*\||\]\(|`|\b(?:Self-declared|Independent)\b", l))
                              for u in re.findall(r"\]\(([^)\s]*)\)", l)]
        need(ltargets(t) == ltargets(r), "link targets differ on a legend or source line between source and rendered")
    need([" ".join(x.split()) for x in scores(t)] == [" ".join(x.split()) for x in scores(r)], "scores or their order differ between source and rendered" + (f": source {scores(t)} vs rendered {scores(r)}" if kit else ""))
    marks = lambda x: re.findall(r"✏|🚩|✅|💚|⚠|(?:So what|What's) for us", x.replace("\ufe0f", ""))
    need(marks(t) == marks(r), f"callouts differ between source and rendered: source {marks(t)} vs rendered {marks(r)}")
    if kit and profile:
        # Each point's origin and certainty are drawn as words in its source line: compared in order, one pair per point.
        sp = []
        for blk in re.split(r"(?m)^(?=#{2,3} |- Quote: )", undrawn(t)):
            o = re.search(r"(?m)^- Origin: (.+)$", blk)
            c = re.search(r"(?m)^- Certainty: (Confirmed|Reported|Inferred)\b", blk)
            if c:
                sp.append(((o.group(1).strip() if o else ""), c.group(1)))
        pp = []
        for chunk in re.split(r"(?i)<article\b|<h3>", raw):
            seen = []
            for o, c in re.findall(r"(?is)<span>\s*([^<>]*?)(?:&nbsp;|\s)*<span class=\"tip\"[^>]*>\s*<u>(Confirmed|Reported|Inferred)</u>", chunk):
                pr = (" ".join(html.unescape(o).split()), c)
                if pr not in seen:
                    seen.append(pr)
            pp += seen
        need(sp == pp, f"origin or certainty differs between source and rendered: source {sp} vs rendered {pp}")
    if kit:
        # Reader text: every title, sentence and source name of the stored source must be on the page, in order.
        # Compared as lowercase words (numbers and the symbols % € $ £ + kept), with month names read as their
        # three letters, so case, emphasis, emoji and punctuation drawn differently do not count. A sentence must
        # be one unbroken run of words on the page. A source line (origin, certainty, source names and dates) may
        # have tooltip words between its words, as the page draws it, but no more than a few.
        # Not compared this way: the opening line's date span (redrawn from the run's dates), the legend, the stamp,
        # tables (compared as rows) and a profile's mark lines (Read, Dated, Talk/Implement, Threat, Origin,
        # Certainty, Verdict, Status), which the checks above compare.
        MONTHS = "january february march april may june july august september october november december".split()
        def toks(x):
            x = html.unescape(x).replace("’", "'").replace("‘", "'")
            x = re.sub(r"\b(%s)[a-z]*\.? (\d{1,2}),? (\d{4})\b" % "|".join(m[:3] for m in MONTHS), r"\2 \1 \3", x, flags=re.I)
            x = re.sub(r"\b(\d{4})-(\d{2})-(\d{2})\b", lambda m: "%d %s %s" % (int(m.group(3)), MONTHS[int(m.group(2)) - 1], m.group(1)) if 0 < int(m.group(2)) < 13 else m.group(0), x)
            x = re.sub(r"\b(\d{4})-(\d{2})\b", lambda m: "%s %s" % (MONTHS[int(m.group(2)) - 1], m.group(1)) if 0 < int(m.group(2)) < 13 else m.group(0), x)
            w = re.findall(r"[a-z0-9]+(?:'[a-z]+)?|[%€$£+]", x.lower())
            return [t[:3] if t in MONTHS else t for t in w]
        def drop(x, cls):
            # Removes each element whose class list holds cls, with all it holds.
            out = ""
            while True:
                m = re.search(r'<(\w+)\b[^>]*class="(?:[^"]*\s)?' + cls + r'(?:\s[^"]*)?"[^>]*>', x)
                if not m:
                    return out + x
                tag, depth, k = m.group(1), 1, m.end()
                for e in re.finditer(r"<(/?)" + tag + r"\b[^>]*>", x[m.end():]):
                    depth += -1 if e.group(1) else 1
                    if depth == 0:
                        k = m.end() + e.end()
                        break
                out, x = out + x[:m.start()], x[k:]
        def inner(x, cls):
            # The text of each element whose class list holds cls.
            out = []
            for m in re.finditer(r'<(\w+)\b[^>]*class="(?:[^"]*\s)?' + cls + r'(?:\s[^"]*)?"[^>]*>', x):
                depth, k = 1, len(x)
                for e in re.finditer(r"<(/?)" + m.group(1) + r"\b[^>]*>", x[m.end():]):
                    depth += -1 if e.group(1) else 1
                    if depth == 0:
                        k = m.end() + e.end()
                        break
                out.append(x[m.end():k])
            return out
        pg = re.sub(r"(?is)<(script|style|svg)\b.*?</\1>|<aside\b.*?</aside>|<footer\b.*?</footer>", " ", kit_page)
        pg = drop(pg, "rail")
        # One word list for the page with its tooltips (ftoks), and the same without them (ptoks), with where each
        # ptoks word sits in ftoks, so a source is tied to the text around it.
        ftoks, ptoks, pmap = [], [], []
        def split_pops(x):
            # The page cut into text and tooltips, alternating, each tooltip whole even when it holds other spans.
            out = []
            while True:
                m = re.search(r'<(\w+)\b[^>]*class="(?:[^"]*\s)?pop(?:\s[^"]*)?"[^>]*>', x)
                if not m:
                    return out + [x]
                tag, depth, k = m.group(1), 1, len(x)
                for e in re.finditer(r"<(/?)" + tag + r"\b[^>]*>", x[m.end():]):
                    depth += -1 if e.group(1) else 1
                    if depth == 0:
                        k = m.end() + e.end()
                        break
                out += [x[:m.start()], x[m.start():k]]
                x = x[k:]
        for k, seg in enumerate(split_pops(pg)):
            w = toks(re.sub(r"<[^>]+>", " ", seg))
            if k % 2 == 0:
                pmap += range(len(ftoks), len(ftoks) + len(w))
                ptoks += w
            ftoks += w
        inv = lambda f: next((i for i, j in enumerate(pmap) if j >= f), len(pmap))
        # The reader's own words: the page without tooltips and without what the page draws itself (section titles
        # and subtitles, meta and source lines, labels, the facts list). Every word left must come from the source.
        rd = drop(pg, "pop")
        for cls in ("eyebrow", "sub", "meta", "src", "back", "key", "cp", "t52", "sys"):
            rd = drop(rd, cls)
        for cls in ("v3w", "v3s"):
            rd = drop(rd, cls)
        # An empty section's own grey line (design-system.md, Content kinds, Empty section) is the page's words, not the file's.
        rd = re.sub(r'(?is)<p class="gl">(?:\s*<svg\b.*?</svg>)?\s*Nothing to report this time\.?\s*</p>', " ", rd)
        # Compact rows (L2: Other competitors, Who owns whom) are reader text, cell by cell: every word must come from the source.
        rd = re.sub(r'(?is)<table class="tb cmp">(.*?)</table>', lambda m: "".join("<p>%s</p>" % " ".join(re.findall(r"(?is)<td\b[^>]*>(.*?)</td>", r_)) for r_ in re.findall(r"(?is)<tr\b[^>]*>(.*?)</tr>", m.group(1))), rd)
        rd = re.sub(r'(?is)<section\b[^>]*id="[^"]*--stories"[^>]*>.*?</section>|<table\b.*?</table>', " ", rd)
        # "Their own description." and "Before:" are a profile's own words over its self-description; an edition's quote
        # line holds only who said it and when.
        rd = re.sub(r'(?is)<p class="qn">(.*?)</p>', lambda m: "<p>" + (re.sub(r"Their own description\.|Before:", " ", m.group(1)) if profile else m.group(1)) + "</p>", rd)
        rd = re.sub(r"(?is)<details\b.*?</details>|<dl\b.*?</dl>|<button\b.*?</button>|<b>(?:What's for us|Decided|Open decision)</b>", " ", rd)
        rd = re.sub(r'(?is)(<div class="fu (?:win|nof)[^"]*">\s*)<b>.*?</b>', r"\1", rd)
        rtoks, rcov = toks(re.sub(r"<[^>]+>", " ", rd)), set()
        # The opening line is drawn above the first section: its words cover only text there.
        top_n = len(toks(re.sub(r"<[^>]+>", " ", rd.split('<section class="sec"', 1)[0])))
        src, isprof = kit_src, kit_src.startswith("---\n")
        if isprof:
            src = re.sub(r"\A---\n.*?\n---\n", "", src, flags=re.S)
            src = oldasides(undrawn(src))
            # What they are is drawn at the top of the view, wherever the profile stores it (checked above): its
            # lines are read there, first, so a profile storing it below another section still reads in order.
            wta_ = re.search(r"(?ms)^## [^\n]*What they are[^\n]*\n(.*?)(?=^## |\Z)", src)
            if wta_ and src[:wta_.start()].strip():
                src = wta_.group(1) + "\n" + src[:wta_.start()] + src[wta_.end():]
        h1 = list(re.finditer(r"(?m)^# .*(?:Digest|Flash Report|Monthly|Reality check).*$", src))
        if h1:
            src = src[h1[-1].end():]
        def find_run(st, stream, at):
            # The first unbroken run of st in stream at or after at; -1 when none.
            return next((i for i in range(at, len(stream) - len(st) + 1) if stream[i:i + len(st)] == st), -1)
        def loose(st, stream, at, gap=12):
            # st in order in stream from at, with at most gap other words between two of its words; end or -1.
            for i in range(at, len(stream)):
                if stream[i] != st[0]:
                    continue
                k, ok = i, True
                for w in st[1:]:
                    nxt = next((j for j in range(k + 1, min(len(stream), k + 2 + gap)) if stream[j] == w), -1)
                    if nxt < 0:
                        ok = False
                        break
                    k = nxt
                if ok:
                    return k + 1
            return -1
        SKIP = ("Read", "Dated", "Threat", "Talk/Implement", "Origin", "Certainty", "Verdict", "Status", "Story", "Evidence", "Distance", "Sharpest")
        # An item's parts: a list line that starts with another word and a colon ("- Where they are close: ...") is reader text.
        PARTS = r"(?:%s)" % "|".join(re.escape(k) for k in SKIP + ("Sources", "Note", "Quote", "Previously", "Reading", "Question"))
        # A point's story is drawn in its meta line, before its text: story names are compared as their own list.
        if isprof:
            sst = [" ".join(toks(v)) for v in re.findall(r"(?m)^- Story: (.+)$", src)]
            pst = [" ".join(toks(re.sub(r"<[^>]+>", " ", v))) for v in re.findall(r'(?is)<span class="sn"[^>]*>(.*?)</span>', kit_page)]
            need(sst == pst, f"story names differ between source and rendered: source {sst} vs rendered {pst}")
            # A bet's tags (its evidence classes, then its distance) are its meta line, in order.
            bets = re.search(r"(?ms)^## [^\n]*Bets reading[^\n]*\n(.*?)(?=^## |\Z)", src)
            stg = []
            for blk in re.split(r"(?m)^(?=### )", bets.group(1) if bets else "")[1:]:
                ev = re.search(r"(?m)^- Evidence: (.+)$", blk)
                ds = re.search(r"(?m)^- Distance: (.+)$", blk)
                stg.append([x.strip() for x in (ev.group(1).split(",") if ev else [])] + ([ds.group(1).strip()] if ds else []))
            ptg = [[" ".join(html.unescape(re.sub(r"<[^>]+>", " ", x)).split()) for x in re.findall(r"(?is)<span\b[^>]*>(.*?)</span>", mm.group(1))]
                   for mm in re.finditer(r'(?is)<article class="it bet">.*?<div class="meta mw">(.*?)</div>', kit_page)]
            need(stg == ptg, f"Bets reading tags differ between source and rendered: source {stg} vs rendered {ptg}")
        pos, fpos, missing, opening = 0, 0, [], True
        pend = {}
        for l in src.splitlines():
            x = l.strip().replace("\\[", "[").replace("\\]", "]")
            if x.startswith("## "):
                opening = False
            if x.startswith("#"):
                pend = {}
            if not x or x.startswith(("#", "|")) or x == "---":
                continue
            part = re.match(r"^- (%s): (.*)$" % PARTS, x) if isprof else None
            if part and part.group(1) in ("Origin", "Certainty", "Dated"):
                pend[part.group(1)] = part.group(2)
            if part and part.group(1) in SKIP:
                continue
            if part and part.group(1) == "Sources":
                # A point's source line shows its origin, certainty, source names and date together.
                x = "- Sources: " + " ".join(pend.get(k, "") for k in ("Origin", "Certainty")) + " " + part.group(2) + " " + re.sub(r"(?i)^undated$", "", pend.get("Dated", "").strip())
                part = re.match(r"^- ([\w/ -]+): (.*)$", x)
            issrc = bool(part and part.group(1) == "Sources") or bool(re.match(r"^\*?\[(?:Self-declared|Independent)|^\*?(?:✅|🟠|◽)", x))
            x = part.group(2) if part else x
            x = re.sub(r"^>\s*(?:\*\*What's for us\.\*\*\s*)?", "", x)
            x = re.sub(r"^(?:\d+\.|[-*])\s+(?:(?:Quote|Question):\s*)?", "", x)
            x = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", x)
            if opening:
                x = re.sub(r"(?:^|(?<=[.*]\s))\*?(?:Covering|Covers) [^.]*\.\s*", "", x)
                x = re.sub(r"\*?(?:Not covered:[^.]*|Anything from [^.]* not covered yet)\.\s*", "", x)
                # The opening legend, in either written form, is stood in for by the page's own key (side rail).
                if re.match(r"^\*?(?:Legend:|🗣️ Talk:)", x) or islegend(x):
                    continue
            if re.match(r"^[*_]?(?:Created )?(?:\d{1,2} [A-Z][a-z]+|[A-Z][a-z]+ \d{1,2},) \d{4} · v[\d.]+(?: · [^\n]*)?[*_]?$", x):
                continue
            x = re.sub(r"(?:🗣️|🔧)\s*(?:Talk|Implement)\s*·\s*(?:🔴|🟡|⚪)\s*(?:High|Moderate|Low)\s*\d/5\.?", "", x)
            # A mark alone, the marker line of an entry holding only corporate events, is drawn by the page's own mark.
            x = re.sub(r"^(?:🗣️|🔧)\s*(?:Talk|Implement)$", "", x)
            # A source written at the end of a line is compared as a source line.
            cut = re.search(r" \[(?:Self-declared|Independent)", x)
            head_, tail = (x[:cut.start()], x[cut.start() + 1:]) if cut else (x, "")
            if tail:
                x, srcs = head_, [tail]
            else:
                srcs = []
            if issrc:
                x, srcs = "", ([head_] + srcs if tail else [x])
            for sent in re.split(r"(?<=[.!?])\s+", x):
                st = toks(sent)
                if not st:
                    continue
                hit = find_run(st, ptoks, pos)
                if hit < 0:
                    missing.append(" ".join(sent.split())[:80])
                else:
                    pos = hit + len(st)
                    fpos = max(fpos, pmap[pos - 1] + 1)
            for sl in srcs:
                st = toks(re.sub(r"\bverified\b", "confirmed", sl))
                stop = loose(st, ftoks, fpos) if st else fpos
                if stop < 0:
                    missing.append(" ".join(sl.split())[:80])
                else:
                    fpos = stop
                    pos = max(pos, inv(stop))
        need(not missing, "reader text missing or changed on the page, or out of order: " + " | ".join(missing[:5]))
        # Which of the reader's words the source holds: every line of the source, cut at its commas and full stops,
        # each part marking the first place on the page that holds it and is not marked yet.
        # Only reader lines count here: section titles, the legend, the stamp, the opening line's date span, mark
        # parts and source lines are drawn in the page's own parts, so their words cannot cover reader text.
        srcbag, notebag, opening = {"confirmed", "reported", "inferred", "self", "declared", "independent"}, set(), True
        for l in src.splitlines():
            x = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", l.strip().replace("\\[", "[").replace("\\]", "]"))
            if x.startswith("## "):
                opening = False
            if re.match(r"^#{1,2} ", x) or x == "---":
                continue
            part = re.match(r"^- (%s): " % PARTS, x) if isprof else None
            if (part and part.group(1) in SKIP + ("Sources",)) or re.match(r"^\*?(?:\[(?:Self-declared|Independent)|✅|🟠|◽|Legend:|🗣️ Talk:)", x) \
                    or re.match(r"^[*_]?(?:Created )?(?:\d{1,2} [A-Z][a-z]+|[A-Z][a-z]+ \d{1,2},) \d{4} · v[\d.]+", x):
                srcbag.update(toks(re.sub(r"\bverified\b", "confirmed", x)))
                continue
            cut = re.search(r" \[(?:Self-declared|Independent)", x)
            if cut:
                srcbag.update(toks(re.sub(r"\bverified\b", "confirmed", x[cut.start():])))
                x = x[:cut.start()]
            if opening:
                x = re.sub(r"(?:^|(?<=[.*]\s))\*?(?:Covering|Covers) [^.]*\.\s*", "", x)
            x = re.sub(r"(?:🗣️|🔧)\s*(?:Talk|Implement)\s*·\s*(?:🔴|🟡|⚪)\s*(?:High|Moderate|Low)\s*\d/5\.?", "", x)
            # A mark alone, the marker line of an entry holding only corporate events, is drawn by the page's own mark.
            x = re.sub(r"^(?:🗣️|🔧)\s*(?:Talk|Implement)$", "", x)
            x = re.sub(r"^(?:#+|>|(?:\d+\.|[-*])\s+(?:%s:\s)?)\s*" % PARTS, "", x)
            x = re.sub(r"[*_`\\]", "", x)
            if part and part.group(1) == "Note":
                notebag.update(toks(x))
            # A date written "October 5, 2026" is one phrase: its comma does not cut it.
            x = re.sub(r"\b(%s)[a-z]*\.? (\d{1,2}), (\d{4})\b" % "|".join(m[:3].capitalize() for m in MONTHS), r"\2 \1 \3", x)
            for phrase in re.split(r"(?<=[.!?;:,])\s+|\s·\s", x):
                st = toks(phrase)
                if not st:
                    continue
                # The first place holding the part that is not yet marked.
                rh = 0
                while True:
                    rh = find_run(st, rtoks, rh)
                    if rh < 0 or not all(i in rcov for i in range(rh, rh + len(st))):
                        break
                    rh += 1
                if rh >= 0 and opening and not isprof and rh + len(st) > top_n:
                    rh = -1
                if rh >= 0:
                    rcov.update(range(rh, rh + len(st)))
        extra, run_ = [], []
        for i, w in enumerate(rtoks + [None]):
            if w is not None and i not in rcov:
                run_.append(w)
            elif run_:
                extra.append(" ".join(run_)[:80])
                run_ = []
        need(not extra, "reader text on the page that the source does not hold: " + " | ".join(extra[:5]))
        # The page's own parts hold only their own kind of words: no sentence can hide in them.
        nopop = re.sub(r'(?is)<section\b[^>]*id="[^"]*--stories"[^>]*>.*?</section>|<table\b.*?</table>', " ", drop(pg, "pop"))
        plainw = lambda h: toks(re.sub(r"<[^>]+>", " ", h))
        nums = lambda w: w.isdigit() or w in [m[:3] for m in MONTHS]
        sneak = []
        for h in inner(nopop, "meta"):
            sneak += [w for w in plainw(drop(h, "sn")) if not (nums(w) or w in srcbag or w in ("talk", "implement", "high", "moderate", "low", "threat"))]
        for h in inner(nopop, "v3w"):
            sneak += [w for w in plainw(h) if w not in ("talk", "implement")]
        for h in inner(nopop, "src") + re.findall(r"(?is)<details\b.*?</details>", nopop):
            sneak += [w for w in plainw(h) if not (nums(w) or w in srcbag or w in notebag or w in ("read", "dated", "details"))]
        for h in re.findall(r'(?is)<article\b.*?</article>', nopop):
            for e in inner(h, "eyebrow"):
                sneak += [w for w in plainw(e) if w not in ("sales", "point", "content", "angle", "product", "signal", "our", "reading")]
        if isprof:
            fbag = set(toks(" ".join(v for _, v in fields))) | {"yes", "no", "why", "direct", "adjacent", "partners", "and", "influencers", "emerging", "niche", "alternatives"}
            for h in re.findall(r"(?is)<dd\b.*?</dd>", nopop):
                sneak += [w for w in plainw(h) if not (nums(w) or w in fbag)]
        need(not sneak, "words in the page's own parts (meta, source, details, labels, facts) that the source does not hold: " + " ".join(sneak[:12]))
    # Shape: every table row, in order, compared as plain words, on every output.
    def words(s):
        s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
        return " ".join(re.sub(r"[|*]", " ", s.replace("`", "")).split())
    rows = lambda x: [words(l) for l in x.splitlines() if l.strip().startswith("|") and not re.fullmatch(r"[\s|:-]+", l)]
    if kit:
        # A kit table draws the Talk and Implement marks as icons with their word, and a threat as a dot: each table's
        # body rows are compared cell by cell, in order, Talk and Implement emoji left out and a dot read as its emoji.
        # When the page joins cells (L5 puts the date or name and the text in one cell), the row is compared as one run.
        # A header row is the stored one or the kit's own (templates/page-kit/snippets.html). A stored table the page
        # draws as items instead (the flash strategy brief, design-system.md reuse map) is one item per row: the first
        # cell is its title and the item holds the row's cells and nothing else, in order.
        unmark = lambda x: re.sub(r"\s+([,.;:])", r"\1", " ".join(re.sub(r"(?:🗣|🔧)\ufe0f?\s*", "", x).replace("\ufe0f", "").split()))
        # The only kit header a stored table can be drawn under is the claims table's (L5, class clm); its right column
        # is Talk or Implement. The other kit tables (L1, L3, L4) draw no stored table that parity compares.
        L5TH = ["what they say", "talk or implement"]
        def tables(x):
            out, cur, hd = [], [], None
            lines = x.splitlines() + [""]
            for n, l in enumerate(lines):
                if l.strip().startswith("|"):
                    if re.fullmatch(r"\s*\|[\s|:-]+", l):
                        continue
                    if n + 1 < len(lines) and re.fullmatch(r"\s*\|[\s|:-]+", lines[n + 1]):
                        hd = l
                    else:
                        cur.append(l)
                elif cur or hd:
                    out.append((hd, cur))
                    cur, hd = [], None
            return out
        scells = lambda l: [unmark(words(c)) for c in l.strip().strip("|").split("|")]
        dots = lambda h: re.sub(r'<i\b[^>]*class="dot (h|m|l)"[^>]*>\s*</i>', lambda m: {"h": "🔴", "m": "🟡", "l": "⚪"}[m.group(1)], h)
        pcells = lambda tr, tag="td": [unmark(words(html.unescape(re.sub(r"<[^>]+>", " ", dots(c))))) for c in re.findall(r"(?is)<t[dh]\b[^>]*>(.*?)</t[dh]>", tr)]
        stabs = tables(undrawn(t) if profile else t)
        ptabs = []
        for tb in re.findall(r"(?is)<table\b.*?</table>", raw):
            th = re.search(r"(?is)<thead\b.*?</thead>", tb)
            body_ = re.sub(r"(?is)<thead\b.*?</thead>", "", tb)
            clm_ = bool(re.match(r'(?is)<table\b[^>]*class="[^"]*\bclm\b', tb))
            ptabs.append((pcells(th.group(0)) if th else None, [c for c in (pcells(tr) for tr in re.findall(r"(?is)<tr\b.*?</tr>", body_)) if any(c)], clm_))
        arts = []
        for art in re.findall(r"(?is)<article\b.*?</article>", re.sub(r"(?is)<button\b.*?</button>", "", raw)):
            ti_ = re.search(r"(?is)<h[3-6]\b[^>]*>(.*?)</h[3-6]>", art)
            arts.append((unmark(words(html.unescape(re.sub(r"<[^>]+>", " ", ti_.group(1))))) if ti_ else "", unmark(words(html.unescape(re.sub(r"<[^>]+>", " ", art))))))
        def same_row(sc, pc, clm=False):
            # Equal cells; or, in a claims table (L5), its one join: the date or name and the text in the first cell.
            if len(sc) == len(pc):
                return sc == pc
            if not clm:
                return False
            d = len(sc) - len(pc)
            return d > 0 and bool(pc) and pc[0] == " ".join(x for x in sc[:d + 1] if x) and pc[1:] == sc[d + 1:]
        k, ai = 0, 0
        for hd, st in stabs:
            srows = [scells(l) for l in st]
            if k < len(ptabs) and len(ptabs[k][1]) == len(srows) and all(same_row(a_, b_, ptabs[k][2]) for a_, b_ in zip(srows, ptabs[k][1])):
                ph, prow, clm_ = ptabs[k]
                width = len(prow[0]) if prow else len(scells(hd) if hd else [])
                kit5 = clm_ and ph is not None and [c.lower() for c in ph] == L5TH and bool(prow) and all(r_ and r_[-1] in ("Talk", "Implement") for r_ in prow)
                need((hd is None and ph is None) or (ph is not None and len(ph) == width and ((hd is not None and scells(hd) == ph) or kit5)),
                     "table header differs between source and rendered: %s" % " | ".join(ph or ["none"])[:80])
                k += 1
                continue
            # Drawn as items: one item per row, titled by its first cell, holding the row and nothing else.
            need(bool(srows), "table rows differ between source and rendered: a stored table missing from the page: %s" % (hd or "")[:60])
            for sc in srows:
                f = next((n for n in range(ai, len(arts)) if arts[n][0] == sc[0]), -1)
                if f < 0 or arts[f][1] != " ".join(c for c in sc if c):
                    need(False, "table rows differ between source and rendered: %s" % " | ".join(sc)[:60])
                    break
                ai = f + 1
        need(k == len(ptabs), "table rows differ between source and rendered: a table on the page that the source does not hold, or whose rows were dropped or changed")
    else:
        need(rows(t) == rows(r), "table rows differ between source and rendered")
    if kit and not profile:
        # Every source link of the stored edition opens the same address on the page, in order (a competitor name's link
        # to its profile is the page's own).
        # Every address counts, whatever its form (an anchor on the page itself or a placeholder aside), and the page is
        # read as drawn, before any block is read back.
        elinks = lambda x: re.findall(r'\]\(([^)\s#\[][^)\s]*)\)', x)
        pg = re.sub(r"(?is)<(script|style)\b.*?</\1>", "", view_page)
        plinks = [h for h in re.findall(r'(?is)<a\b(?![^>]*class="cn")[^>]*\bhref\s*=\s*["\']?([^"\'\s>]+)', pg) if not h.startswith(("#", "["))]
        sl = elinks(kit_src)
        if sl != plinks:
            at = next((i for i in range(min(len(sl), len(plinks))) if sl[i] != plinks[i]), min(len(sl), len(plinks)))
            need(False, "link targets differ between source and rendered, at link %d: source %s, page %s" % (at + 1, sl[at] if at < len(sl) else "none", plinks[at] if at < len(plinks) else "none"))
        # A competitor name links to its profile: one profiles page address, with the competitor's anchor.
        cnl = re.findall(r'<a\b(?=[^>]*class="cn")[^>]*href="([^"]*)"', view_page)
        bases = {h.split("#")[0] for h in cnl if "#" in h}
        # And to its own anchor: the anchor is the name, lower case, words joined by hyphens.
        slug = lambda x: re.sub(r"[^a-z0-9]+", "-", x.lower()).strip("-")
        for h_, nm_ in re.findall(r'(?is)<a\b(?=[^>]*class="cn")[^>]*href="[^"#]*#([^"]*)"[^>]*>(.*?)</a>', view_page):
            need(h_ == slug(txt(nm_)), "the name '%s' links to the anchor #%s, not its own (#%s)" % (txt(nm_), h_, slug(txt(nm_))))
        own = lambda b: b in ("", "[profiles page address]", "[stories page address]") or b.startswith("https://claude.ai/")
        need(all("#" in h and h.split("#", 1)[1] for h in cnl) and len(bases) <= 2 and all(own(b) for b in bases), "a competitor or story name links somewhere other than one profiles or stories page anchor: %s" % " | ".join(sorted(set(h for h in cnl if "#" not in h)) or sorted(bases))[:120])
    if profile:
        # And the Open questions block.
        need(("Open questions" in t) == ("Open questions" in r), "Open questions present on one side only")
        links = lambda x: re.findall(r'\]\(([^)\s#\[][^)\s]*)\)|<a\b[^>]*\bhref\s*=\s*["\']?([^"\'\s>#\[][^"\'\s>]*)', x)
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
                    # Threat score is a select drawn as its marker, level and number ("🔴 High 4"): the number is the
                    # stored score, the level must be the score's own, and the marker the level's own (🔴 High,
                    # 🟡 Moderate, ⚪ Low), as Theme Watch requires.
                    ts_ = re.fullmatch(r"(\W*?)\s*(High|Moderate|Low)\s+([1-5])", str(got).strip()) if k == "threat_score" else None
                    if ts_:
                        need(ts_.group(3) == bare(v) and ts_.group(2) == {"1": "Low", "2": "Low", "3": "Moderate", "4": "High", "5": "High"}[ts_.group(3)], f"Notion property {names[k]} differs from the profile field {k}: {got!r} vs {v.strip()!r}")
                        need(ts_.group(1).replace("\ufe0f", "").strip() == {"High": "🔴", "Moderate": "🟡", "Low": "⚪"}[ts_.group(2)], f"Notion property {names[k]} '{got}' must show the marker {({'High': '🔴', 'Moderate': '🟡', 'Low': '⚪'})[ts_.group(2)]} for {ts_.group(2)}")
                        continue
                    need(bare(v) == bare(got), f"Notion property {names[k]} differs from the profile field {k}: {got!r} vs {v.strip()!r}")
        if header:
            hw = words(html.unescape(re.sub(r"<[^>]+>", " ", header)) + " " + " ".join(re.findall(r'href="([^"]+)"', header)))
            if kit:
                # The page writes a date as 30 Nov 2026 and the group by its name (Why direct): read both back.
                MON = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
                hw += " " + " ".join("%s-%02d-%02d" % (y, MON.index(mo) + 1, int(d)) for d, mo, y in re.findall(r"\b(\d{1,2}) (%s)[a-z]* (\d{4})\b" % "|".join(MON), hw))
                GROUPS = {"direct": "1 · Direct", "adjacent": "2 · Adjacent", "partners and influencers": "3 · Partners and influencers", "emerging and niche": "4 · Emerging and niche", "alternatives": "5 · Alternatives"}
                hw += " " + " ".join(GROUPS[g] for g in GROUPS if re.search(r"\bWhy " + g + r"\b", hw))
            fdh = dict(fields)
            # A store may write a marker before a value's word ("🟡 Moderate 3", "🔧 Implement"): the value is read by its word.
            unemo = lambda x: " ".join(re.sub(r"[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200D]", " ", x).split())
            if kit:
                # The header's meta line draws Talk or Implement and the threat score: compared exactly, not as words.
                hm = re.search(r"\b(High|Moderate|Low) (\d)/5", hw)
                ht = re.search(r"\b(Talk|Implement)\b", hw)
                ts = unemo(words(fdh.get("threat_score", "").strip().strip('"')))
                if ts:
                    # The score is its number, written alone or after its level word ("Moderate 3", "Moderate 3/5").
                    tsm = re.fullmatch(r"(?:(High|Moderate|Low)\s+)?([1-5])(?:/5)?", ts)
                    lvl = tsm and ("High" if tsm.group(2) in ("4", "5") else "Moderate" if tsm.group(2) == "3" else "Low")
                    need(tsm and (not tsm.group(1) or tsm.group(1) == lvl) and hm and hm.group(2) == tsm.group(2) and hm.group(1) == lvl, f"threat score differs in the page header: {fdh['threat_score']}")
                elif "threat_score" in fdh:
                    need(not hm, "the page header shows a threat the profile does not store")
                if unemo(words(fdh.get("talk_implement", "").strip().strip('"'))):
                    need(ht and ht.group(1) == unemo(words(fdh["talk_implement"].strip().strip('"'))), f"Talk/Implement differs in the page header: {fdh['talk_implement']}")
                elif "talk_implement" in fdh:
                    need(not ht, "the page header shows Talk or Implement the profile does not store")
            for k, v in fields:
                if kit and k in ("threat_score", "talk_implement"):
                    continue
                v = words(v.strip().strip('"').replace('\\"', '"'))  # a quote escaped inside a quoted value is a plain quote
                need(not v or re.search(r"(?<!\w)" + re.escape(v) + r"(?!\w)", hw) or (kit and unemo(v) and re.search(r"(?<!\w)" + re.escape(unemo(v)) + r"(?!\w)", unemo(hw))), f"field {k} missing from the page header: {v}")
if a.mode == "payload" and a.whats_for_us == "on":
    need(re.search(r"🌟 What's for us", t), "the What's for us line is on in configuration.md, but the page has none")
    need(teams, "the What's for us line is on: pass --teams with the team names from the about-us file")
for s in re.findall(r"🌟 What's for us:?\s*(.+)", t):
    m = re.search(r"\(([^)]+)\), because", s)
    need(m and (not teams or m.group(1) in teams), f"What's for us line needs 'Action (Team), because proof' with a team from the list: {s[:60]}")
print("PASS" if not err else "FAIL\n- " + "\n- ".join(err))
for n_ in notes:
    print(n_)
sys.exit(1 if err else 0)
```

Command, sheet: `python3 digest_check.py sheet sheet.txt --record runs/[date]-weekly-[N].md --list competitor-list.md`
Command, record: `python3 digest_check.py record runs/[date]-weekly-[N].md`, in the write pass before the result message, and before the empty-week message with `--list competitor-list.md`. PASS means every write plan line in the Log has its result and the closing count matches. Command, scans before scoring (Step 5.1): `python3 digest_check.py record runs/[date]-weekly-[N].md --list competitor-list.md --scans-only`. PASS means every listed competitor has a Scan line that names its own website or page and what was found.
Command, page: `python3 digest_check.py payload page.md --teams "[team names]" --whats-for-us [on or off, the What's for us line setting in configuration.md] --sections "[section heading]|[section heading]"`. The section headings come from `digest-template-structure.md`, with the lead heading as written on the page (Two things or One thing to remember in a thin week), or from `flash-report-template.md` for a Flash Report.
Command, parity, after publishing to a read layer: `python3 digest_check.py parity page.md --rendered published.html` (or the markdown the read layer returns). PASS means the same section headings (bold ignored, since bold is formatting), in the same order, the same scores, in the same order, and the same callouts (✏️, 🚩, ✅, 💚, ⚠️ and What's for us), in the same order, as the source. A line holding a middle dot (a legend or a source line) is compared as the reader sees it: a link as its text, a chip without its backticks. On a Markdown render, that line's link targets are compared too, in order. It compares every table row, on every output, and on a Claude page every source link target in order. For a competitor profile (a source opening with frontmatter) it also compares Open questions, the link targets, and, on a Claude page, every field against the page header. On Notion, `--fields` takes the page's properties as returned and checks them against the profile's fields. A File export's frontmatter is checked against the source's. A profile whose fields cannot be checked this way fails. On a Claude Artifact, `--view` names the view to check: the competitor on the profiles page, or the new edition's view key on an output's page. When a profile's latest-signal fields differ from its newest Signal history row, it prints a `TO FIX` line and does not fail: they are derived fields, the page draws them as stored, and the next run that changes the profile rewrites them. On a profile, Signal history and the Working record are skipped on both sides, their headings, rows, links and callouts: they are kept for the system, and Notion folds them into one closed toggle. On a Claude page built from the page kit, parity first reads each component back into its stored form: a section eyebrow as the section title, a drawn mark as its words, the claims table as claims, the flash What users actually say quote as its stored lines, the monthly Stories that built table as its stored lines (the count of competitors must match the names in its tooltip, and no date under a story name), Who owns whom rows as their stored lines, Theme Watch items and grey lines as the stored Theme Watch table (nothing else may sit in an item), and a Bets reading's meta line as its Evidence and Distance tags, then compares. On Notion (the page body as the API returns it) and in a Claude doc (exported as Markdown), told from the render itself, parity reads the same five blocks back from their drawn form in `read-layer-adapters.md` into their stored lines and compares them line by line, word by word, so a dropped or changed row, quote, score, tag or source link fails. It reads the page as Notion and a Claude doc really return it (Notion's bold tags, grey lines split around links, escaped brackets, chips and pipe tables; the doc's own title and byline, which are left out, quote lines without a marker, and each callout as a one-cell table), reads a profile's items (bold title, meta line, source line, Verdict line), its positioning quote and its Where we win and Do not fight here callouts back into their stored parts (a Dated part is not drawn), then compares every word of the page with the source, in order (numbers with their %, €, $, £, plus and minus signs, and letters with their accents), and the link targets, so a missing or changed line, callout or tag fails. A Notion Threat score select such as `🔴 High 4` is read as the stored score 4, and its level and marker must be the score's own (🔴 High, 🟡 Moderate, ⚪ Low). On a Claude page it also requires every title, sentence, callout line and source line of the source on the page, in order, as words; a source line's words may have tooltip words between them. Left out: the opening line's date span, the legend and the stamp, which the page redraws, tables (compared as rows), a profile's mark parts (compared above) and a point's Dated part; story names are compared as their own list. A source line must sit between the text it follows and the next text. Every word a reader sees in the page's text, titles and callouts must also come from the source, so a sentence or item the page adds fails. The page's own parts may hold only their kind of words: a meta line only the marks, a source line or Details only the source's origin, certainty, names and dates, a facts line only the profile's fields; section subtitles and the page's labels are fixed by the page kit and not compared. It compares the certainty words in order, and on a profile each point's origin and certainty, the Reality check verdict, and the header's Talk or Implement and threat score exactly. On a Claude page it also reads every word a reader can see outside the stored text (`docs/design-system.md`, R6): text hidden, commented out or inside a drawing fails; the title must be the stored title, the date line the run's date, the covers line the stored window; each tooltip holds only the kit's definition of its word, one date note with its own stored source line's dates and words, or a story's names, and no element carries a browser tooltip (title) or alt text; a view holds no style or script, and an inline style may only set spacing (never negative) or the link line; the key holds the kit's wording; the side rail holds only its title, the key and links that name their pick or section and open it; the footer holds only who ran it and the credit line; and every Read date, written "Read 10 Sep 2026", is the run's date on an edition, the point's stored Read on a profile.

---

*v68*
