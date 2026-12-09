# Operating Rules

*The canonical rulebook for how the competitive intelligence system operates: who decides at the gate, how the five skills chain, how lost-deal data is pulled, how every finding reaches the profile, and when a run has enough to reach the gate. Read with `analysis-rules.md` before every digest, every reality check, every profile setup and every competitive mission.*

*This file owns operations. It does not own how a signal is judged: group criteria, the research schema, scoring, OKR tags and the employee list live in `analysis-rules.md`, §1 to §5. Numbering continues from that file, so every section number is unique across the two. Like `analysis-rules.md`, it holds no content about the company itself; see the ownership rule in `docs/design-principles.md`.*

---

## 6. Editorial gate, human vs AI role

**Claude owns:** all research (both layers), Axis 1 and Axis 2 scoring, signal classification, flag proposals, "So what for us" drafts, key learning/3-things candidates with reasoning, monthly reality check execution, lost deal table pull, market lens drafting, Slack post draft, contextual closing line options.

**The human owns:** final selection of top 3 (digest) or top 3 key learnings (monthly review), full editorial authority, no constraint. Adjusting scores when internal context changes the picture. Escalation decisions between groups. Employee list revalidation. Adoption of any market theme into the theme watch list. Any claim requiring first-hand sales/CS/product knowledge. Picking or rewriting the Slack closing line.

**The principle:** Claude scores on market signals. The human corrects based on internal reality. The gate is a context injection step, not a validation step.

**The gate is a stop, not a checkpoint.** Claude does not write the digest page, the monthly review, or any Slack post until the human has confirmed the selection. This holds in every permission mode, including auto, and holds even if the request says to just run it. If a run ends with nothing written, that is a correct outcome. The order is fixed: research and scoring, stop for the human, write the data and publish to the read layer, then Slack options.

**One exemption, §9 profile updates.** Competitor Profiles entries are written through the §9 write plan at the end of the research pass, independently of the gate. Those are a record of what was found, not an editorial choice. Everything else waits.

**A skill changes configuration only on the operator's word.** A skill may search for a workspace value and ask for confirmation. It writes `configuration.md` only after the operator confirms the change in chat, and quotes the changed lines in the message, in a code block, so a configuration change is never silent. A file card alone does not show a change.

---

## 7. Workflow architecture, five skills

**Weekly digest**, Layer 1 only, enriched by the latest reality check's findings as context (not restated in full, referenced and acted on). Reads: latest monthly review + previous digest's follow-up tracker. Every finding shown with both Axis 1 (talk/implement) and Axis 2 (threat) visible. Outputs: digest page, 3 Slack options, tracker entry.

**Monthly reality check**, a job with two outputs, not a single document. It is Layer 2 research run monthly. It reads the previous cycle's competitor profiles and the CRM lost deal data. It applies the recency filter (`analysis-rules.md` §2.1) and source honesty tags (`analysis-rules.md` §2.2) to everything it finds. It feeds two separate consumers:

1. **Competitor Profiles database**, every profile's evidence tables, positioning block, signal history and changelog get updated through the §9 write plan at the end of the research pass (per §9, the always-true rule). This is the detailed, permanent record.

   **All-group refresh.** The monthly reality check refreshes the Layer 2 section on every competitor profile, all groups, not just group 1. Group 1 keeps its full treatment on top. The other groups get, at minimum, a re-scan of their Layer 2 section against the source types in `evidence-registry.md` with the recency filter, and a light glance at their orientation section.

2. **The monthly review**, one page per month holding the three things and the key learnings, the market lens and the working record in a toggle. Summarises rather than repeats: what each competitor says vs what we can verify, what moved in the category, and where the opportunity sits. Audience: Product, Sales, C-level. Structure: `monthly-review-template.md`. Voice: `language-guidelines.md` Part 3.

   *This replaces the previous pair of sibling pages, a review and a working record, which carried the same month and date and were indistinguishable from outside. The review is distributed to Slack like the digest, because a monthly document with no distribution does not get read.*

**Competitor profile setup**, once per new competitor. Scans both layers, fetches help center, records source addresses in the Evidence Registry database, proposes employee list candidates. Also triggered by any prospect-named company we do not track, per `analysis-rules.md` §1.

**Competitive mission**, open-scope ad hoc research. If the request is vague, ask for scope clarification before researching. If comparative analysis against us is requested without our own side available, flag the gap and ask whether to proceed without it or wait, never guess.

**Dependency chain:**
```
Profile setup → Reality check (job) → Competitor Profiles database (updated via the §9 write plan at end of pass)
                                    → Monthly review (three things and key learnings + market lens + working record)
                                         ↓
                                    Weekly digest (reads the monthly review as enrichment)
```

---

## 8. Lost deal data

**Field names and connection status are workspace-specific, read them from `configuration.md`, never hardcode them here.** This section defines the method, not the exact endpoint names.

**Approach:** pull from the structured lost-reason field first, competitor-relevant values name a competitor as the reason, for example "Lost to competitor: product" or "Lost to competitor: price" (illustrative; your CRM uses its own values). Cross-check against the free-text reason field for competitor name extraction the structured field misses.

**Unattributed losses are not discarded.** A loss that names no vendor still names a want. Those records are read as buyer behaviour and feed the market lens (`analysis-rules.md` §2.6) rather than the lost-deal table.

