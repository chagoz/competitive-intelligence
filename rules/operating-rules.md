# Operating Rules

*The canonical rulebook for how the competitive intelligence system operates: who decides at the gate, how the five skills chain, how lost-deal data is pulled, how every finding reaches the profile, and when a run has enough to reach the gate. Read with `analysis-rules.md` before every digest, every reality check, every profile setup and every competitive mission.*

*This file owns operations. It does not own how a signal is judged: group criteria, the research schema, scoring, OKR tags and the employee list live in `analysis-rules.md`, §1 to §5. Numbering continues from that file, so every section number is unique across the two. Like `analysis-rules.md`, it holds no content about the company itself; see the ownership rule in `docs/design-principles.md`.*

---

## 6. Editorial gate, human vs AI role

**Claude owns:** all research (both layers), Axis 1 and Axis 2 scoring, signal classification, flag proposals, "What's for us" drafts, key learning/3-things candidates with reasoning, monthly reality check execution, lost deal table pull, market lens drafting, Slack post draft, contextual closing line options.

**The human owns:** final selection of top 3 (digest) or the key learnings that lead the monthly review (three or fewer in a thin month), full editorial authority, no constraint. Adjusting scores when internal context changes the picture. Escalation decisions between groups. Employee list revalidation. Adoption of any market theme into the theme watch list. Any claim requiring first-hand sales/CS/product knowledge. Picking or rewriting the Slack closing line.

**The principle:** Claude scores on market signals. The human corrects based on internal reality. The gate is a context injection step, not a validation step.

**The gate is a stop, not a checkpoint.** Claude does not write the digest page, the monthly review, or any Slack post until the human has confirmed the selection. This holds in every permission mode, including auto, and holds even if the request says to just run it. If a run ends with nothing written, that is a correct outcome. The order is fixed: research and scoring, stop for the human, then the write run. In the weekly digest, a reply naming exactly three letters from the pick list is the confirmation, and on the first digest the answer to where the digest lives confirms the three; a partial, changed or unclear reply is restated first (`skills/weekly-digest/SKILL.md`, Phase 1 Step 10). Its post options, the short version, come right after the result, since each option links the edition. The monthly review drafts its post options once the review is published, since each option links it.

**One exemption, §9 profile updates.** Competitor Profiles entries are written through the §9 write plan at the end of the research pass, independently of the gate. Those are a record of what was found, not an editorial choice. Everything else waits.

**A skill changes configuration only on the operator's word.** A skill may search for a workspace value and ask for confirmation. It writes `configuration.md` only after the operator confirms the change in chat, and quotes the changed lines in the message, each as inline code, such as `Read layer (one or more): claude doc`, so a configuration change is never silent. A file card alone does not show a change. Two exceptions are written without a separate confirm. The Data folder and Status lines that setup writes when it builds the data folder record what was built, not a choice, so setup writes them with no question and says in one line that the folder is ready (`skills/ci-system-setup/SKILL.md`, Phase 2, Part A). The titles of the Notion home page and of the Competitor Profiles database are built with no question once the operator answers Notion to where the digest lives: that answer is their confirmation (`skills/ci-system-setup/SKILL.md`, Phase 2, Part B), and the result message says in plain words where editions now live ("Your editions live in Notion, this one and every next one"), which shows that change. The weekly run's row under Scheduled tasks is the other: the day and time the operator picks is its confirmation, and the line saying the run is scheduled shows it ("Your weekly run is scheduled: every Tuesday at 7:00", `skills/weekly-digest/SKILL.md`, Phase 3). These two are the configuration changes said in words rather than quoted, so the operator never reads a settings line.

---

## 7. Workflow architecture, five skills

**Weekly digest**, Layer 1 only, enriched by the latest reality check's findings as context (not restated in full, referenced and acted on). Reads: latest monthly review + previous digest's follow-up tracker. Every finding shown with both Axis 1 (talk/implement) and Axis 2 (threat) visible. Outputs: digest page, 3 Slack options, tracker entry.

**Monthly reality check**, a job with two outputs, not a single document. It is Layer 2 research run monthly. It reads the previous cycle's competitor profiles and the CRM lost deal data. It applies the recency filter (`analysis-rules.md` §2.1) and source honesty tags (`analysis-rules.md` §2.2) to everything it finds. It feeds two separate consumers:

1. **Competitor Profiles database**, every profile's items, positioning block, signal history and What changed get updated through the §9 write plan at the end of the research pass (per §9, the always-true rule). This is the detailed, permanent record.

   **All-group refresh.** The monthly reality check refreshes the Layer 2 section on every competitor profile, all groups, not just group 1. Group 1 keeps its full treatment on top. The other groups get, at minimum, a re-scan of their Layer 2 section against the source types in `evidence-registry.md` with the recency filter, and a light glance at their orientation section.

2. **The monthly review**, one page per month holding the learnings to remember (three or fewer, headed by their count) and the key learnings, the market lens and the working record in a toggle. Summarises rather than repeats: what each competitor says vs what we can verify, what changed in the category, and where the opportunity sits. Audience: Product, Sales, C-level. Structure: `monthly-review-template.md`. Voice: `language-guidelines.md` Part 3.

   *This replaces the previous pair of sibling pages, a review and a working record, which carried the same month and date and were indistinguishable from outside. The review is distributed to Slack like the digest, because a monthly document with no distribution does not get read.*

**Competitor profile setup**, once per new competitor, and by the weekly digest for a listed competitor that has only a starter profile. Scans both layers, fetches help center, records source addresses in the Evidence Registry database, follows the competitor's leaders confirmed on a public source. Also triggered by any prospect-named company we do not track, per `analysis-rules.md` §1.