**Meetings/calls cross-check:** query both meetings and calls objects, filtered by creation date within the period. Sum both objects, activity-type data is often sparse on meetings alone. Dedup any scheduling-tool pairs by datetime and title so the same booking doesn't count twice.

**Period:** the monthly review window set in `configuration.md` Settings, or a quarter if cadence moves to quarterly. For a monthly cadence: the previous calendar month by default, or the 30 days that end the day before the research pass when set to rolling.

**Table format:** one row, competitor names as columns with counts, zero entries excluded, Unknown column always present.

**The deals-lost line is conditional.** It appears on a profile only when a lost-deal source is connected. Without one, the line is omitted and the rest of the profile is unchanged.

**If no lost-deal source is connected, or the fields in `configuration.md` aren't set:** run the reality check without this section and say so explicitly in the output. Never fail the whole reality check over a missing lost-deal pull.

---

## 9. The always-true rule

**Every discovery reaches the Competitor Profiles collection in the same session it is found, through a write plan, not at the next scheduled reality check.**

This applies regardless of which skill surfaced the finding: weekly digest, monthly reality check, a competitive mission, or an ad hoc lost-deal pull. If something new is learned about a competitor, the profile is the single source of truth and must reflect it the same session it was found.

**The write plan.** Each finding becomes one line in a plan: the profile, the section, the new text, its origin and certainty tags, and its event date. The plan runs at the end of the research pass, without a gate. Each line is verified before it runs. A line that fails verification leaves the plan, and the profile stays as it was. A line that cannot run, for a blocked permission or a lost connection, is reported with what landed and what did not, and every other line still runs. One blocked write never holds the rest.

**Old names after an update.** An update can rename a field, its values or a view (`docs/data-contract.md`, Renamed fields). Runs read an old name as the new one, so nothing breaks. A run with a gate that finds an old name in the data folder or on a read layer offers to rename it in place. It asks once, after the core job: on the weekly digest as one row of the improvements message after the result, on the monthly check as a row of the improvement matrix after the gate. The question names what would change, in plain words, with counts, and stays one short question, worded as in the skill. The run reads the fields of every profile to count them, never a sample. The rename lines stay out of the write plan until the operator answers:
- **Yes:** the rename lines run in the write pass, before any profile is republished. Each field label, value, heading and view name takes its new name. In the competitor list, only the group headings and group titles change. Every other line stays as written. Each tag takes the colour its read layer gives it (`templates/read-layer-adapters.md`, Profile fields). Each line is read back, and a line that fails is reported without holding the rest.
- **No:** nothing changes. The answer is one dated line under Your answers in `configuration.md` (`docs/data-contract.md`, Run memory), and later runs read it and do not ask again. The data check still names each old name with its fix.

Until the rename runs, after a no or before the answer, a run writes each field, value and list heading in the form the store already uses, so a group never splits into an old and a new tag. A new placement in a store that holds Tier 2 · Adjacent is written as Tier 2 · Adjacent.

This is the only case where a run renames something the operator set, and only on the operator's yes.

In practice, each line covers:
- Update the Changelog block at the top with what changed and when
- Update the relevant evidence table row rather than only adding a new signal history line
- Update the positioning block if the descriptor or boilerplate moved
- Update Strategic Relevance (both axes) if the new evidence changes the picture
- Update Last Updated
- Apply recency filter and source honesty tags to any new evidence added

Why this matters: dated findings that live only in a digest or a mission page go stale and get lost. The profile is the only place guaranteed to be read every time, by the next digest, by sales, by the next reality check. If it isn't updated there, it effectively didn't happen.

---

## 10. Sufficiency

*What a run needs before its output can reach the human gate, and how the system checks it. Read at the end of setup, and again before every gate. Applies to ci-system-setup, weekly-digest, monthly-reality-check and competitor-profile-setup. Competitive mission keeps its own three-findings rule in its skill.*

*This section owns the conditions, their pass tests, the diagnosis order, and the input map that ranks every setup input by criticality. It does not own scoring, which stays in `analysis-rules.md` §3, the recency window, which stays in `analysis-rules.md` §2.1, or cadence, which lives in `configuration.md`. The setup inputs themselves are collected by ci-system-setup.*

### 10.1 The conditions

*A condition is something the system can check by itself. Whether a judgment is right is never checked here. That stays with the human at the gate.*

**1. Search.** The run knows what to scan and where.
- At setup, the digest passes when: at least 3 watch topics each state why, what to scan for, and a noise floor, the activity level below which the topic's movement is not treated as a signal; where each topic moves and how often it moves are good practice, shown as a fix when missing and never counted against the setup test; the competitor list holds at least 8 competitors, at least 3 of them direct (`analysis-rules.md` §1.1 and §1.3), each direct one with a name plus a unique identifier, such as a domain, wherever the name could be mistaken for another; every name the operator gave counts toward the 8, whatever its group, alternatives buyers already use included, and more than 8 are all kept; a competitor not yet placed in a group is placed at the close of the first digest; companies in your space found by search do not count; at least 3 theme watches are named, each passing the test in `analysis-rules.md` §3 (they feed Weight, condition 3, but are checked here because a first digest with fewer orders its candidates less well); and every group 1 company has at least one source in the Evidence Registry.
- **The setup test labels quality, it never blocks.** A first digest run before the setup test passes is run when the operator asks, labelled low quality on its sheet: the health line reads Thin or Weak with the count of conditions not met, and each one is listed once, as a row of the improvements message after the result. The Evidence Registry is empty on every fresh setup and fills as profiles are set up, so on a first digest it is a known thin input and never counted in the health line. Setup's first digest offer names the same conditions as this line.
- At setup, the profile passes when: the company has a name plus a unique identifier.
- Before the gate, the run also passes search execution: every group 1 company and every topic returned at least one result about it, of any date; every query used the identifier; and every group 1 company has a live path, meaning a **fetchable** registry source with at least one item in the last 90 days whose **event date is read on the item itself**: its dateline, publication date or the date in its text. A date taken from a search result, an aggregator listing or a page header is a detection date, not an event date, and does not carry the live path (§10.5, rule 4). A source that cannot be retrieved, because it is robots-blocked or repeatedly errors, does not carry a live path on its own, and a row that records an absence carries none at all.