**Competitive mission**, open-scope ad hoc research. If the request is vague, ask for scope clarification before researching. If comparative analysis against us is requested without our own side available, flag the gap and ask whether to proceed without it or wait, never guess.

**Dependency chain:**
```
Profile setup → Reality check (job) → Competitor Profiles database (updated via the §9 write plan at end of pass)
                                    → Monthly review (things to remember and key learnings + market lens + working record)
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

**The write plan.** Each finding becomes one line in a plan: the profile, the section, the new text, its origin and certainty tags, and its event date. The plan runs at the end of the research pass, without a gate, and is never put off to a later pass. Each line is verified before it runs. A line that fails verification leaves the plan, and the profile stays as it was. A line that cannot run, for a blocked permission or a lost connection, is logged as failed with its reason, tried once more in the write pass, then told in one line after the result, never asked, and the next run tries it first. Every other line still runs. One blocked write never holds the rest.

**Old names after an update.** An update can rename a field, its values, a heading or a view (`docs/data-contract.md`, Renamed fields). The run brings the store up to date by itself, without asking the operator: before it reads any profile, every run runs `python3 scripts/migrate-profiles.py <data folder>/profiles --write`. The script renames only what the Renamed fields table names, never rewords a line, and leaves a profile already in the current form as it is. Each changed file is read back. The run then renames the same old names in the competitor list's group headings and titles, and in the view names and tags of each read layer, with the new tag colours, and reads each change back. A line that fails is kept in the run record only, without holding the rest. The run never asks about it and says nothing about it in its messages: a rename changes labels only, never what the operator decided. Runs still read an old name as the new one wherever one is left, so nothing breaks.

In practice, each line covers:
- Write each new point as an item in What changed, at most three, newest first, then the threat line (`competitor-profile-template.md`, The item and What changed)
- Write the evidence as an item in What they claim or What they actually do (group 1; on the medium form only the monthly reality check writes these), rather than only adding a new signal history line; an item past the section's limit moves to the Working record, and a section still in the old table form first moves its table there (`competitor-profile-template.md`, Moving to the item shape)
- Update the positioning block if the descriptor or boilerplate changed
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
- **The setup test labels quality, it never blocks.** A first digest run before the setup test passes is run when the operator asks, labelled low quality on its sheet: the health line reads Thin or Weak with the count of conditions not met, and each one is listed once, as a row of the improvements message after the result. The Evidence Registry is empty on every fresh setup and fills as profiles are set up, so on a first digest it is a known thin input and never counted in the health line. Setup's first digest offer names one of the same conditions, never one the operator skipped in setup (`ci-system-setup` Step 1.7, step 5).
- At setup, the profile passes when: the company has a name plus a unique identifier.
- Before the gate, the run also passes search execution: every listed competitor has its Scan line in the run record (`weekly-digest` Step 4 and Step 5.1, checked by the check script); every group 1 company and every topic returned at least one result about it, of any date; every query used the identifier; and every group 1 company has a live path, meaning a **fetchable** registry source with at least one item in the last 90 days whose **event date is read on the item itself**: its dateline, publication date or the date in its text. A date taken from a search result, an aggregator listing or a page header is a detection date, not an event date, and does not carry the live path (§10.5, rule 4). A source that cannot be retrieved, because it is robots-blocked or repeatedly errors, does not carry a live path on its own, and a row that records an absence carries none at all.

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

**A gap that would mislead stops the run; a gap that thins it does not.** In the weekly digest, a direct competitor none of whose sources could be read, or a data folder or settings that can't be read, stops the run before the pick with one message, and the operator can fix it or run anyway (`weekly-digest`, Step 5.2). One exception: on a first run whose setup closed before building the data folder, the weekly digest builds it on one yes instead of stopping (same step). Every other gap carries on and goes to the improvements message.

**A repeated quiet market is a cadence or scope question.** Each weekly digest's run record notes, once per window, whether Fill the gate failed on market grounds (its Quiet market line, `docs/data-contract.md`, Run memory). The monthly review is not counted. When it did in as many digests in a row as `configuration.md` sets (Quiet digests before a proposal: 2 by default, or 1), this run included, the run proposes one change. The proposal names the failed condition and the input it rests on, with this run's numbers, such as only 2 candidates passed the window and 2 of your 3 direct competitors published nothing. It offers a slower rhythm, set in `configuration.md`, a wider watch, naming the one input to add (a source for a topic, or more competitors), or no change. The health line still shows on every such digest; the proposal is shown with it, never in its place. A digest below the setup test is a setup failure, never a quiet market. A digest that failed on setup or search execution does not count toward the row, and does not break it. After any answer, the count starts again: every answer is one dated Quiet market line under Your answers in `configuration.md`, from which the count restarts, and a slower rhythm or a wider watch is also written where it belongs. The human decides.

### 10.3 Input map

| Input | Owned by | Profile | Digest | Condition fed | Rank | Passes when |
|---|---|---|---|---|---|---|
| Direct competitors, with unique identifiers | competitor-list, Competitor Profiles | | ✓ | Search | Critical | At least 3, each placed on deal evidence the operator gave or on the operator's own call (`analysis-rules.md` §1.3), each with a domain or qualifier where the name is ambiguous; at least 8 competitors in all |
| Evidence Registry sources | Evidence Registry | | ✓ | Search | Critical | At least one source per group 1 company, with an address, and at least one of them fetchable and carrying a dated item in the last 90 days |
| Watch topics, with what to scan for | watch-list | | ✓ | Search, Fill | Critical | At least 3, each with why, what to scan for and a noise floor; where it moves and how often it moves are good practice. After setup, the topic log checks each topic against its results (weekly digest, Step 3) |
| Theme watches | about-us | ✓ | ✓ | Weight | Critical | At least 3, each passing the theme-watch test in `analysis-rules.md` §3 |
| Competitor name and identifier | profile request | ✓ | | Search | Critical | Name plus domain or qualifier |
| A direct competitor's website, where its name could be mistaken for another | competitor-list, Competitor Profiles | ✓ | ✓ | Search | Critical; a skip at setup is kept as the operator's answer, and the digest's health line names the company's own pages as not read | A website the operator confirmed, or a qualifier; without it, the digest may mix the company's news up with other companies of that name |
| The company's own website | about-us, voice | ✓ | ✓ | none, sharpens who we are read as and the voice | Refinement | The website read, or two lines from the operator on what the company does; without it, who the company is comes from the operator's answers alone |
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
| Marketing or communication guidelines, or published copy | voice | | ✓ | none, write phase only | Refinement | Guidelines, or published copy such as the website, a brochure, posts or a newsletter, read for the voice; without them, the digest is written in a plain house tone, not the company's |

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
5. **Fallback tagging.** Where no fetchable surface with an item carrying its own event date is reachable, the competitor's result is tagged `🟠 Reported` under the absence bar in `analysis-rules.md` §2.2.1, naming the paths tried, and surfaced as a named finding. Silence is reported, never inferred as quiet. In the weekly digest, a group 1 company with nothing readable after the second search first stops the run (`weekly-digest`, Step 5.2); this tag applies when the operator runs anyway.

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

**Find.** Read the object's row in the Data table: its backend and its location. With `files`, the location is a path inside the data folder, the folder `competitive-intelligence/` in the operator's Claude project; read it by that path with the project's read tool and check that it exists (a missing topic log is an exception, see Resolve before research). With `notion`, the location is the exact title in the Notion section; search for it. With `plugin`, the location is a method file shipped in the plugin, read-only. If the data folder, the path or the title does not resolve, stop and name the field in `configuration.md` and the exact value you tried (on a first run whose setup closed before building the data folder, the weekly digest builds it instead, and every other skill points to the digest or to setup, A skill run before the data folder is built), rather than running thin on a missing resource. When two items share one path, as when a file was uploaded with the same name as one the system wrote, stop and ask the operator which one to keep; never pick one. `configuration.md` lives in the data folder: change it only after the operator confirms the change in chat, and quote the changed lines in the message, each as inline code (§6).

**Data in the Claude project.** A script reads files on the run's own disk, and a data folder that lives in the Claude project is not on disk. So, before any script, the run copies the files that script reads to a local working folder, with the project's read tool, keeping their folder layout, and runs the script there. `scripts/check-data.py` reads the whole data folder, `archive/` included, so the whole folder is copied for it: copying a file to check it is not reading it for the run. A data file the script changes, such as a migrated profile, is written back through the project with its write tool and read back. A file that is not data stays in the local working folder: a rebuilt profiles page is published from there and never written to the project. A step that waits for the operator still waits: the archive move is written back only after their yes (`monthly-reality-check`, Step 7). A script, the profiles page rebuild and its publish are never skipped because the files are not on disk. The copy comes first, every time.

**Resolve before research.** At the start of every run, before any research, find every object the run will read or write, not only the first one it needs. Then check each collection's shape against the field names in the contract: a CSV header or a profile's frontmatter that lacks one of them, or a profiles folder holding files that are not one-per-competitor markdown, is misshaped. When `scripts/check-data.py` and `docs/data-contract.md` are installed with the method, run the script on the data folder and `configuration.md` for this check. It prints one line per store, with its record count and any missing field. A `TO FIX` line names a fault in new content with its fix (`docs/data-contract.md`, Checked content). It never stops the run. The run lists each one in the improvement matrix at its end. Do not open the stores it checks. Read a store only for the records the run needs. Check by reading the headers and frontmatter in three cases: the script is not installed, it prints CANNOT CHECK, or it lists a store as BY READING. In a Claude project the script runs on the local working folder (Data in the Claude project, above). A missing data folder or a missing path stops the run, naming the Data table row, the configured value and the resolved path, in the weekly digest's stop message (`weekly-digest`, Step 5.2). An exception is a first run whose setup closed before building the data folder: the weekly digest builds it on one yes instead (same step). Every other skill stops on a missing or unbuilt data folder with its own message (A skill run before the data folder is built, below). A `README.md` in a data folder's subfolder marks the folder; it is never a record, an edition or a profile. Stores a run creates on its first write are also an exception: a missing topic log, a missing `stories/` folder, a missing Read layer addresses file and a missing output folder, such as `outputs/monthly/` before the first monthly review, do not stop the run. The run that first writes them creates them. The topic log's Data table row defaults to `topic-log.csv` when an older `configuration.md` has none. A misshaped store stops only the phase that reads or writes it, naming the same three things and the missing fields. A phase that does not use that store carries on. It names the store, its missing fields and the fix where the run reports what it learned. The operator can then fix the store before the phase that needs it. A `TO GRADE` line names older Signal history rows with no Talk or Implement yet. It stops nothing: the next monthly check or full profile update grades each once. A `TO LINK` line under Stories, a story with more steps than rows carrying its name, is not a misshaped store and stops nothing: the write pass fixes it in its plan (`weekly-digest`, Step 7). A store that resolves and is well shaped but holds no records does not stop the run: name it in the run's first line, with what it costs per §10, and carry on.

**A skill run before the data folder is built.** The monthly reality check, a competitive mission and a competitor profile setup never build the data folder: only the weekly digest does (`weekly-digest`, Step 5.2). Before research, each checks the data folder the way that step does, stops with one message, and does nothing else. A scheduled run shows the same message and ends. Each message names what was asked in the operator's own words, such as your monthly review, this research or the profile for [Company], never a skill name. It asks nothing (M1, M2).

- **Setup's documents are there, but the folder was never built.** `about-us.md`, `competitor-list.md` and `watch-list.md` hold real content, and there is no `configuration.md`, no `runs/` and no earlier edition. The digest builds the folder on one yes, so the message sends the person there:

```
**🏗️ Your data folder isn't built yet, so [your monthly review] can't start.**
*Your data folder: where the system keeps your competitor history, in this Claude project.*
Your first digest builds it. Write `run competitive digest` in this project. Once that digest is done, ask for [your monthly review] again.
```

- **No data folder, or setup was never finished.** There is no `configuration.md`, no `runs/` and no earlier edition, and `about-us.md`, `competitor-list.md` or `watch-list.md` is missing or still a template shell. The digest would stop on it too, so the message sends the person to setup:

```
**▶️ Start with setup: [your monthly review] needs it first.**
The system needs to know who you are and who your competitors are.
Write `set up competitive intelligence system` in this project. Setup ends by offering your first digest. Once that digest is done, ask for [your monthly review] again.
```

A misshaped store comes first: it stops as Resolve before research says, before either message, as in the digest. Any gap in a folder that has run before, such as a lost setup document, a missing `configuration.md` next to earlier editions, a missing path or a Notion title that does not resolve, keeps the rule of Find.

**Read.** Read a data file whole, by its path, never through a knowledge search. A document is its markdown body. A collection in files is one record per CSV row, with a header row naming the fields (a row whose Status or Measurement status is `archived` is a pointer to `archive/`, never a record), except Competitor Profiles, which is one markdown file per competitor: the fields as frontmatter, the sections as the body. For research, a profile is read by part, as Reading profiles below says. A profile the run changes is read whole when its write plan line is written. Wherever a rule or template says "database property", read "field": a Notion property is a frontmatter field or a CSV column in files.

**Reading profiles.** Every run reads competitor profiles the same way: the parts this map names for its run and the competitor's group, and no other part. Same data, same reading, so the same candidates and a steady cost. When `scripts/read-profiles.py` is installed with the method, run it (in a Claude project, on the local working folder: Data in the Claude project, above) on the Competitor Profiles location with the run's name, such as `python3 scripts/read-profiles.py <profiles folder> --run weekly`, and read its output, written to a file first when it is long. A mission adds `--only` with the identifiers of the competitors it touches. Never search the profile files for other parts. Where the script is not installed or prints CANNOT READ, read the same parts by their headings, and nothing else. The parts the map names that a profile lacks are listed in one line under it, Not on this profile: a gap a step needs is named in the run's readout, never filled by reading more. A run that changes a profile reads that profile whole when it writes the plan line, because a profile is written whole (Write, below) and its Working record is kept. The archive (`archive/profiles/`) is read only where a skill says so. Groups 2 to 5 and a profile with no group read as "every group". The map:

| Part | Found as | Weekly and flash | Monthly | Mission |
|---|---|---|---|---|
| Fields | `frontmatter` | every group | every group | every group |
| Opening lines | `opening` | every group | every group | every group |
| What they are | `heading What they are` or `heading At a glance` | every group | every group | every group |
| What changed | `heading What changed` or `heading Changelog since last scan` or `heading Latest moves` | every group | every group | every group |
| Reality check | `heading Reality check` | group 1 | every group | every group |
| Bets reading | `heading Bets reading` | no | every group | every group |
| Stories | `heading Stories` | every group | every group | every group |
| What they claim | `heading What they claim` | every group | every group | every group |
| What they actually do | `heading What they actually do` or `heading What's actually true` | group 1 | every group | every group |
| Where we win | `heading Where we win` or `callout Where we win` | group 1 | every group | every group |
| Do not fight here | `heading Do not fight here` or `callout Do not fight here` | group 1 | every group | every group |
| Where they touch us | `heading Where they touch us` | every group | every group | every group |
| What would change the picture | `heading What would change the picture` | every group | every group | every group |
| Partnership angle | `heading marked 🤝` | every group | every group | every group |
| Signal history | `heading Signal history` | every group | every group | every group |
| Open questions | `heading Open questions` or `bold line Open questions` | group 1 | every group | every group |
| Older claims and evidence | `heading Older claims` or `heading Older evidence` or `heading Older signals` | no | every group | every group |

The rest of the Working record (full detail notes, previous versions, scan notes, past decisions) is never read for research: it is the audit trail, and the parts above hold what is current. A part ends at the next heading at its level or above, or at a divider followed by a heading or a callout. Where a row names two headings, the part holds every one the profile has. A callout inside a part stays in it, so the decision items at the top of What changed (decision callouts on an older profile) and the What's for us callouts are read with their section. Inside the Working record, a part ends at the next heading of any kind, except that Older claims and Older evidence keep the items moved under them one level down. Why weekly reads less: the weekly run looks for what is new, against What changed, the Signal history and the stories, and checks it against the baseline of its direct competitors only. The monthly review verifies claims against evidence on every profile at every group, so it reads every current part.

**Write.** Every change to a collection is a line in the §9 write plan, except the archive move, which waits for the operator's yes at the end of the monthly review (`docs/data-contract.md`, Archive). Append adds a row, or a file for a profile. Update changes one record, found by its key, and leaves every other record and every other field exactly as it was. An output is written as a new dated file in its folder; an existing output file is never overwritten, except by its archive stub (`docs/data-contract.md`, Archive). Write with the project's write tool to the file's path, which replaces the file in place. Setup creates every data file this way: a file uploaded by hand cannot be replaced, so an uploaded file is never used as a data file.