**2. Fill the gate.** The human has a real choice.
- Digest passes when: at least 4 candidates survive the recency gate (`analysis-rules.md` §2.1).
- Profile passes when: both research layers (`analysis-rules.md` §2) were searched, so a claim can be compared with what shipped.

**3. Weight.** Candidates can be ordered by importance.
- Both pass when: every threat score (`analysis-rules.md` §3) names its anchor. An anchor is a theme watch, a value driver, a documented buyer friction, a row of the regulation coverage table, or a scoring trigger in `watch-list.md`. A score with no named anchor counts as unweighted. A finding no trigger matched (`analysis-rules.md` §3, step 5) is left out of this check: its score of 1 is the rule's own answer, not a missing anchor.
- Profile also needs: a group placed on an evidence limb (`analysis-rules.md` §1), or marked provisional on a stand-in.
- An anchor proposed by Claude and adopted without evidence still counts, but the candidate says so.

**4. Trend, monthly reality check only.** A time comparison rests on enough history.
- Passes when enough reality-check cycles exist to show direction honestly. When they do not, present current state rather than direction of travel, and state how many cycles exist. If a baseline is needed, run a dedicated fresh search against the `watch-list.md` topics, topic by topic, flagged as a separate step, never compressed into the same session.
- This condition is checked only by the monthly reality check. It does not apply at setup, in the digest, or in a profile setup.

### 10.2 Diagnosing a failure

A failed condition is traced to its cause before it is reported, in this order:

1. **Setup.** An input feeding the condition is missing or fails its test in the map below. Reported as a finding about the setup, naming the input.
2. **Search execution.** Inputs pass, but the execution test fails: a company or topic returned nothing about it, a query skipped the identifier, or a group 1 company has no live path. Reported as a finding about the run, naming the company or topic.
3. **Market.** Inputs and execution both pass, and Fill the gate still fails. Only then is the window reported as quiet.

**A search execution failure is fixed before it is reported.** In the weekly digest, no pick list is shown before the search is complete: a search that stopped early is resumed, and each failure traced to search execution gets one targeted second search before the gate (`weekly-digest`, Step 5.1). Only what it does not close is reported, and a gap it closed is never mentioned. A group 1 company whose sources opened but still show no dated item in the last 90 days after it has no live path: a setup gap in the Evidence Registry, not a search failure. A setup failure cannot be fixed by searching and goes to the improvements message after the result. A quiet market is not a failure to fix.

**A repeated quiet market is a cadence or scope question.** Each weekly digest's run record notes, once per window, whether Fill the gate failed on market grounds (its Quiet market line, `docs/data-contract.md`, Run memory). The monthly review is not counted. When it did in as many digests in a row as `configuration.md` sets (Quiet digests before a proposal: 2 by default, or 1), this run included, the run proposes one change. The proposal names the failed condition and the input it rests on, with this run's numbers, such as only 2 candidates passed the window and 2 of your 3 direct competitors published nothing. It offers a slower rhythm, set in `configuration.md`, a wider watch, naming the one input to add (a source for a topic, or more competitors), or no change. The health line still shows on every such digest; the proposal is shown with it, never in its place. A digest below the setup test is a setup failure, never a quiet market. A digest that failed on setup or search execution does not count toward the row, and does not break it. After any answer, the count starts again: every answer is one dated Quiet market line under Your answers in `configuration.md`, from which the count restarts, and a slower rhythm or a wider watch is also written where it belongs. The human decides.

### 10.3 Input map