**Verify.** After each write, read the record or the file back and compare it to the plan line before calling it done. After a write that coincided with a connection warning or a timeout, read back before retrying, since a retry can land the same write twice. On the Notion backend or read layer this read-back is mandatory for toggles, callouts, tables and chips, because Notion markdown fails silently.

**Read layer.** Only the operator and the system read the data. Every other reader reads a read layer: a rendered touch point declared in `configuration.md`, one of Claude Doc, Claude Artifact, Notion or a shared file (`docs/data-contract.md`, Read layers). Runs read the data folder, never a read layer: the two hold the same content, one for readers, one for the system. The data is always written first; then the output is published to each read layer through its adapter, which changes formatting only. Before publishing, read the Read layer addresses collection: publish into the output's existing index when it has one, create the index only when it has none, and append one row per publication. Then hand the operator the link to the edition on each read layer, never the edition as chat text, with one exception: with only here (`none`) there is no read layer, so the weekly digest's result shows the edition in full in the conversation, outside the 80-word cap of a short message (`skills/weekly-digest/SKILL.md`, Phase 2 Step 5; `language-guidelines.md` M16); the short message the operator pastes where readers get pinged, in Slack or any other chat tool, links the read layer, never the data folder. Engagement (reactions, comments, views) is captured where people read. No run logs it while the operator posts by hand: it waits until posting is automated (`skills/weekly-digest/SKILL.md`, Analytics). Until then the Digest Impact Tracker is filled by hand. A field the read layer cannot expose is manual entry, never guessed.

**Choosing a read layer.** Where the digest lives is asked once, on the first digest, right after the pick of three, as the only question between the pick and the writing (`skills/weekly-digest/SKILL.md`, Phase 1 Step 10). The answer to where it lives also confirms the three: the writing starts on it, with no second confirmation. It is written to the read layer line of `configuration.md` at once, said in plain words in the result message, and remembered: it is never asked again. The question is worded as below, with the three picks named in a few words each and no letters, so a reply's letter can only mean a place, and a fifth option for an operator who does not know which to choose:

```
**📤 Where should your digest live?**
Your three: [signal] · [signal] · [signal]. Your answer starts the writing.

**Next**
- **A.** Claude Doc
- **B.** Notion
- **C.** Claude Artifact
- **D.** Only here, in this conversation
- **E.** Not sure: show the difference

*No answer: nothing is written. The run waits for you.*
```

E answers with one table, one row per place with the same letters and names, and asks the same question again, with A to D only, so the operator picks a place next:

```
**📤 Where should your digest live?**

| Place | Needs | Benefit | Limitation |
|---|---|---|---|
| A. Claude Doc | A Claude account for each reader | Your team can comment on it | Readers without a Claude account can't open it |
| B. Notion | Notion connected, and Notion for each reader | Sits beside your team's other pages | Readers without Notion can't open it |
| C. Claude Artifact | A Claude account for each reader, unless open to anyone with the link | One designed page holds every edition | On Team and Enterprise plans, an Owner must allow links open to anyone |
| D. Only here | Nothing | Nothing to set up or share | Only you can read it |

**Next**
- **A.** Claude Doc
- **B.** Notion
- **C.** Claude Artifact
- **D.** Only here, in this conversation

*No answer: nothing is written. The run waits for you.*
```

The letters keep this order, and no option is marked: E is a way to learn, not a place, so it carries no mark either, and no row of the table reads as the best one, so no place reads as the default. The table's cells say what each place needs, gives and lacks, never which to pick, and they follow what readers need in `docs/data-contract.md`, Read layers. That the answer is kept for every digest, and can be moved later, is said after the choice, in the result message. A shared file is supported but not offered for now; a read layer joins the options, with the next letter, only once its adapter exists and it is offered. Only here writes the read layer line as `none`: every edition is written to the data folder and shown in the conversation, and nothing is published. A partial, changed or unclear reply is settled first, per the gate protocol, and this question follows with the settled three. While the read layer line is empty, as for a monthly review run before any digest, the output is written to the data folder and shown in the conversation; nothing is published and nothing blocks.

**After the pick.** The answer is the operator's confirmation of the read layer. Write it to `configuration.md`, then build what the place needs, with no question. On Notion, the home page and the Competitor Profiles database are built without a question (`skills/ci-system-setup/SKILL.md`, Phase 2 Part B): they hold nothing yet, and the operator already chose Notion. Claude Doc and Claude Artifact need nothing built first. The digest is then written as a file in the data folder and drawn on the chosen place through its adapter. The result message hands over the link, says in plain words where editions now live and that the operator can move them later, and, the first time a page is created, says how to share it once, per Sharing a Claude page below (`skills/weekly-digest/SKILL.md`, Phase 2, the result). The short version follows the result, ready to paste with the link: it asks nothing about a tool. A ping line already in `configuration.md` keeps working: `slack` names the drafts after Slack, `none` leaves the short version out, and any other value drafts it for any chat tool.