| Input | Owned by | Profile | Digest | Condition fed | Rank | Passes when |
|---|---|---|---|---|---|---|
| Direct competitors, with unique identifiers | competitor-list, Competitor Profiles | | ✓ | Search | Critical | At least 3, each placed on deal evidence the operator gave or on the operator's own call (`analysis-rules.md` §1.3), each with a domain or qualifier where the name is ambiguous; at least 8 competitors in all |
| Evidence Registry sources | Evidence Registry | | ✓ | Search | Critical | At least one source per group 1 company, with an address, and at least one of them fetchable and carrying a dated item in the last 90 days |
| Watch topics, with what to scan for | watch-list | | ✓ | Search, Fill | Critical | At least 3, each with why, what to scan for and a noise floor; where it moves and how often it moves are good practice. After setup, the topic log checks each topic against its results (weekly digest, Step 3) |
| Theme watches | about-us | ✓ | ✓ | Weight | Critical | At least 3, each passing the theme-watch test in `analysis-rules.md` §3 |
| Competitor name and identifier | profile request | ✓ | | Search | Critical | Name plus domain or qualifier |
| Regulation coverage | about-us | ✓ | ✓ | Weight | Important; not asked at setup. When a regulation finding's score depends on our own coverage and the status is missing, the digest asks for it after the result, as one row of its improvements message | Each tracked regulation marked covered, partial, not covered or monitor |
| Category, and what we are not | about-us | ✓ | ✓ | Weight | Important | Category named, and at least one thing the company is not |
| Value drivers | about-us | ✓ | ✓ | Weight | Important | Each names a buyer outcome, not a feature |
| Buyer frictions | about-us | ✓ | ✓ | Weight | Important | Each role has at least one evidenced friction |
| How the company came up, deal evidence | profile intake | ✓ | | Weight (group limb) | Important | The occasion is named with a date or a deal |
| Watched competitors, groups 2 to 4, and group 5 | competitor-list | | ✓ | Fill | Important | Each name came from the operator and has a one-line group rationale, or is held as to sort, offered for placing at the close of the first digest and once more after; no name came from search |
| Product direction and non-goals | about-us | ✓ | | Weight (bets distance) | Important | At least one direction and one non-goal |
| ICP archetypes | about-us | ✓ | ✓ | Weight | Important | Each segment has a stated need |
| Priorities or OKRs | about-us | | ✓ | none, sharpens tagging | Refinement | Current cycle, tied to competitive positioning |
| Loss patterns | about-us | ✓ | ✓ | none, sharpens scoring | Refinement | Drawn from deal data, not assumption |
| Material already held on a competitor | profile intake | ✓ | | none, speeds research | Refinement | At least one source dropped, with its usage limit |
| Tone, positioning vocabulary, reader groups | voice (tone and word rules), about-us (positioning terms, reader groups) | | ✓ | none, write phase only | Refinement | Register stated or read from the company's own material, with one sentence kept close to their words |

**Critical:** without it, a condition fails.
**Important:** conditions pass, but scoring flattens or a section is excluded.
**Refinement:** conditions pass and scoring holds. It only sharpens.

**Rich documents do not make a run searchable.** About Us, the watch list and the groups make candidates weighable. Search depends on knowing where each company publishes, which is the Evidence Registry's job, and the registry matures run by run. A first run on a new setup should expect Search to be its weakest condition. At a profile setup the registry is written, not required: a new competitor has no registry rows yet, so the registry gates the digest, not the first profile.

### 10.4 Rules

**When the check runs.** At the end of setup, against the inputs only: the Search setup tests and the input map. Fill the gate, Weight, Trend and search execution only exist once a run has searched, so they are checked before every gate.

**A skip carries its cost.** Every skipped input is stated with the condition it weakens and the run it affects, from this map. A skip is never shown without that line.

**No padding.** A condition is never met by lowering quality. Candidates that failed recency do not count toward Fill the gate, and a score with no named anchor does not count toward Weight. An Evidence Registry row that records an absence is a finding, not a source, and never counts toward a live path. A source that cannot be fetched does not count toward one either.

### 10.5 Low-communication competitors

*Some competitors publish almost nothing dated. A registry built only from their own site and a static register record carries no live path at all, and the run cannot tell silence from blindness. These rules apply at setup, so a silent competitor is never mistaken for a quiet one.*

1. **Off-site-first.** Where a group 1 has no dated first-party surface, at least one off-site dated surface is registered before Search is declared set: the national job board, a register-announcement feed, a register-data aggregator, or third-party coverage. The surface counts only for items that carry their own event date (rule 4); an aggregator whose only dates are its refreshes does not settle Search.
2. **Fetchability.** A dated source that is robots-blocked or repeatedly errors does not satisfy the live path alone. Every blocked or repeatedly erroring official source is paired with a fetchable mirror, and the mirror is recorded in the registry as the retrieval route.
3. **The job board is a standing source.** Each group 1 carries its national job-board or careers employer page. Hiring is dated when it exists, and the kind of hiring, sales against engineering, is evidence for the AI topic rather than only a vacancy feed.
4. **Provisional detection date.** A date read anywhere but on the item itself is a detection date: a search-result date, an aggregator refresh, a listing, or a page header that prints the day the page was rendered or crawled. News pages can stamp a years-old item with today's date. A detection date is tagged provisional and never carries the live path on its own. It never places a finding in the window either, except where the listing is itself the first public disclosure (`analysis-rules.md` §2.1). It is replaced by the item's own dateline once the item is opened; an opened item with no dateline stays provisional. Weight reads a provisionally dated item as lower-confidence standing evidence, never as a dated signal.
5. **Fallback tagging.** Where no fetchable surface with an item carrying its own event date is reachable, the competitor's result is tagged `🟠 Reported` under the absence bar in `analysis-rules.md` §2.2.1, naming the paths tried, and surfaced as a named finding. Silence is reported, never inferred as quiet.

**An undated index is not an undated company.** Where a newsroom or blog lists items without dates, open each item for its own dateline before deciding in or out of window. The dateline on the item is an event date and is preferred over any detection date. This is not confined to small vendors, the largest names do it too.

*Name collisions are a related but separate problem, owned by the competitor list and its identifiers, not by this section.*

### 10.6 Hypotheses under review