On a Claude Doc or a Claude Artifact, the result message of the first digest is worded as below, naming the place it lives. On Notion, its share line reads: Your editions live in Notion, this one and every next one; to move them, just say so. Share it once so your team can open it: open your Competitive Intelligence home page, then invite your team with Notion's Share button.

```
**📰 Digest #[N] is ready.**
[Link to the edition]
⚠️ Only you can open it for now. Share it once so your team can open it: select ••• next to its name, then Share. Your editions live in this [Claude Doc], this one and every next one; to move them, just say so. [How to share]([System repository]/blob/main/docs/using-the-system.md#how-do-i-share-my-page)
*[What the digest's last section covers, in plain words, such as: Its last section covers what the Example Pay price cut means for you; to cover another signal there, name it.]*
```

**One edition in another format.** The question on where the digest lives does not offer it. Readers find every edition on the read layer. A one-off format is made only when the operator asks. A request to produce one edition in another format (a Word file, a Google Doc, a deck) is a one-off: produce it from the same source, hand it over, and leave the read layer line and the Read layer addresses collection unchanged. Hand it over worded as below, naming the format, the output's next edition and the read layer:

```
Here is your [Word file]. This is a one-time copy. [Next week's edition] goes to your [Claude Doc] as usual.
```

Asked before any read layer is set, the file is produced, nothing is saved, and the second sentence alone ends the message. Where the digest lives is still asked at the first digest's pick.

**Changing where editions live.** A one-off format never changes the read layer. The read layer changes only when the operator asks to publish every edition somewhere else. Setup does not run again. Ask in one message, worded as below, with the new read layer and the current one:

```
**📤 Change where your editions live**

⚠️ *Past editions don't follow. They stay in your [Claude Doc], and your readers keep the old link for them.*

**Next:** **A.** Switch to [Notion] · **B.** Keep [Claude Doc]

*No answer: your editions stay in your [Claude Doc].*
```

A is the operator's confirmation: write the read layer line and quote the changed line, as above. The next edition publishes on the new read layer, and the first publication there follows the confirmation for that read layer. B changes nothing. When editions live only here (`none`), the warning line is left out: past editions stay in the data folder, and the first edition on the new place is shared once, as below.

**Sharing a Claude page.** On a Claude Doc, each output has one doc, and the profiles have one doc. On a Claude Artifact, one page holds every edition, weekly, flash and monthly. A run cannot share a page: only the operator can. So the first time a run creates a doc or that page, it hands over the link with this message, once per doc, once for the Artifact page of editions, once for the profiles page and once for the Stories page, on a Claude Doc or a Claude Artifact (their versions are below). A flash report or monthly review that joins an Artifact page already shared sends nothing. On the weekly digest, the result message carries the share lines itself, so this message is not sent on its own (`skills/weekly-digest/SKILL.md`, Phase 2, the result). On the Artifact page, [output name] reads "weekly digest, flash report and monthly review":

```
**📤 Share this page once**

This page will hold every [output name], newest on top. Share it once. Your readers then keep this link.

Open the page, select ••• next to its name, then Share. Choose who can open it: anyone with the link, or your organization. [Read more]([System repository]/blob/main/docs/using-the-system.md#how-do-i-share-my-page)

ℹ️ *Every later edition lands on this page. You never share it again.*
```

On the profiles page (Publishing profiles, below), the message reads:

```
**📤 Share this page once**

This page holds your competitor profiles. Share it once. Your readers then keep this link.

Open the page, select ••• next to its name, then Share. Choose who can open it: anyone with the link, or your organization. [Read more]([System repository]/blob/main/docs/using-the-system.md#how-do-i-share-my-page)

ℹ️ *New profiles appear on this same page. You never share it again.*
```

When dig deeper creates the profiles page or doc, its profiles-ready message carries this message's share line itself, in one line, and this message is not sent on its own (`skills/weekly-digest/SKILL.md`, Phase 3, Dig deeper on every competitor). A page or doc a run just created is private at first: only the operator can open it (`docs/using-the-system.md`, How do I share my page?). So the share line opens with ⚠️: "⚠️ Only you can open this [page] for now. Share it once so your team can open it: select ••• next to its name, then Share.", where [page] reads page on a Claude Artifact and doc on a Claude Doc, worded like the result message's share line so the operator reads one instruction (`skills/weekly-digest/SKILL.md`, Phase 2, the result). Only when the run can read that the page or doc is already shared, because the tool that made it reports that others can open it, is the share line left out.

On the Stories page (`templates/read-layer-adapters.md`, Stories page), the first time a run creates it, the message reads:

```
**📤 Share this page once**

This page follows what each competitor is building, step by step. Share it once. Your readers then keep this link.

Open the page, select ••• next to its name, then Share. Choose who can open it: anyone with the link, or your organization. [Read more]([System repository]/blob/main/docs/using-the-system.md#how-do-i-share-my-page)

ℹ️ *New stories appear on this same page. You never share it again.*
```

**Adding an edition on a Claude Artifact.** Weekly digests, flash reports and monthly reviews go on one page, which holds every edition as a view (`templates/read-layer-adapters.md`, Claude Artifact, output page). When there is no page yet, the run creates it from that adapter note's working page, with this edition as its only view. It publishes the page, reads its address, writes it in place of `[page address]` in the outer `<div>`'s `data-address`, and publishes again, so Copy link works from the first share. It then asks the operator to share it (Sharing a Claude page). Once the page exists, a run adds the new edition with one insertion and changes nothing else on the page. The home, the card, the list of earlier editions and the footer are built by the page's script from the editions' attributes, so a run never touches them:
1. Work out the edition's view key from that adapter note. For the weekly digest, it is `week-` followed by the Monday of the run's week in UTC, which this command prints: `date -u -d "$(date -u +%F) -$(( $(date -u +%u) - 1 )) days" +%F`. On 2026-12-01 the key is `week-2026-11-30`.
2. Save the page's stored file (`index.html`) to a file with the artifact tools (on Claude's artifact tools, `read_file` with `paths`), never by retyping it. When it already holds `data-view="[view key]"`, stop before publishing and tell the operator, worded as below, with the edition's link, `[page address]#[view key]`. Nothing is published, no Read layer addresses row is added and no parity check runs. The post options link that same address.
3. Make one insertion on the stored page: insert the new edition's view right after `<div id="editions">`. The view carries `data-kind`, `data-published`, `data-by` and `data-version` as the adapter note says. Nothing else on the page changes. Never retype the page, and never create a new artifact for an edition.
4. Publish with the tools the session has. Where a tool edits the live page with an exact replacement, use it. Otherwise save the stored file, make the insertion in it, and publish that file to the same address. Either way the page keeps one wrapper.
5. Save the stored file again, as in step 2. It holds one doctype and one more view than before. Removing the new view gives the file saved in step 2, so every earlier view is unchanged. Run the parity check on this file.

A correction to a published edition is not a new edition. It replaces that edition's view whole, with the same view key and the same `data-published`; `data-by` and `data-version` take the correcting run's values. The edition opens with the ✏️ correction callout. Nothing else on the page changes.

A page made before version 2.15.0 has no `data-home`: its hub and edition sections follow an older shape, and an insertion would not show on its home. The run does not change that page. It creates a new page from the working page, with this edition as its only view, points the `index` rows of the weekly digest, the flash report and the monthly review on this read layer to the new page, writes the new page's address in the header links of the profiles and stories pages, and asks the operator to share it, as for a first page. Earlier editions stay readable at their old links.

```
ℹ️ *This edition is already on your page: [link to the edition]. Nothing was published.*
```

**A page built with an older page kit gets the current design first.** Before any insertion into a Claude page, and before any republish of one, the run saves the page's stored file and runs `python3 scripts/page-version.py <saved page>`. The write pass also checks the digest page and the Stories page this way at every run, even when it adds nothing to them, so a design change reaches them at the next run. CURRENT: the run goes on as below. OLD (a lower kit number, or no kit number, such as a page with the old cobalt strip header) on the profiles page: the run rebuilds the whole page in the current page kit from the store, never from the old page's text, with `python3 scripts/render-profiles.py <data folder>/profiles <page.html> --address <page address>`. The rebuilt page holds every stored profile, as the profiles page always does. It is checked before anyone sees it: the parity check runs on every view of the local file. Only when every view passes is the page published to the same address, so every link the readers have keeps working. When the script stops or any view fails, nothing is published: the old page keeps its old style, the run updates the changed profiles in it the usual way (Publishing profiles, below), the failure is kept in the run record only, and the next run tries the rebuild again. The OLD answer for this run is then settled: it is not asked again before that republish. The operator gets no message about it either way: the page simply shows the current design at its next open. OLD on the digest page (every weekly, flash and monthly edition) or on the Stories page: the run gives the page the current design with its content kept, with `python3 scripts/refresh-page.py <saved page> <page.html>`. The script keeps every view of the page as it is, archived editions included, and swaps the current kit in around them: styles, script, header and, on the digest page, the home. When a kit version changed how a block is built, its upgrade step in `templates/page-kit/upgrades.py` rewrites each view to the new markup. Before writing, it checks that every view reads word for word as before. REFRESHED: the run publishes the new file to the same address, so every edition link the readers have keeps working, then adds this run's edition to it as below. KEPT (a page from before the design system, or a view whose words would change): nothing is published from it, the old page stays and takes this run's edition the usual way, the reason is kept in the run record only, and the next run tries again. Either way the run sends no message to the operator about it. The page kit's version is `templates/page-kit/VERSION`, raised with every change to the kit's code (`docs/checks.md`, kit-version).