*Every threshold and rank here is a starting design. Each run's test log records which conditions passed or failed, and which cause a failure traced to. Review after five runs.*

- **Thresholds:** 3 watch topics, 8 competitors with at least 3 direct, 3 theme watches, 4 candidates at the gate, a 90-day live path.
- **Competitor sorting moved after the first digest.** In two operator tests, sorting every name into a group at setup was the most tiring step, and names were sorted from memory and changed mid-run. Setup now asks only which are direct, the real threats; every other name, alternatives buyers already use included, counts toward the 8 and is placed at the close of the first digest, with what the run found on each in front of the operator. The 3-adjacent floor leaves the setup test. Open: whether the list loses breadth without it, and whether operators sort after the reward or leave names unplaced.
- **The setup test no longer blocks.** Operators asked to run anyway and were refused, against the nudge-never-block principle. A run below the test is now allowed and labelled low quality. Open: whether a low-quality first digest still earns the operator's trust, and how often a thin digest feeds the thin-weeks loop.
- **Theme watch threshold.** The input map asked for 5 theme watches, and setup never checked it. The first-digest test now asks for at least 3, because an operator new to the method can name three places a competitor could cost them deals and the digest needs an anchor to order its candidates. A target of 5 was tried and dropped: shown as two missing answers, it read to the operator as answers lost. Open: whether a digest weighted on 3 theme watches orders its candidates as well as one on 5. Test runs at 3 check it before the threshold moves.
- **Competitor threshold, changed.** The setup Search test asked for 3 group 1 companies and 8 tracked companies across 3 groups; it now asks for 5 competitors with at least 3 direct. On a real setup, the operator named and placed direct competitors from memory without error, but could not name the long tail, and search could not supply it: search-proposed names were not competitors, and a four-check test could confirm and place named companies but not discover them. The threshold now asks only for what an operator can give with evidence. Open: whether a digest on 5 competitors reads thin against one on a longer list, and whether 3 direct is the right floor for a company with few deals.
- **Competitor threshold, changed again** (its 3-adjacent floor is superseded by the next entry). Five competitors proved too few to watch on a schedule. The setup Search test now asks for 8, aiming for 10, with at least 3 direct and at least 3 adjacent, so the list covers both the head-to-head rivals and the companies that cover part of the job. The operator supplies all of them; setup no longer searches for competitors, which moves to a separate suggestion feature. Open: whether 8 is reachable from memory for a company in a young category.
- **Ranks:** whether each Critical input is truly needed, and whether anything Important should be Critical. Open question: what a 5-minute setup can afford to lose.
- **Hypothesis anchors:** whether an adopted, unevidenced anchor should count toward Weight.
- **Fetchability:** whether an unfetchable dated source should fail the live path outright, as it does now, or count at a discount. Whether a source dated only to the month satisfies a 90-day window at its boundary.
- **Detection dates.** The live path now counts only an event date read on the item (§10.1, §10.5 rule 4), after a run saw news pages stamp items from 2023 to 2025 with the current date. Open: whether a detection date may ever carry the live path alone, for example for a competitor whose only surfaces print no dates at all.

---

## 11. Data access

**Every object is found, read and written through the Data table in `configuration.md`, never by memory and never by a backend's internal ID.** The objects, their keys, their fields and the four operations are defined in `docs/data-contract.md`. This section is how a skill applies them.

**Find.** Read the object's row in the Data table: its backend and its location. With `files`, the location is a path inside the data folder, the folder `competitive-intelligence/` in the operator's Claude project; read it by that path with the project's read tool and check that it exists (a missing topic log is the one exception, see Resolve before research). With `notion`, the location is the exact title in the Notion section; search for it. With `plugin`, the location is a method file shipped in the plugin, read-only. If the data folder, the path or the title does not resolve, stop and name the field in `configuration.md` and the exact value you tried, rather than running thin on a missing resource. When two items share one path, as when a file was uploaded with the same name as one the system wrote, stop and ask the operator which one to keep; never pick one. `configuration.md` lives in the data folder: change it only after the operator confirms the change in chat, and quote the changed lines in the message, in a code block (§1).

**Resolve before research.** At the start of every run, before any research, find every object the run will read or write, not only the first one it needs. Then check each collection's shape against the field names in the contract: a CSV header or a profile's frontmatter that lacks one of them, or a profiles folder holding files that are not one-per-competitor markdown, is misshaped. When the data folder is on disk and `scripts/check-data.py` and `docs/data-contract.md` are installed with the method, run the script on the data folder and `configuration.md` for this check. It prints one line per store, with its record count and any missing field. Do not open the stores it checks. Read a store only for the records the run needs. Check by reading the headers and frontmatter in three cases: the script is not installed, it prints CANNOT CHECK, or it lists a store as BY READING. In a Claude project the script cannot reach the files, so the check is always by reading. A missing data folder or a missing path stops the run, naming the Data table row, the configured value and the resolved path. Stores a run creates on its first write are the exception: a missing topic log, a missing Read layer addresses file and a missing output folder, such as `outputs/monthly/` before the first monthly review, do not stop the run. The run that first writes them creates them. The topic log's Data table row defaults to `topic-log.csv` when an older `configuration.md` has none. A misshaped store stops only the phase that reads or writes it, naming the same three things and the missing fields. A phase that does not use that store carries on. It names the store, its missing fields and the fix where the run reports what it learned. The operator can then fix the store before the phase that needs it. A store that resolves and is well shaped but holds no records does not stop the run: name it in the run's first line, with what it costs per §10, and carry on.