**Publishing profiles.** A profile is data first: its file in the data folder (`profiles/<competitor-identifier>.md`) is written through the write plan (§9), and runs read it there, never from a read layer. The changed profiles are then republished to each read layer through its adapter (`templates/read-layer-adapters.md`, Profile fields and Profiles hub), in the write pass, after the gate:
- Notion: the profile's page in Competitor Profiles is updated in place, its properties and its body, so its views keep working. Before the first page is published, the run adds any field the profile carries that the database lacks, and adds any missing hub column to the Threats and By group views (adapters, Profiles hub row). It never removes, renames or reorders what the operator set, except the renames of §9, Old names after an update, and it reads the database back after the change. A field still under its old name (`docs/data-contract.md`, Renamed fields) counts as present: the run writes to it and never adds the new name beside it. A value is written in its current form, such as 2 · Adjacent, since the rename runs at the start of every run (§9, Old names after an update). A view still named after an old name, such as By tier, counts as the By group view.
- Claude Artifact: one page holds the profiles. It opens on the profiles hub, and each profile is a view of its own with its own link (`templates/read-layer-adapters.md`, Claude Artifact, profile view). A new profiles page holds the competitors the edition names and the profiles the run changed, never every profile in the data folder, so the first page stays small enough to publish whatever the number of competitors. Each later run adds the profiles its edition names or changes, as new views on the same page, and republishes the ones that changed. The run never stops or asks which profiles go on the page. A competitor with no profile on the profiles page shows as text, never as a link. A new competitor is one more view on the same page, so nothing new is shared. Each view is drawn only with the page kit's components (adapter note, Elements). Before publishing, the run checks each new or changed view with `python3 scripts/check-pages.py [page file] --view [view key]` (`docs/design-system.md`, R1 to R4 and R7); a view that fails is redrawn with the components, never published as it is. A first profiles page holds at most 12 profiles: when the edition names and changes more, it holds the 12 with the highest threat scores; each of the others is added when a later run names or changes it. The first time a run creates the artifact, it does the first-run step in that adapter note, then hands over the hub's link with the profiles version of the Share this page once message (Sharing a Claude page).
- Claude Doc: one doc holds every profile, as the digest's doc holds every edition: the profiles hub as a table first, then each profile as a section under its own heading, in the hub's order (`templates/read-layer-adapters.md`, Profile fields and Profiles hub). A run adds a new profile as one more section, replaces a changed profile's section in place and changes nothing else in the doc. The first time a run creates the doc, it hands over the doc's link with the profiles version of the Share this page once message (Sharing a Claude page); a new competitor is one more section, so nothing new is shared.
- File: the profile is exported to the shared folder, replacing its earlier export.
- Only here (`none`): nothing is published. Profiles stay as files in the data folder.

**Dig deeper draws every profile.** On the first digest, the write pass publishes no profile, so the result asks for one share only. The profiles first reach the chosen place when the operator picks dig deeper on every competitor, one of the four things to set up today (`skills/weekly-digest/SKILL.md`, Phase 3). Dig deeper builds each competitor's profile starting from the profile file the run already saved, never from scratch, then publishes every profile to the read layer as above, in the digest's style. On a Claude Artifact, the first page takes the 12 with the highest threat scores, and dig deeper adds every other profile to the same page as new views, 12 at a time. On a Claude Doc, every profile goes into the one profiles doc. With only here, dig deeper fills every profile file and publishes nothing: the profiles stay as files in the data folder. A later write pass that finds no profiles page yet creates it as above.

Each publication adds or updates its Read layer addresses row: Output `competitor profile`, Edition the competitor identifier, and Edition `index` for the hub. Read each publication back, then run the check script in parity mode against the profile file: `python3 digest_check.py parity profiles/<competitor-identifier>.md --rendered <published page>` (`skills/weekly-digest/SKILL.md`, Check script). On Notion, add `--fields` with the page's properties as returned, so the tags are checked against the profile's fields too. On a Claude Artifact, add `--view` with the competitor identifier, so only that profile's view is checked. On a Claude Doc, check the profile's section only: the part from its heading to the next profile's heading. A File export's frontmatter is checked against the profile file's. A profile whose fields cannot be checked fails. A FAIL is fixed on that read layer before the link is handed over: fix the page. Never edit the operator's data, the source file, to make a check pass. When the page draws the source faithfully and the check still fails, keep the data as it is, publish and hand over the link. Write the failing check line in one Log line of the run record.

**Mixed backends.** Each object follows its own row, so a workspace can move one object at a time. Records in objects with different backends are joined by key, never by a backend ID.

**Reply rule.** How Claude replies to the operator is set by the skill `skills/reply-rule`, where Claude reads it. Its description carries the rule, and Claude sees it in every conversation where the plugin is installed, a run or not, so the rule needs no file and no step from the operator. The system writes no file for it: no run and no setup writes `CLAUDE.md`. A `CLAUDE.md` an earlier version wrote is left as it is.

**Run memory.** What a run must not forget has one home per kind, per `docs/data-contract.md`, Run memory: operator decisions in `configuration.md` or `competitor-list.md`, what the system learned in Evidence Registry rows of Source type `System check`, and what the run did in its run record in `runs/`. Every weekly digest, flash report, monthly reality check and competitive mission keeps a run record, on every backend in the data folder, as the topic log is. It creates it when research starts and adds to it as the run goes, per the contract, reading each addition back. These writes are not lines of the §9 write plan and ask nothing: they record what already happened. A run stopped halfway keeps what it saved. Nothing about memory or the run record shows in a run's messages (`language-guidelines.md` M4): the record is reached only through the readout of the Details line or a question.

**Asked about memory.** When the operator asks what the system remembers, in any words ("what do you remember from last week?", "why didn't you ask me about X again?", "when did I answer that?", "what did you archive, and where is it?", "what did the last run skip?"), answer from the homes above: Your answers in `configuration.md`, Not competitors in `competitor-list.md`, the `System check` rows of the Evidence Registry, and the run records in `runs/` and, for anything older than the Archive window, `archive/runs/`. What was archived is in the Log of the monthly run record that asked, and the files themselves sit in `archive/`. The answer is short and plain: what is remembered, since when, and the file it comes from, by name. When none of them holds it, say so in one line, and never guess from the conversation or from other files. End with one next step: open the file, change the answer when it is an earlier answer of the operator's, or, when memory holds nothing, look in the file that would hold it, such as the profile. A changed answer is written to its home, with the changed line shown, and nothing else. Answering is not a run: it opens no gate and keeps no run record.

---

## 12. Updates

**Which runs check.** The weekly digest, a flash report, the monthly reality check, a competitive mission and a competitor profile setup check for updates once, at the start of the run, after the stores resolve and before any research. Setup does not check, and says nothing about updates: the first run that finds a new version tells the operator.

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

*v1.48*