**Read.** Read a data file whole, by its path, never through a knowledge search. A document is its markdown body. A collection in files is one record per CSV row, with a header row naming the fields (a row whose Status or Measurement status is `archived` is a pointer to `archive/`, never a record), except Competitor Profiles, which is one markdown file per competitor: the fields as frontmatter, the sections as the body. Wherever a rule or template says "database property", read "field": a Notion property is a frontmatter field or a CSV column in files.

**Write.** Every change to a collection is a line in the §9 write plan, except the archive move, which waits for the operator's yes at the end of the monthly review (`docs/data-contract.md`, Archive). Append adds a row, or a file for a profile. Update changes one record, found by its key, and leaves every other record and every other field exactly as it was. An output is written as a new dated file in its folder; an existing output file is never overwritten, except by its archive stub (`docs/data-contract.md`, Archive). Write with the project's write tool to the file's path, which replaces the file in place. Setup creates every data file this way: a file uploaded by hand cannot be replaced, so an uploaded file is never used as a data file.

**Verify.** After each write, read the record or the file back and compare it to the plan line before calling it done. After a write that coincided with a connection warning or a timeout, read back before retrying, since a retry can land the same write twice. On the Notion backend or read layer this read-back is mandatory for toggles, callouts, tables and chips, because Notion markdown fails silently.

**Read layer.** Only the operator and the system read the data. Every other reader reads a read layer: a rendered touch point declared in `configuration.md`, one of Claude Doc, Claude Artifact, Notion or a shared file (`docs/data-contract.md`, Read layers). Runs read the data folder, never a read layer: the two hold the same content, one for readers, one for the system. The data is always written first; then the output is published to each read layer through its adapter, which changes formatting only. Before publishing, read the Read layer addresses collection: publish into the output's existing index when it has one, create the index only when it has none, and append one row per publication. Then hand the operator the link to the edition on each read layer, never the edition as chat text; the short message posted where readers get pinged (Slack, Teams or another tool) links the read layer, never the data folder. Engagement (reactions, comments, views) is captured where people read and logged in the Digest Impact Tracker. A field the read layer cannot expose is manual entry, never guessed.

**Choosing a read layer.** While the read layer line is empty, editions are written to the data folder and shown to the operator in the conversation; nothing is published and nothing blocks. The read layer is asked the first time the operator chooses to share an edition, never earlier and never as a blocker, in one message worded as below:

```
**📤 Choose where your editions live**

Every edition will be published in the same place, week after week, so your team always knows where to look. Pick the place your readers already use.

| Your readers already read in | Suggested |
|---|---|
| Claude | **A.** Claude Doc |
| Notion | **B.** Notion |
| Not sure, or none of these | **C.** Claude Artifact |

⚠️ *Picking where your readers already read assumes they have access. Check that every reader does: the system can't grant it.*

ℹ️ *You can change it later, but past editions stay where they were published.*

**Next:** **A.** Claude Doc · **B.** Notion · **C.** Claude Artifact
```

The letters keep this order. A shared file is supported but not offered for now; a read layer joins the table, with the next letter, only once its adapter exists and it is offered.

**After the pick.** The pick is the operator's confirmation of the read layer. The next message asks where the short message goes, on its own, worded as below, unless `configuration.md` already sets it. The weekly digest asks it at the start of its hook message, on its own, when it is not set (`skills/weekly-digest/SKILL.md`, Phase 2 Step 2):

```
**🔔 Who needs the short version?**

The few points that matter most this week, in a few lines. Ready to post in Slack, Teams or your internal communication system.

**Next:** **A.** Slack · **B.** Teams · **C.** Another tool · **D.** Nowhere, the link is enough
```

The answer sets the ping line: `slack`, `teams`, `other` or `none`. Then write the read layer and the ping lines to `configuration.md`, publish the edition, and confirm in one message that quotes the changed lines in a code block, before the edition's link. A file card alone does not show a change. On Notion, the confirmation is worded as below:

```
**✅ Saved to your settings**

[the changed lines]

Your edition is published: [link to the edition]

**Next:** **A.** Get the [Slack] post · **B.** Done for this week
```

On a Claude Doc or a Claude Artifact, publishing the first edition creates the output's page, so the confirmation and Sharing a Claude page are one message, worded as below. The Share this page once message is then not sent for this output.

```
**✅ Your editions live in a [Claude Doc]**

[the changed lines]

This page will hold every [output name], newest on top. Share it once: open the page, then Share, and choose who can open it. Your readers then keep this link.

[link to the page]

ℹ️ *Every later edition lands on this page. You never share it again.*

**Next:** **A.** I shared it, get the [Slack] post · **B.** Later
```

In both, [Slack] names the tool the operator picked: Slack or Teams. For another tool, option A reads Get the post. With the ping line `none`, Next on Notion is only **Done for this week**. On a Claude page, option A reads **I shared it**.

**One edition in another format.** The first-share message does not offer it. Readers find every edition on the read layer. A one-off format is made only when the operator asks. A request to produce one edition in another format (a Word file, a Google Doc, a deck) is a one-off: produce it from the same source, hand it over, and leave the read layer line and the Read layer addresses collection unchanged. Hand it over worded as below, naming the format, the output's next edition and the read layer:

```
Here is your [Word file]. This is a one-time copy. [Next week's edition] goes to your [Claude Doc] as usual.
```

Asked before any read layer is set, the file is produced, nothing is saved, and the second sentence alone ends the message. The read layer is still asked at the first share.

**Changing where editions live.** A one-off format never changes the read layer. The read layer changes only when the operator asks to publish every edition somewhere else. Setup does not run again. Ask in one message, worded as below, with the new read layer and the current one:

```
**📤 Change where your editions live**

⚠️ *Past editions don't follow. They stay in your [Claude Doc], and your readers keep the old link for them.*

**Next:** **A.** Switch to [Notion] · **B.** Keep [Claude Doc]
```

A is the operator's confirmation: write the read layer line and quote the changed line, as above. The next edition publishes on the new read layer, and the first publication there follows the confirmation for that read layer. B changes nothing.

**Sharing a Claude page.** On a Claude Doc or a Claude Artifact, each output has one page. A run cannot share a page: only the operator can. So the first time a run creates an output's page, it hands over the link with this message, once per output:

```
**📤 Share this page once**

This page will hold every [output name], newest on top. Share it once. Your readers then keep this link.

Open the page, then Share. Choose who can open it: anyone with the link, or your organization.

ℹ️ *Every later edition lands on this page. You never share it again.*
```

**Adding an edition on a Claude Artifact.** Each output's page holds every edition as a view (`templates/read-layer-adapters.md`, Claude Artifact, output page). When the output has no page yet, the run creates it from that adapter note's working page, with this edition as its only view, does the first-run step for Copy link, then asks the operator to share it (Sharing a Claude page). Once the page exists, a run adds the new edition and changes nothing else on the page:
1. Work out the edition's view key from that adapter note. For the weekly digest, it is `week-` followed by the Monday of the run's week in UTC, which this command prints: `date -u -d "$(date -u +%F) -$(( $(date -u +%u) - 1 )) days" +%F`. On 2026-12-01 the key is `week-2026-11-30`.
2. Save the page's stored file (`index.html`) to a file with the artifact tools (on Claude's artifact tools, `read_file` with `paths`), never by retyping it. When it already holds `id="v-[view key]"`, stop before publishing and tell the operator, worded as below, with the edition's link, `[page address]#[view key]`. Nothing is published, no Read layer addresses row is added and no parity check runs. The post options link that same address.
3. Make exactly two replacements on the stored page. Insert the new edition's section right after `<div id="editions">`. Replace the stamp line, `<p class="muted" id="stamp">` and its text, with one naming today's date and who published it. Never retype the page, and never create a new artifact for an edition.
4. Publish with the tools the session has. Where a tool edits the live page with exact replacements, use it. Otherwise save the stored file, make the two replacements in it, and publish that file to the same address. Either way the page keeps one wrapper.
5. Save the stored file again, as in step 2. It holds one doctype and one more view than before. Removing the new section and putting back the old stamp line gives the file saved in step 2, so every earlier view is unchanged. Run the parity check on this file.

A correction to a published edition is not a new edition. It replaces that edition's section whole, with the same view key, and the edition opens with the ✏️ correction callout. The stamp line is replaced as in step 3.

```
ℹ️ *This edition is already on your page: [link to the edition]. Nothing was published.*
```

**Publishing profiles.** A profile is data first: its file in the data folder (`profiles/<competitor-identifier>.md`) is written through the write plan (§9), and runs read it there, never from a read layer. The changed profiles are then republished to each read layer through its adapter (`templates/read-layer-adapters.md`, Profile fields and Profiles hub), in the write pass, after the gate:
- Notion: the profile's page in Competitor Profiles is updated in place, its properties and its body, so its views keep working. Before the first page is published, the run adds any field the profile carries that the database lacks, and adds any missing hub column to the Threats and By group views (adapters, Profiles hub row). It never removes, renames or reorders what the operator set, except the renames the operator confirmed (§9, Old names after an update), and it reads the database back after the change. A field still under its old name (`docs/data-contract.md`, Renamed fields) counts as present: the run writes to it and never adds the new name beside it. A value is written in the form that field already uses, such as Tier 2 · Adjacent, until the rename runs (§9, Old names after an update). A view still named after an old name, such as By tier, counts as the By group view.
- Claude Artifact: one page holds every profile. It opens on the profiles hub, and each profile is a view of its own with its own link (`templates/read-layer-adapters.md`, Claude Artifact, profile view). An update republishes the page. A new competitor is one more view on the same page, so nothing new is shared. The first time a run creates the artifact, it does the first-run step in that adapter note, then hands over the hub's link with the Share this page once message, naming the competitor profiles.
- File: the profile is exported to the shared folder, replacing its earlier export.

Each publication adds or updates its Read layer addresses row: Output `competitor profile`, Edition the competitor identifier, and Edition `index` for the hub. Read each publication back, then run the check script in parity mode against the profile file: `python3 digest_check.py parity profiles/<competitor-identifier>.md --rendered <published page>` (`skills/weekly-digest/SKILL.md`, Check script). On Notion, add `--fields` with the page's properties as returned, so the tags are checked against the profile's fields too. On a Claude Artifact, add `--view` with the competitor identifier, so only that profile's view is checked. A File export's frontmatter is checked against the profile file's. A profile whose fields cannot be checked fails. A FAIL is fixed on that read layer before the link is handed over.

**Mixed backends.** Each object follows its own row, so a workspace can move one object at a time. Records in objects with different backends are joined by key, never by a backend ID.

**Run memory.** What a run must not forget has one home per kind, per `docs/data-contract.md`, Run memory: operator decisions in `configuration.md` or `competitor-list.md`, what the system learned in Evidence Registry rows of Source type `System check`, and what the run did in its run record in `runs/`. Every weekly digest, flash report, monthly reality check and competitive mission keeps a run record, on every backend in the data folder, as the topic log is. It creates it when research starts and adds to it as the run goes, per the contract, reading each addition back. These writes are not lines of the §9 write plan and ask nothing: they record what already happened. A run stopped halfway keeps what it saved. Nothing about memory or the run record shows in a run's messages (`language-guidelines.md` M4): the record is reached only from the Details line or a question.

**Asked about memory.** When the operator asks what the system remembers, in any words ("what do you remember from last week?", "why didn't you ask me about X again?", "when did I answer that?", "what did you archive, and where is it?", "what did the last run skip?"), answer from the homes above: Your answers in `configuration.md`, Not competitors in `competitor-list.md`, the `System check` rows of the Evidence Registry, and the run records in `runs/` and, for anything older than the Archive window, `archive/runs/`. What was archived is in the Log of the monthly run record that asked, and the files themselves sit in `archive/`. The answer is short and plain: what is remembered, since when, and the file it comes from, by name. When none of them holds it, say so in one line, and never guess from the conversation or from other files. End with one next step: open the file, change the answer when it is an earlier answer of the operator's, or, when memory holds nothing, look in the file that would hold it, such as the profile. A changed answer is written to its home, with the changed line shown, and nothing else. Answering is not a run: it opens no gate and keeps no run record.

---

## 12. Updates

**Which runs check.** The weekly digest, a flash report, the monthly reality check, a competitive mission and a competitor profile setup check for updates once, at the start of the run, after the stores resolve and before any research. Setup does not check: it tells the operator in one line that runs will say when a new version is out.

**What the run reads.** Three versions, each the `version` field of a `.claude-plugin/plugin.json`:
- **Installed:** the plugin's own `plugin.json`.
- **Last run:** the Installed version line of the newest earlier run record of a weekly digest, a flash report or a monthly reality check that has one (`docs/data-contract.md`, Run memory). With no such record, there is no last run.
- **Newest:** the `plugin.json` on the main branch of the repository named in the `repository` field of the plugin's own `plugin.json`, never the System repository line, which can name a fork that lags behind. On GitHub, read it from its raw address: `https://raw.githubusercontent.com/[owner]/[repository]/main/.claude-plugin/plugin.json`.

Versions compare number by number, so 1.10.0 is newer than 1.9.0. A competitive mission and a competitor profile setup show the update line only, never an update note.

**What a version number means.** The first number rises for a major update: the operator has something to do, or the system judges differently. The middle number rises for a minor update: something new or changed that the operator sees, with nothing to do. The last number rises for a fix. `CONTRIBUTING.md` owns the scheme.

**After a major update, the run opens with its update note.** When the installed version's first number is higher than the last run's, the run's first message opens with the update note of each major version in between, taken from `CHANGELOG.md` in the plugin, oldest first. Each note opens with one line, `**New in version [version]:** [its headline]`, the headline being the bold first sentence of its entry. Its three lines follow, What changed, What it gives you and What you do, copied as written. It shows once, since this run record's Installed version line then names the new version; the weekly digest adds that line only once its improvements message has shown the note. A minor update or a fix shows nothing. With no last run, nothing shows.

**Before an update, one line.** When the newest version is higher than the installed one, the run's first message opens with one line, above any update note. On the weekly digest, the line and the note are the first row of the improvements message, after the digest is delivered, so the pick and the digest come first. On another run with a gate, they open the sheet, since a scheduled research pass shows nothing before it.

`**Update available.** Version [newest] is out: [headline]. Say **update** and I'll walk you through it.`

The headline is the bold first sentence of an entry in the repository's `CHANGELOG.md`, read from its raw address. It comes from the highest major version above the installed one, when there is one, since that update asks something of the operator. Otherwise it comes from the newest version above the installed one whose last number is 0, since a fix rarely means anything to the operator, or from the newest version when every version above is a fix. When a major version lies above the installed one, the line opens `**Update available, with something for you to do.**` instead. When the headline cannot be read, the line gives the version and the invitation only.

**Walking through an update.** When the operator says update, at any point in the conversation, show the steps of Getting updates in the plugin's `docs/setup-guide.md`, one at a time. Start with the Claude app steps, since most operators install there. Show one step, in plain words, and wait for the operator to say done before the next. When the operator says they use Claude Code or installed from a file, switch to those steps. After the last step, say that the next run will open on the new version, with its note when it asks something of them. Never say an update is done: the system cannot see the operator's plugin settings. The walk-through changes no file and does not hold up the run: when it comes before the pick, the gate still waits for the pick.

**Nothing extra otherwise.** When the versions are equal, or when the newest version cannot be read (no connection, a blocked address, a missing field), the run shows nothing about updates and goes on. An update check never stops a run, never asks a question, and never changes a file.

---

*v1.25*
