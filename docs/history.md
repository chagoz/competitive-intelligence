# Change history of the method files

*Each rule, skill and template file, and the data contract, keeps only its current version stamp. A run then does not re-read past changes every week. The changes themselves are kept here, by file, in the order each file kept them. [`CHANGELOG.md`](../CHANGELOG.md) tells the same story in plain words, by month.*

## `rules/analysis-rules.md`

*v1.35 changes: §2.10 Stories over time: steps a company takes towards one thing, linked on Signal history, shown from the third step, counted in a `Story:` row of the Evidence Registry, and named across companies by the monthly review. §2.5 adds Event, a graded kind of signal. A problem article opens a story only once it is answered; an event, a delivery, a partnership or acquisition that carries the thing, or a first named customer can answer it. The follow-up tracker escalates on a visible story's new step. Stories move no score. Source: an investigation of a real workspace on 9 December 2026, where claims, events and features formed stories that nothing linked.*

*v1.34 changes: §3 step 1 says the corporate event half of a split announcement is never a candidate of its own, with a fictional example; step 5 says a finding no trigger matches scores 1, left out of the Weight check.*

*v1.33 changes: §2.2.3 keeps the one-time look-back as an Evidence Registry row of Source type `System check`, and a keep as is answer as a dated line under Your answers in `configuration.md`. §1.3 Losing the qualification reads losses and evaluations older than the Archive window from `archive/`.*

*v1.32 changes: §3 gains the order to follow when more than one scoring rule applies, a score for regulation that moves on its own, and a rule to take the lower number inside a band, raised only by a lost deal or a documented friction; the classification table's gate column now matches the candidate sheet, and only group 1 corporate events, Positioning aside, show on it. §2.2 gains relayed announcements and certainty of the date; a note that a source's dates are unreliable counts only when written on the profile or registry and quoted, and lives on the source's Evidence Registry row. Source: the scoring baseline of 9 December 2026, where three blind scorers on the same evidence disagreed on these points.*

*v1.31 changes: §2.2.3 Reference changed: signs that a tracked company was renamed, absorbed or lost its domain, a re-check in the same run before scoring, never reported as quiet, and the operator's choice of what is tracked. One decision per company, bought before renamed before website lost; a lost website leaves queries at once; the same sign is not asked twice. For a bought company, merge into the buyer or keep both linked, set in `configuration.md`. A sale to an owner outside our market, an investor included, is recorded and not asked. A one-time 12-month look-back per company, and a monthly search of every company for sales, mergers and renames. §2.6 gains Who owns whom as a fifth input.*

*v1.30 changes: §1.3 counts a loss on the category in `about-us.md` or on a nearby product area the operator lists in `configuration.md` Settings, none by default; the match is operator-tunable, not fixed. §1.3 adds Rechecking the operator's call: a call never expires and is never moved by the system; the monthly reality check flags it once a full recency window passes with no qualifying loss and no active evaluation, and a keep restamps its date. A keep on a proposed move down records the entry as the operator's call, dated that day. Neither a flag nor a move down without a lost-deal source. §1.3 also names every other route into group 1 as out: a stated or inferred placement is confirmed once as a call, and a skip leaves the name to sort.*

*v1.29 changes: §1 is Group criteria and §1.3 Groups: group replaces tier, and signal replaces move where it meant what the system finds. A theme watch is where a competitor could cost the company deals or ground.*

*v1.28 changes: §1 Tier 5 keeps a threat score the operator sets. The system still never proposes one.*

*v1.27 changes: the monthly edition is called the monthly review everywhere, replacing monthly page. The ownership rule is now pointed at `docs/design-principles.md`, where it moved from the README.*

*v1.26 changes: §1.1 holds a watched name not yet placed in a tier as to sort, read like Tiers 2 to 4 and placed at the close of the first digest. §1.3 states that the operator's call can make anything direct, a Tier 5 kind of entry included. §3 drops the target of 5 theme watches: 3 is the target. §1.1 and §1 Tier 5 make competitor the umbrella word: every operator-given name counts, Tier 5 included, and Tier 5 is still never scored on the threat axis.*

*v1.25 changes: §3 defines a theme watch, with a one-sentence test and what it is not, and sets at least 3 for a first digest with 5 as the target. §1.1 aligns the Watched row with the operator's-call route.*

*v1.24 changes: §1.3 gives each tier its business name, the only name the operator sees: direct competitors, adjacent competitors, partners and influencers, emerging and niche, alternatives buyers already use. §1.1 and §1.2 move companies found by search from the setup market read to competitor suggestions, a separate feature.*

*v1.23 changes: §1.1, §1.2 and §1.3 add a third route into Tier 1, the operator's call: a company the operator names as a direct competitor on their own judgment is direct, recorded with its route, and counts toward every threshold that counts direct competitors. Every Tier 1 entry records its route. §1.2 asks the looks-off question only on evidence against a name, never on missing sources alone; same job now includes the business model, same market is judged by where customers are, and "worth a look" needs two independent sources.*

*v1.22 changes: §1 opens with what makes a competitor (§1.1): a company buyers weigh against the operator, made a competitor only by the operator's evidence, in three kinds, direct, watched and company in your space, with search never creating one. §1.2 adds the four checks with the evidence each accepts, the bundled rule, how a score is used on operator-named companies, the evidence rule that a score never moves an evidenced competitor down, and "worth a look" for unknown 4-of-4 companies. The tier text becomes §1.3, unchanged. §2.6 states that companies in your space are read as observations, never tier candidates.*

*v1.21 changes: §6 to §10 move to `operating-rules.md`, text unchanged and numbering kept, so every section number stays unique across the two files. References from §1 to §5 to those sections now name `operating-rules.md`. This file now owns method only.*

*v1.20 changes: clarify material's positioning change as substantive, not a cosmetic rebrand; anchor threat to targeting our buyers or a High standing profile threat score, not a single run's score.*

*v1.19 changes: re-anchor material to the §2.5 corporate-event taxonomy so partnerships, positioning changes and announced features count; make threat a strict subset of material so the levels nest; scope the bar to competitor-attributed sections, leaving the topic passes and the Follow-up tracker on their own noise floors.*

*v1.18 changes: define genuinely eventful as the Tier 2 to 4 inclusion bar, a three-level operator setting in `configuration.md` (any / material / threat, default material), governing inclusion and movement everywhere a non-Tier-1 change is reported.*

*v1.17 changes: §2.2.2 added, name collisions. A tracked name that collides with a louder namesake returns a clean, cited finding about the wrong company, so the identifier now belongs in the query and every finding on an ambiguous name is tied to a domain or registration number before it is scored. Which names collide stays with `competitor-list.md`; this section owns what the run does about it.*

*v1.16 changes: the live path now requires a fetchable source, and a row recording an absence never counts toward one. §10.5 added, the low-communication competitor rules: off-site-first sourcing, a recorded fetchable mirror where the official source is blocked, the job board as a standing source, a provisional detection date where the only dated item is an aggregator refresh, and fallback Reported tagging under §2.2.1 where nothing dated is reachable, plus the undated-index dateline rule. The Evidence Registry row of the input map gains the fetchable-and-dated test, No padding gains the absence and fetchability clauses, and fetchability joins the hypotheses. The per-run evidence paragraphs are removed from §10.6: the method carries rules and open questions, and run evidence lives with the run, not in the rulebook.*

*v1.15 changes: §10 added, the sufficiency conditions (Search, Fill the gate, Weight, and a monthly-only Trend), the diagnosis order, the input map, and the skip-cost and no-padding rules. The former data-sufficiency gate name is retired and folded into §10 as the Trend condition. The Evidence Registry is a critical Search input for the digest; at a profile setup it is produced, not required.*

*v1.13 changes: §1 gate-keeper gains the qualifying-loss definition, with a user-set recency window defaulting to 12 months. §2.1 gains a time window for every watch-list item, and the regulation source rule. §3 lets unscored items be selected into the final three. §6, §7 and §9 move profile updates to a write plan at the end of the research pass, without a gate. §8 makes the deals-lost line conditional on a lost-deal source.*

*v1.12 changes: the friction rule in §2.9 corrected. A friction raises the single Axis 2 threat score rather than producing a parallel one, because any output that ranks candidates mechanically needs one number to sort on and two would make the ranking editorial by accident. Matching scoring trigger added to §3. Header version stamp removed, per the single-stamp rule now in README.*

*v1.11 changes: §2.9 gains a third evidence state, tested and confirmed absent, which is a finding rather than a gap and must be distinguishable from empty. And it gains the friction rule: archetype frictions in about-us.md are standing research questions about competitors, scored against the friction rather than against a theme watch, with an explicit bar on frictions being promoted into theme watches. No new research layer and no new source type, so a friction changing in About Us needs no edit here.*

*v1.10 changes: two rules migrated in from the weekly digest skill, where they were carried inline against the ownership rule. §2.1 gains the window definition, re-anchored to the previous window's end rather than to the run date so contiguity holds when a run slips, plus a carve-out for first public disclosure. §2.2.1 added, the absence bar, scaled to bounded versus unbounded claims rather than a flat path count, with the guessed-404 rule and the category-level precedence written in. Both now live with the method rather than with one skill.*

*v1.9 changes: §2.8 added, the bets pillar. Three mandatory tags, evidence class ranked by reversibility, conviction as what has actually been spent, and distance measured against the directions and non-goals now held in about-us.md. Bets missing a tag are excluded rather than shown partial, silence about our own direction is logged for Product rather than guessed, and a bet landing on one of Product's open questions is flagged rather than scored. The persona schema moves from §2.7 to §2.9.*

*v1.8 changes: section 1 gate-keeper rule amended to define what counts as named in an active evaluation, and to state that a single mention is a profile rather than a tier. Recorded after a company surfaced once in one deal and the rule as written would have placed it at Tier 1 on arrival. Written as an evidence test rather than a count, for consistency with the no-promotion rule in 2.6.*

*v1.14 changes: the first-run window default and the inline-prompt override named in §2.1.*

*v1.7 changes: §1 Tier 5 redefined as the platforms the category sits on, and prospect-named unknowns now trigger a profile rather than vanishing on a negative tier review. §2.5 added, corporate events, seven types carrying no talk-implement verdict and exempt from the recency filter on the event date. §2.6 added, the market lens, four already-collected inputs read at category level with two blocks that never merge and no promotion rule. §2.7 added, the persona schema, seven generic fields with instances living in About Us. §3 stops restating the theme watch list, which About Us owns, the drift that produced nine themes against eleven. §7 monthly outputs consolidated into one page. §8 unattributed losses routed to the market lens instead of being discarded.*

*v1.6 changes: §6 gate strengthened from a statement of ownership into an explicit stop, and the §9 profile-update exemption named.*

*v1.5 changes: §7 monthly reality check specified as an all-tier job.*

*v1.4 changes: §8 CRM lost-deal field names moved out to configuration.md.*

*v1.3 changes: Monthly review template shipped, data-sufficiency gate named as a rule.*

*v1.2 changes: two-axis scoring model, recency filter, source honesty tags.*

## `rules/language-guidelines.md`

*v22 changes: 🧵 marks a story. Event rows and story steps carry their grade marker.*

*v21 changes: ❗ and ➕ mark rows of the weekly digest's improvements message, since How you can improve quality today left the sheet.*

*v20 changes: one circle scale. 🔴 and ⭕ act now, 🟡 keep an eye on it, ⚪ calm, 🟢 ready. A missing setup input becomes ⭕, so ⚪ means only a calm Low threat, and the setup-only exception is gone. Legend symbols stay upright, only the words italic.*

*v19 changes: 💬 joins the header table, for the line to us in the short message. The Slack message rule defines angle and intent, and keeps the bullets on the market and the buyers.*

*v18 changes: 🔔 joins the header table, for where the short message goes, asked right after the read layer choice.*

*v17 changes: Words to avoid adds move, for what the system finds: say signal. Group replaces Tier; group tags are orange for 1 · Direct and grey for every other group. Writing a group records the three forms: 1 · Direct for values, tags and headings; group 1 in method prose; the business name on screen. Tier stays only where a store still uses its old names until they are renamed.*

*v16 changes: the database note adds Latest move graded, which grades the newest move, next to Talk/Implement, which grades the competitor.*

*v14 changes: the monthly edition is called the monthly review everywhere, replacing monthly page. The ownership rule is now pointed at `docs/design-principles.md`, where it moved from the README.*

*v13 changes: 📤 added to the section header emojis for the read layer choice at the first share.*

*v12 changes: the flame-level sentence is marked by 🔥 alone, no highlight, matching the published digests; yellow highlight stays for the monthly review's surprise sentence only.*

*v11 changes: the Notion formatting pre-flight becomes the formatting pre-flight, run before publishing to any read layer; the Notion table-of-contents reminder moves to `read-layer-adapters.md`.*

*v10 changes: ❗, ➕ and ℹ️ added to the inline markers for the first digest's How you can improve quality today table and notes, with the reason ➕ replaced 🟡.*

*v9 changes: 👋 for the setup welcome and 🗂️ for sorting competitors at the close of the first digest; 🔑 now covers every setup question, and no longer heads the readiness table, which opens the closing recap.*

*v8 changes: 🔑 and ▶️ added to the section header emojis for the setup snapshot, 🗺️ extended to the setup mirror and closing recap, with the readiness grades recorded as a setup-only exception to the inline marker colours.*

*v7 changes: the Data-sufficiency gate renamed to the sufficiency trend condition, pointing to `analysis-rules.md` §10.*

*v6 changes: Part 1 gains Sentence shape, kept separate from tone, after the compressed-line rule. Colour registers gain the red open-decision and grey closed-decision callouts, following profile template v8.*

*v5 changes: the audience pool moved out to About Us, since our readership is self-knowledge and a fork has different readers; the two craft rules that follow from having several readers stay here. 🌐 added for the market lens, after an edition borrowed the high-threat marker as a section header, with an explicit rule against reusing inline markers in headings. Corporate events exemption added to the inline marker list. Words to avoid and AI language now state that positioning-bearing vocabulary lives in About Us. Part 3 retitled from Quarterly Review to the monthly page and pointed at its template.*

*v4 changes: certainty chips added to the inline-markers table.*

*v3 changes: the emoji system moved from Part 2 to Part 1 so it governs every document type, and inline markers made an explicit mandatory pre-flight item.*

## `rules/operating-rules.md`

*v1.25 changes: §11 Resolve before research: every store a run creates on its first write (topic log, Read layer addresses, an output folder such as outputs/monthly/) is missing without stopping the run. Before, only the topic log was, so a first monthly review stopped on its own missing folder. §10.1 Weight leaves out a finding no trigger matched.*

*v1.24 changes: §11 gains Run memory and Asked about memory: operator decisions in `configuration.md` Your answers and `competitor-list.md` Not competitors, what the system learned in Evidence Registry rows of Source type `System check`, what a run did in its run record in `runs/`, shown only from the Details line or a question. §9 Old names keeps a no under Your answers; §10.2 counts quiet digests from weekly run records and restarts from any Quiet market line under Your answers; §12 reads the Installed version line of the newest weekly, flash or monthly run record that has one. §11 Write lets an output's archive stub replace its file, and §11 Read treats a tracker row whose status is `archived` as a pointer to `archive/`, never a record (`docs/data-contract.md`, Archive).*

*v1.23 changes: on the weekly digest, the low-quality label is the status block's Quality line, the update line and note are the first row of the improvements message after the result, and old names are offered there too. §10.2: a search execution failure gets one second search before it is reported; only what it does not close is shown.*

*v1.22 changes: §12 Updates. Every run but setup checks for updates at its start. When a newer version is out, the run opens with one line naming it, with the headline of the highest major version above the installed one, or of the newest, and invites the operator to say update. On update, the run walks the operator through the Getting updates steps one at a time, Claude app first, and changes no file. After a major update, a weekly digest, flash report or monthly check opens once with that version's update note from the changelog: what changed, what it gives you, what you do. Their records keep the installed version; a mission and a profile setup keep none and show the line only. The newest version is read from the repository in the plugin's own manifest, never from a fork. With no connection or equal versions, nothing shows. The check never stops a run, asks nothing and changes no file.*

*v1.21 changes: §10.2 A repeated quiet market: the number of quiet digests in a row before a proposal is a setting, Quiet digests before a proposal, 2 by default or 1. The proposal names the failed condition and its input with the run's numbers, and offers a slower rhythm, a wider watch or no change. Disclosure still shows on every thin digest. Setup and search failures do not count toward the row, and a digest below the setup test is a setup failure. Weekly digests only, once per window. The count restarts after any answer.*

*v1.20 changes: §11 the first-share message no longer mentions one-off formats. Leading with them weakens the habit of finding every edition on the read layer. A one-off format is still made when the operator asks.*

*v1.19 changes: §11 Resolve before research: a missing topic log does not stop the run. The weekly digest creates it, at `topic-log.csv` when the Data table has no row for it. §10.1 and the §10.3 input map: a topic's source and pace are good practice, shown as a fix and never counted against the setup test.*

*v1.18 changes: §11 after the read layer pick: a message on its own asks where the short message goes (Slack, Teams, another tool or nowhere), then one confirmation quotes the changed lines before the link. On a Claude Doc or a Claude Artifact, the confirmation and Share this page once are one message. Worded messages for one edition in another format and for changing where editions live. The first-share message adds one line: one edition can be asked for as a Word file or a deck, without changing where editions live. The ping line takes `slack`, `teams`, `other` or `none`; email is another tool. Copy picked in a mock session on 2026-12-07 and 2026-12-08.*

*v1.17 changes: §8 Period reads the monthly review window from `configuration.md` Settings: the previous calendar month by default, or the 30 days that end the day before the research pass when set to rolling.*

*v1.16 changes: group replaces tier. A Notion run treats a field or view under its old name as present and never adds the new name beside it. §9 Old names after an update: a run with a gate that finds an old name offers once, after the pick, to rename it in place with the new tag colours. A yes runs in the write pass, before profiles are republished; a no is kept in the run's record and not asked again. This is the only rename a run makes of what the operator set. Until the rename runs, a value is written in the form the store already uses, so a group never splits. The offer counts every profile, never a sample, and stays one short question on the sheet. In the competitor list, a yes renames only the group headings and titles.*

*v1.15 changes: §11 Adding an edition on a Claude Artifact: each output's page holds every edition as a view; a run works out the view key, stops before publishing when the edition is already there, and makes exactly two replacements on the stored page, never retyping it or creating a new artifact. A correction replaces its own edition's view. Proven on a fictional sandbox page on 2026-12-01, from a Claude project and from another session.*

*v1.14 changes: §11 Publishing profiles: on a Claude Artifact each profile is a view on one page, with its own link; the first run writes the page's own address into Copy link before handing over the link. On Notion, a run adds a missing profile field and any missing hub column to the two views before publishing, never removing or reordering what the operator set.*

*v1.12 changes: a configuration change, the read layer pick included, is quoted in the message as the changed lines in a code block; a file card alone does not show it. Found in a mechanics test run on 27 November 2026, where the pick was saved with only a file card shown.*

*v1.11 changes: §11 and the configuration rule: the data folder is `competitive-intelligence/` in the operator's Claude project, read whole by path and written in place; two items at one path stop the run with a question; `configuration.md` changes only after the operator confirms the changed lines in chat, replacing "no skill configures itself"; the read layer pick is written by the system.*

*v1.10 changes: §11 resolve before research: a misshaped store stops only the phase that reads or writes it, so a tracker only the write pass uses no longer stops the research pass. When the script and the data contract are installed with the method, the shape check runs as `scripts/check-data.py`, so a run no longer reads every profile and tracker into the conversation to check its shape. Without them, the check reads the headers as before. Measured on 26 November: reading files was a quarter of a weekly run's usage.*

*v1.9 changes: the monthly edition is called the monthly review everywhere, replacing monthly page. The ownership rule is now pointed at `docs/design-principles.md`, where it moved from the README. The monthly review's first part is called the three things and the key learnings.*

*v1.8 changes: Choosing a read layer is one message, worded as decided in the copy session of 2026-11-23: a title, one line, a table of where readers already read and the lettered choice, an access warning and the continuity line. A shared file is not offered for now.*

*v1.7 changes: §11 read layers: four supported (Claude Doc, Claude Artifact, Notion, shared file), runs read only the data folder, formatting-only adapters, a Read layer addresses collection keeps one index per output, the operator gets a link not chat text, and the read layer is chosen at the first share from one question (where readers already read), a suggestion and a table of every option, never as a blocker. A one-off format leaves the read layer unchanged.*

*v1.6 changes: §10.1 and §10.5 rule 4: the live path counts only an event date read on the item itself; search-result, aggregator, listing and page-header dates are detection dates, tagged provisional, and never carry the live path, and never place a finding in the window unless the listing is the first public disclosure. Rule 1 counts an off-site surface only for its own-dated items, and rule 5 tags a competitor with only detection dates as Reported. §10.6 records the open question.*

*v1.5 changes: §10.1 drops the 3-adjacent floor, holds unplaced names as to sort until the close of the first digest, and makes the setup test a quality label rather than a block. §10.3 moves regulation coverage out of setup: it is asked at the gate when a regulation finding needs it. §10.6 records both changes. §10.1 and §10.3 drop the target of 5 theme watches, and §10.1 keeps the empty Evidence Registry out of a first digest's low-quality line. §10.1 counts every operator-given name toward the 8, alternatives buyers already use included.*

*v1.4 changes: §10.1, §10.3 and §10.6 add theme watches to the setup test, at least 3 with a target of 5, defined in `analysis-rules.md` §3. A competitor whose group is not given counts toward the 8. The Tone row asks for a sentence close to the company's words instead of a verbatim quote.*

*v1.3 changes: §10.1, §10.3 and §10.6 raise the setup competitor floor to 8 with at least 3 direct and 3 adjacent. The §10.3 input map also counts a direct competitor placed on the operator's own call, following `analysis-rules.md` §1.3.*

*v1.2 changes: §10.1 setup Search test and the §10.3 input map follow the competitor definition in `analysis-rules.md` §1.1: the digest needs 5 competitors with at least 3 direct, replacing 3 Tier 1 and 8 companies across 3 tiers, and companies found by search never count. The change and its reason are recorded in §10.6.*

*v1.1*

*v1.1 changes: §11 Data access added, including the resolve-before-research check and the project knowledge backend for content documents, so every skill finds, reads and writes objects through the configuration Data table and the data contract rather than through one backend. §9 now names the profile collection, not a database.*

*v1.0*

*v1.0 changes: split out of `analysis-rules.md` v1.20, where these sections were already §6 to §10. Text moved unchanged and numbering kept; references to the method sections now name `analysis-rules.md`. Earlier history of these sections is in the `analysis-rules.md` version notes.*

## `skills/ci-system-setup/SKILL.md`

*v28 changes: the Evidence Registry's Source type gains `System check`. On Notion, Digest Impact Tracker's Measurement status and Digest Actions' Status gain the value `archived`, used by the archive's pointer row.*

*v27 changes: Phase 2 Part A step 6, Updates, one line: setup closes Part A by saying that the next run tells the operator when a new version is out and shows how to get it. It asks nothing.*

*v26 changes: the closing recap grades inputs 🟢 Good · 🟡 Thin · ⭕ Missing, on the one circle scale, with the symbols upright in the legend.*

*v25 changes: a name placed direct in a file with no deal behind it, answered no or skipped at the one-line confirmation, stays to sort, never direct.*

*v24 changes: Part A adds `topic-log.csv` to the data folder. The topic confirmation proposes where each topic moves and how often, read from what setup found, with no new question.*

*v23 changes: the welcome's Read more link points to `docs/using-the-system.md`, which replaces `docs/how-it-works.md`.*

*v22 changes: the plain-words table adds Signal and names the groups Group 1 to 5. The welcome and the recap say signals. The theme-watch question becomes "Where could a competitor cost you the most deals?". Text written at run time follows the plain-words table too.*

*v21 changes: Competitor Profiles gains Latest move on, Latest move and Latest move graded; both views open with the hub's columns.*

*v20 changes: Read more links fall back to the plugin's `repository` field while the System repository line is missing or still the example; setup fills that line from it when it creates `configuration.md`.*

*v19 changes: Step 0 checks the conversation is in a Claude project. Phase 1 writes the four documents into the data folder itself. Phase 2 Part A builds the data folder in the project, `configuration.md` included, and records its lines after the operator confirms. No upload, no hand edit.*

*v18 changes: the below-8 rule no longer contradicts the competitor step: setup proposes at most five companies found while reading or gathering, under the radar bar, never added without a yes; an open market-search suggestion stays a separate feature. The ownership rule is now pointed at `docs/design-principles.md`.*

*v17 changes, from Output destination: Part A adds `read-layer-addresses.csv`; Part B notes that the read layer is chosen at the first share, not at setup, and builds Notion items only then.*

*v16 changes, from Pre-fill: the website is read by what setup needs (always home, product, pricing, about, customers; when they exist solutions, comparison pages and the latest blog posts; never integrations, press, careers or changelog at setup), one page per type. A company found by setup that is not in the operator's material is proposed for confirmation only under the radar bar, at most five, own-copy names first.*

*v15 changes, from the 2026-11-23 test: the closing recap offers C. Fill the gaps first, and What we'll watch is bulleted; names found in the operator's own copy are collected for confirmation; the four-check question has a tie-break and a bare yes is the operator's call; Read more links come from the System repository address in configuration.md.*

*v14 changes, from Onboarding guidance: the welcome adds How it works, what competitive intelligence is, the weekly rhythm and the operator's weekly decision, with a Read more link to docs/how-it-works.md. The first digest offer says what the operator will receive and decide, and explains the data folder in one line. The four Phase 1 files are handed over one line each, saying what each holds and where it goes. Phase 2 shows its plan grouped in plain words, explains a misshaped tracker and configuration.md in one line each; Read more links are full repository addresses.*

*v13 changes, from the third operator tests: Competitor is the umbrella word, so every name counts toward the 8 with no upper limit, and setup sorts only direct from the rest, the alternatives question leaving setup. Theme-watch answers are kept as written, with an open "Can you tell me more?" only when unclear. "Move on" closes the current topic, not the questions. Headers are bold, options are bullets, the recap splits What you have from What your first digest needs, and What it adds becomes What you gain. Spelling checks show only when a name looks misheard; well-known products skip the website check.*

*v12 changes, from the second operator tests: the welcome states how long setup takes and shows no panel. Choices carry letters and listed items numbers; a bare number at the recap is a line to correct, never Confirm. A panel shows only to pick from a list of four or fewer. There is no question limit: the operator stops whenever setup feels long. Grades and the readiness table show once, opening the closing recap, instead of in the middle of the questions. Theme watches target 3, then one "Anything else?"; an answer given as an event or a kind of company gets one question on the spot. More competitor names are asked once; a gap shows only at the first digest step, and every count names its direct share. A list the operator hands over counts as theirs once confirmed. Topic proposals come grouped, at most four, and a topic about finding customers is accepted. The alternatives question leads with examples and checks a ticked name that looks like a competitor. Open spellings, duplicates and conflicts are gathered in one block at the recap; names made direct at the recap get their website check; recap counts are reconciled after every correction. The first digest offer names the same conditions as the digest's low-quality line. Tone reads The way you speak (tone).*

*v11 changes, from the first operator tests: the opening becomes a welcome that states the mission and lists the documents to drop, by priority. Competitors are sorted at setup only as far as the first digest needs, direct and alternatives buyers already use; every other name is sorted at the close of the first digest. The 3-adjacent floor leaves setup. The first digest can always run, labelled low quality below the setup test, and the loop ends after six questions or when the operator says it feels long. Answered items are never asked again; names are read back with proposed spellings; websites of direct names are looked up and confirmed, not asked for. Readiness becomes What your first digest needs, with the grade in its own column, theme watches as their own row, and deals, regulation and buyer details as optional rows never graded as gaps. Every message keeps its header, bold labels and italic empty fields; a pick comes before its recap; a choice always shows both the written options and a panel. The recap is shortened. Phase 1 documents are handed to the operator as files for the Project's knowledge.*

*v10 changes: theme watches join the first-digest test, at least 3 with a target of 5, asked as where a competitor move would hurt. The mirror's voice line becomes Close to your words, a sentence kept close to the company's wording and never presented as a quote. The first-digest step closes the snapshot on two choices, Run your first digest now and Fill the thin spots first, and a locked digest shows its distance with the two ways to close it. A competitor whose group is not given counts toward the 8 and is asked for its group at the recap. A direct tick resting only on an old loss is recorded as the operator's call.*

*v9 changes: Step 1.7, the guided snapshot. After intake, setup plays back one focus per message: how we read you, what your setup gets you with a readiness loop that re-grades after each addition, a closing recap that is the confirmation, and the first digest offer. Every message ends on a written next-step block with one suggested action, mirrored as an option panel where the surface has one. The competitor step, now the centre of setup, and a new topics step ("What topics we'll follow for you", with We look for and We leave out) run inside the readiness loop. Setup asks for 8 to 10 competitors in five plainly named groups, at least 3 direct and 3 adjacent, and accepts the operator's own call as a route to direct (`analysis-rules.md` §1.3). It never searches for competitors: suggesting companies the operator has not named is a separate feature. A plain-words table sets the vocabulary of every setup message.*

*v8 changes: the competitor step asks in plain words who buyers compare the operator with, then for deal material (lost deals, names prospects bring up, the sales team's view) to place each name as direct or watched. Every name comes from the operator: search never adds one, and search finds land only in the market read as companies in your space. The four checks run in the background on the operator's names and surface as at most two questions. The competitor checklist and set item become 5 competitors with at least 3 direct.*

*v7 changes: merges the two v6 lines below. Phase 1 opens files first and writes Voice; Phase 2 starts with the data folder, with Notion as Part B.*

*v6 changes (data folder), after the setup test: existing CSV headers are checked on a re-run, a read-only folder and a nothing-missing re-run have set wording, Part B builds only what Notion is used for, and Date posted is text. Phase 2 starts with Part A, the data folder: the operator connects a folder of their choice in the Claude desktop app and setup builds the contract layout inside it. The Notion items become Part B, run only when Notion is a read layer or backend, with field names from the data contract.*

*v6 changes (files first): Phase 1 opens files first. Two purpose slots plus a catch-all replace the four questions; attachments are extracted, mapped to six input families and pre-qualified silently against the first-result checklists; a voice profile is read into the new `voice.md`, a company layer that never edits Language Guidelines; gaps are filled one skippable question at a time, and each skip shows its cost at confirmation; a guided path covers no files. Language Guidelines is no longer written by setup. Frontmatter corrected to six Notion items.*

*v5 changes: Phase 2 output now ends with a required handoff, record each item's exact title in configuration.md before any other skill runs, since skills find resources by that title. configuration.md gains a title-lookup recovery rule and an example value per field.*

*v4 changes: §10 sufficiency setup check added at the end of Phase 1, inputs only, disclosing thin inputs with their cost.*

*v3 changes: route-first added, stating how the phase is chosen and what a lost conversation does. The two do-not lists are replaced by gotchas. The never section is kept, since it states the hard boundary.*

## `skills/competitive-mission/SKILL.md`

*v9 changes: keeps a run record in `runs/`.*

*v8 changes: checks for updates once the stores resolve, per `operating-rules.md` §12.*

*v7 changes: group replaces tier, and signal replaces move where it meant what the system finds.*

*v6 changes: names where method and data files are; changes `configuration.md` only after the operator confirms.*

*v5 changes: data access through the configuration Data table and `operating-rules.md` §11. The report is written as a file first, then published to each read layer.*

*v4 changes: title-lookup recovery, a configured title that finds no exact match stops and names the field and the searched value, matching configuration.md.*

*v3 changes: route-first added. Profile write-back moves to the write plan at the end of the research pass. The do-not list is replaced by gotchas.*

## `skills/competitor-profile-setup/SKILL.md`

*v13 changes: setup links its Signal history rows into stories and types events as Event.*

*v12 changes: checks for updates once the stores resolve, per `operating-rules.md` §12.*

*v11 changes: a qualifying loss is on the category in `about-us.md` or a nearby product area listed in `configuration.md` Settings, per `analysis-rules.md` §1.3.*

*v10 changes: group replaces tier, and signal replaces move where it meant what the system finds. It reads operating-rules §9 for the form a value takes while a store still uses old names.*

*v9 changes: a new profile on a Claude Artifact is one more view on the profiles page, and gets its latest-move fields from its latest move.*

*v8 changes: names where method and data files are; changes `configuration.md` only after the operator confirms.*

*v7 changes: Tier placement adds the operator's own call as a route to Tier 1, following `analysis-rules.md` §1.3.*

*v6 changes: data access through the configuration Data table and `operating-rules.md` §11; profiles, registry and employee records are written to whichever backend each is configured on.*

*v5 changes: title-lookup recovery, a configured title that finds no exact match stops and names the field and the searched value, matching configuration.md.*

*v4 changes: §10 sufficiency check added before the tier gate, with the profile conditions Search, Fill the gate and Weight.*

*v3 changes: route-first added. The gate-keeper rule now names the qualifying-loss definition in analysis-rules.md §1, with the recency window as a user setting, default 12 months. The do-not list is replaced by gotchas.*

## `skills/monthly-reality-check/SKILL.md`

*v24 changes: Step 6 links rows into stories, older ones included, and reads stories as evidence for bets. The market lens lists stories that built and market stories, and the run record's Log counts market stories. Step 8 writes the Story cells and `Story:` rows.*

*v23 changes: Step 9 says which line comes first when fewer than five learnings survive, that the case for and against lives in Why this one and the weak line (no seventh field), that in-period group 1 corporate events show after the scored learnings and do not count toward five, that the Quality line uses the weekly words and names one reason in a fixed order, and gives the pick question for three or fewer learnings. Source: three blind monthly runs on frozen November evidence, 9 December 2026.*

*v22 changes: keeps a run record in `runs/`; the one-time look-back is an Evidence Registry `System check` row, and `System check` rows are never cleaned as broken sources. Phase 2, Step 7 moves what is older than the archive window to `archive/`, after distribution: a decision block that says where it goes and links the FAQ, moved only on the operator's answer, then a result block. On disk, `scripts/archive-data.py` makes the move. Direct competitors to recheck and the trend condition read `archive/` for the part of their window older than the archive window.*

*v21 changes: equal threat scores follow the weekly digest's tie-break.*

*v20 changes: checks for updates once the stores resolve, per `operating-rules.md` §12.*

*v19 changes: What this run learned asks about a tracked company whose identity changed, worded as in the weekly digest. Step 6 searches every company for sales, mergers and renames over the month and runs the one-time look-back; the market lens reads them as Who owns whom.*

*v18 changes: Step 7 adds Direct competitors to recheck, read against the lost deals of the whole recency window, not only the month's pull, per `analysis-rules.md` §1.3: an evidence entry whose latest qualifying loss left the recency window is proposed for a move down, and an operator's call with no loss or evaluation for a full window is flagged. The sheet carries them as a block, each asking keep or move; answers run in the write pass and the working record keeps them. A keep on a proposed move down records the entry as the operator's call, dated the day of the answer. Skipped with no lost-deal source.*

*v17 changes: the review's post options follow the digest's: three angles, the 💬 line in the operator's intent, and the intent line under the options. They are named after the tool where readers get pinged.*

*v16 changes: at the first share, the ask to share a new Claude page is part of the read layer confirmation, per `operating-rules.md` §11 After the pick.*

*v15 changes: Step 1 takes the period from the monthly review window setting, calendar by default, and the sheet's period line names both dates and the setting. The review's opening context states the window, and `monthly_check.py` fails a review without that line.*

*v14 changes: group replaces tier, and signal replaces move where it meant what the system finds. What this run learned offers to rename old names, as in operating-rules §9.*

*v13 changes: Step 5 adds the review on a Claude Artifact as one more view on the monthly review's page, stops when the month's review is already there, and checks parity on that view only.*

*v12 changes: the write plan rewrites the latest-move fields from the profile's latest move.*

*v11 changes: names where method and data files are; a cadence mismatch or a missing value is proposed as a corrected line and written once the operator confirms.*

*v10 changes: the monthly edition is called the monthly review everywhere, replacing monthly page; its first part is called the three things and the key learnings.*

*v9 changes, from Monthly trend output renders to both destinations: Step 5 publishes through each read layer's adapter, under the monthly review's index from the Read layer addresses collection, reads back, checks parity with the weekly digest's script and hands over the link the Slack options use; with no read layer set it asks per `operating-rules.md` §11 at the first share.*

*v8 changes: Settings to check becomes What this run learned, worded for the operator, to match the weekly digest.*

*v7 changes: data access through the configuration Data table and `operating-rules.md` §11. The review is written as a file first, then published to each read layer.*

*v6 changes: wire the eventfulness bar, a Tier 2 to 4 competitor's change is reportable only when it clears the bar in `configuration.md`, defined in `analysis-rules.md` §1.*

*v5 changes: title-lookup recovery, a configured title that finds no exact match stops and names the field and the searched value, matching configuration.md.*

*v4 changes: §10 sufficiency check added before the gate, covering search execution, Fill the gate, Weight and the monthly-only Trend condition. The former data-sufficiency gate renamed to the sufficiency trend condition, pointing to §10.*

*v3 changes: the research pass writes profiles through the write plan at its end, before the gate and without waiting for it. Bets reading is top tier by default and extendable by user setting. The lost-deal pull runs only when a lost-deal source is connected. Gotchas and the check script replace the do-not list.*

## `skills/weekly-digest/SKILL.md`

*v39 changes: Step 7 links each new Signal history row to its story and types events as Event, through the write plan, with the story's `Story:` row. Phase 3 names a story that became visible this run, at the level You decide when ready, with Not a story as the way out. `scripts/check-data.py` accepts `Story:` System check rows, Notes `Steps N, first [date]` with N of 2 or more.*

*v38 changes: the health line names what is missing in a fixed order (setup inputs, a research pass that stopped early, groups, sources, the identity look-back, then the time covered), and the Details Quality line gives the first of them as its one reason. The check script reads Signal history rows dated to the month (2026-10) as well as to the day, so the latest-signal check no longer skips them.*

*v37 changes: keeps a run record in `runs/` (sheet, answers, log), reads radar counts and look-backs from Evidence Registry `System check` rows, answers from Your answers in `configuration.md` and Not competitors in `competitor-list.md`; a not a competitor answer stops a name showing on the radar; Step 2 no longer reads earlier records for source proposals. A weekly digest and a flash report never read `archive/`. An archived edition's stub still counts toward the digest number.*

*v36 changes: the run does the core job first. The pick sheet shows a status block (window, read, not read, quality), the signals and the pick question, nothing else. After the yes, the hook message (the post options) comes first, then the digest and the chosen post in one result message. Every improvement waits for one message after the result: the setup gaps, unread sources in detail, radar names, decisions, source proposals, names to sort and the update line, as rows of the improvement matrix. Versions, closing lines and log notes stay in the run's record. The digest file is plain Markdown, never HTML tags; the check script fails on them, and on improvement blocks left on the sheet. New Step 5.1: no pick list before the search is complete; a search that stopped early sends one status message and resumes where it stopped (routing: search resume). A gap caused by the search (a direct competitor with no dated item, a named source not read, a group not scanned, fewer than four signals) gets one targeted second search before scoring, most important gaps first; the sheet shows only the gaps still open after it. The sheet opens on a title that says the task ("Pick three signals to lead digest #[N].") and one health line; the four-line readout shows only when the operator replies "details". A store found at its usual path with no Data table row is used without a question before the search; saving it is a row of the improvements message.*

*v35 changes: Step 9 says how many candidates show (the first five scored, a 1 or 2 only to reach four, then group 1 corporate events, Positioning aside) and gives a tie-break for equal scores. How you can improve quality today gains a ❗ row for a group 1 company with no live path, which never opens the low-quality warning. Source: the scoring baseline of 9 December 2026.*

*v34 changes: a regulation topic (laws, rules, standards, licences) with no source gets a source search in Step 3, repeated each run until the operator picks sources: up to four sources, one per kind, each opened and kept only when an item clears the noise floor within its look-back (three months, twelve for an official body, which counts through one dated item that opens when its list needs a browser; a quiet official body reads as quiet, not unread), asked after the pick as one short block per topic, titled Better sources for the topic (use all, use some, or not now, which asks again next run; the wide search always keeps running). Open search keeps running until the answer. Court decisions, public tenders, official statistics, analyst rankings, patents and trademarks stay on the wide search. A gotcha.*

*v33 changes: checks for updates once the stores resolve, per `operating-rules.md` §12, a Flash Report included. An update line or note opens the run's first message, above the candidate sheet.*

*v32 changes: the gate sheet legend keeps its symbols upright, only the words italic. The parity check reads such a legend.*

*v31 changes: What this run learned carries a reference changed decision per company whose identity changed (`analysis-rules.md` §2.2.3): absorbed (merge, keep both linked, or keep as is), renamed, or domain lost. Fixed letters, with *(your setting)* marking the setting's option, and what each answer writes. A decision past the three waits and the company is still not quiet. Step 4 checks every opened website for signs. A gotcha on old names and lost domains. Step 2 reads which companies already had the one-time look-back, and Step 4 runs it for the others; a change found late says so.*

*v30 changes: Step 2 counts the quiet digests in a row from earlier run records. When the market has been quiet for as many digests in a row as `configuration.md` sets (2 by default), What this run learned carries one numbered decision, first among the decisions: run less often, widen the watch with a source for a topic or more competitors, or keep it as is. Never on a first digest; asked with the sheet when fewer than three candidates exist. The run's record notes whether the market was quiet, once per window, and the count restarts after any answer.*

*v29 changes: Step 3 opens the sources a topic names under Where it moves before any open search on it. A named source the run could not read is named in What this run learned, like an unread registry source; an address found for a source named without one is offered there to add. The topic log's Sources says when a signal came from the topic's named source. A source counts as unread for the window when it could not be opened, needs a browser to load, or returned only copies older than the window; a source with one page per tracked item is read page by page. The topic pass now points to the watch list's How to use section, whatever its exact title.*

*v28 changes: the three Slack post options are three angles on the same signals, with bullets on the market only. The 💬 line follows the Short message intent in `configuration.md`, asked under the first short message and offered for one edition under every later one. Read more is a link on the words. The closing line is optional. No options when readers get pinged nowhere. No trend option when the signals share no pattern. Who it touches needs a team list in About us. The options are named after the tool where readers get pinged: Slack, Teams, or post options for another tool.*

*v27 changes: the topic pass logs each topic's results, findings, signals, sources and picks to the topic log. Every weekly run checks each topic and names at most one cause, in order: no source (search found nothing twice), too broad (findings but no signal over the quiet window), quieter than its pace (no signal for twice the pace, never fewer than 4 runs), or never picked (signals but no pick in 8 runs). A cause is one numbered decision in What this run learned, worded with its fix. The answer is written to the log, and `watch-list.md` changes only on the operator's yes. A missing source or pace shows as a fix in the improve table. Every weekly run logs, a Flash Report included. A same-day rescan updates the day's row and keeps an answer already given. A flag that does not fit in the three decisions waits for the next run.*

*v26 changes: at the first share, the ask to share a new Claude page is part of the read layer confirmation, per `operating-rules.md` §11 After the pick.*

*v25 changes: a not sure answer to a radar name writes nothing to the list, as only the operator's yes adds a company; the name stays on the radar. Step 7 no longer needs to skip radar names.*

*v24 changes: each New on your radar name is asked about once per run, after the gate, with the method's groups, not sure and not a competitor. The answer is written to `competitor-list.md` on the pick, with the changed lines shown. A name asked there is left out of the sort message at the close of the same run. "To watch" is no longer offered as a group, there or in What this run learned.*

*v23 changes: the Read more links on the first-edition sheet point to `docs/using-the-system.md` (the codes) and `docs/faq.md` (memory), since the FAQ left the README.*

*v22 changes: the gate sheet and the low-quality line say signals, and text written at run time on the sheet says signal and group too; the latest-signal fields and Group replace the latest-move fields and Tier, and the check script reads the old names too. What this run learned carries one numbered decision to rename old names, worded on the sheet, and a yes runs first in the write pass. Orientation reads whether an earlier run recorded an answer to the rename offer. Words carried over from an earlier digest stay in quote marks.*

*v21 changes: the check script's payload mode takes `--whats-for-us`. With the line on, a page without it fails, and so does a check run without the team list.*

*v20 changes: Step 6 adds the edition, digest or flash report, on a Claude Artifact as one more view on the output's page, stops when the edition is already there, and checks parity on that view only. The check script's `--view` takes an edition's view key as well as a competitor identifier.*

*v19 changes: What this run learned names every registry source the run could not read, with the reason in plain words, so an unread source never passes as a quiet competitor. The block now also shows when its only news is an unread source.*

*v18 changes: the check script's parity mode takes `--view` to check one profile view on a Claude profiles page, compares the latest-move fields on Notion, and fails when they differ from the newest Signal history row. The write plan rewrites those fields on every changed profile. Parity reads frontmatter keys as field names or in snake_case.*

*v16 changes: Read more links fall back to the plugin's `repository` field while the System repository line is missing or still the example.*

*v15 changes: names where method and data files are; competitor placements at the first write run are written to `competitor-list.md` on the operator's pick; configuration changes only after the operator confirms.*

*v14 changes: parity mode reads tables cell by cell and closes a line at a toggle title, a quote block and a callout, so a one-line page or a table cell holding a legend separator no longer fails a matching render; legend lines are compared without list markers, quote markers or bold. The embedded copy is synced.*

*v13 changes, from Digest renders to both destinations: Step 6 publishes through each read layer's adapter, under the output's index from the Read layer addresses collection, checks parity against the source, and hands over the link the Slack post uses. The check script gains a parity mode (headings, scores and legend lines, in order); the embedded copy is synced. View counts are manual entry on every read layer.*

*v12 changes, from Output destination: the digest publishes through each read layer's adapter, and when no read layer is set and the operator chooses to share, it asks for one per `operating-rules.md` §11 first, showing the edition in the conversation until then.*

*v11 changes, from the 2026-11-23 test: the warning shrinks to one line with the counts; How you can improve quality today becomes a two-column table (what's missing, what you do), with ➕ rows only when a gap weakened a finding; What this run learned asks at most three numbered decisions after the pick; New on your radar shows companies found that are not on the list, with seen N times counted from previous run records, under the radar bar in `analysis-rules.md` §1.1; a corporate event's Score reads not scored; Steps 3 and 4 carry the topic-first and identifier rules; Read more links are built from the System repository address.*

*v10 changes, from the first-digest review and Skip-aware setup: a candidate weakened by a missing setup input carries one italic note naming that input and what adding it changes for this finding. A low-quality run opens with a warning block (⚠️ title, italic line, one bullet per condition not met marked ❗ critical correction or ➕ good practice with an explicit comparison, a legend, the caveat alone in italic, a divider). A first digest drops the window line for a title with its scan dates, adds ℹ️ the 12-month note, what was read with every topic named, How to use this sheet (signals, the editor in chief's role, share), the pick line and a legend of the codes with a Read more link. Candidates open with a bold title and are separated by dividers; the window position is italic. Escalated follow-ups is left out with no previous digest. The write plan leaves the sheet for one We're building your memory line linking the README FAQ; what the run learned against the setup is shown as What this run learned, before How you can improve quality today, whose fixes are written as the operator's own tasks. A first digest closes on What do you want to do next?, with Improve quality today, then run a new scan, or Finalize your first edition and share it with your team; Step 10 says what each does to the gate. digest_check.py accepts bold labels and titles, and a first digest's title with its 12-month note in place of the window line; the embedded copy is synced.*

*v9 changes: a run below the setup test opens its candidate sheet and its published digest on a low-quality line naming what is not met. A regulation finding with no coverage status is scored as not covered and the status is asked at the gate. The first digest's low-quality line leaves out the empty Evidence Registry. The first write run closes by asking the operator to place the competitors setup left to sort, with what the run found on each.*

*v8 changes: data access through the configuration Data table and `operating-rules.md` §11. The digest is written as a file first, then published to each read layer, which is where readers go and what the Slack post links.*

*v7 changes: wire the eventfulness bar, a Tier 2 to 4 competitor's change is reportable only when it clears the bar in `configuration.md`, defined in `analysis-rules.md` §1.*

*v6 changes: the write run opens with one block carrying the confirmed three and the writing-layer versions line, per eval-set S4.1. The versions statement moves from a before-drafting rule in Step 2 to part of the run's first output in Step 1.*

*v5 changes: title-lookup recovery, a configured title that finds no exact match stops and names the field and the searched value, matching configuration.md.*

*v4 changes: §10 sufficiency check added before the gate, covering search execution, Fill the gate and Weight.*

*v3 changes: profile writes move to the write plan at the end of the research pass, without a gate. Route-first is stated in every skill. A fresh research pass replaces rebuilding the sheet from profiles. Gotchas and the check script replace the do-not list. The What's for us line is optional and off by default.*

## `templates/competitor-profile-template.md`

*v16 changes: Signal history gains a Story column and the Event type. A Stories section (🧵) shows each story with three steps or more, on every form.*

*v15 changes: a Signal history row dated only by month or year never counts as the newest, for the latest-signal fields.*

*v14 changes: group replaces tier, and signal replaces move where it meant what the system finds.*

*v13 changes: the positioning block names one descriptor when nothing changed: "unchanged since [date]". The profiles hub shows Latest move graded, the newest move's grade, and three latest-move fields carry it on every read layer; Talk/Implement stays on the profile, off the hub, until its method is defined.*

*v12 changes: the profiles hub section: two orders, both sorts, each row linking to its profile, latest move from Signal history or, on Tier 5, the newest dated event. A Tier 5 entry carries a threat score only when the operator set one.*

*v11 changes: the template names elements only; Notion syntax moved to `read-layer-adapters.md`. Header facts are fields of the profile file. The closed decision callout is grey on every tier. Where we win is a green callout. Grade is text, not a chip.*

*v10 changes: a continued or escalating tracked move is not re-gated by the eventfulness bar.*

*v9 changes: wire the eventfulness bar, a Tier 2 to 4 competitor's change is reportable only when it clears the bar in `configuration.md`, defined in `analysis-rules.md` §1.*

*v8 changes: reality check gains one thesis line per gap, in option C form. Decision callouts added, red when open and grey when closed. Bets reading added as an optional section, top tier by default and extendable by user setting, using the tags in analysis-rules.md §2.8. Signal history moves to a Working record toggle. The At a glance brief and the reader model are not yet in this template and are logged for later.*

*v7 changes: the medium form gains the changelog as a standing section, numbered 0 so the existing section numbers do not shift. It was already present on live medium-form profiles and absent from the template, which is the wrong way round for a rule.*

*v6 changes: the Reality check rule cut to four elements, one grey line naming the divergence, chipped source links, a one-clause verdict and nothing else, after a rehearsal showed the prose claim-and-evidence lines duplicated what the chips and links already carried. Coverage limits and speculation moved out to Open questions. The rendering checklist split into two checks, renders and complies, with the compliance pre-flight reported item by item rather than assumed, after a profile shipped rendering correctly and breaking most of the formatting rules.*

*v5 changes: Signal history became one table on every profile, all tiers, with a closed eight-value Type column carrying corporate events and positioning changes, and an empty Grade on the seven non-Signal types. Positioning block added to What they claim, two press fields with the gap between them as the finding. Section 5 renamed from a company-specific name to "Where we win", so a fork does not inherit our name as a heading. Medium form gained Signal history as a sixth section. Read-back rule extended to cover timeouts.*

*v4 changes: one-date trust rule; title-pair rule; chip grammar; reality check moved to second position; top-5 tables with older rows in a toggle; certainty chips; reader-facing vs internal rule; good-at / fall-short structure; rendering checklist.*

*v3 changes: Short shape replaced by five-section Medium form.*

*v2 changes: header table removed from body. Emoji headers per section. Inline markers mandatory.*

## `templates/digest-template-structure.md`

*v9 changes: a story line under any signal that is a step of a visible story. A visible story's new step escalates its follow-up row.*

*v8 changes: group replaces tier, and signal replaces move where it meant what the system finds.*

*v7 changes: the monthly edition is called the monthly review everywhere, replacing monthly page.*

*v6 changes: the 🔥 sentence carries no highlight.*

*v5 changes: elements are named, never drawn; each read layer draws them through `read-layer-adapters.md`.*

*v4 changes: wire the eventfulness bar, a Tier 2 to 4 competitor's change is reportable only when it clears the bar in `configuration.md`, defined in `analysis-rules.md` §1.*

*v3 changes: added a note on where Topic 3 and 4 findings land, since `watch-list.md` grew to four topics after this document was last touched and only two of them had a named section. "Reality Check output" corrected to "the monthly page," the older document type this file hadn't caught up to. Header stamp removed, this file carried both a header and a footer stamp, the exact drift the one-stamp rule was written to stop.*

*v2 changes: emoji headers specified per section, which they previously were not in this document. Inline markers written in as mandatory. Section names fixed to one canonical form each after digest #9 drifted on two of them.*

## `templates/evidence-registry.md`

*v2.3 changes: the System check type also holds each story with its step count.*

*v2.2 changes: Source type `System check`, not a source: the one-time identity look-back and the radar names with their seen counts.*

*v2.1 changes: a review site that does not cover the category is recorded once as a category finding rather than as one row per company, and Gartner Peer Insights added as a review base. Also recorded: a document change that names a database field is not done until the database has the field, after the v2.0 source types were declared here and never added to the live select.*

*v2.0 changes: all per-company URL tables removed. This file is now method only, and the live database is the sole authoritative source for addresses. Four source types added: positioning descriptor, review-site category, public company register and partner-facing surface. Date traps found in earlier runs written in as standing rules rather than left in a working record. Careers and pricing rows extended to name the infrastructure-versus-experience read they support.*

## `templates/flash-report-template.md`

*v8 changes: the story line under a finding that is a step of a visible story, and section 5 reads a company through its story.*

*v7 changes: group replaces tier, and signal replaces move where it meant what the system finds.*

*v6 changes: the monthly edition is called the monthly review everywhere, replacing monthly page and the leftover quarterly review.*

*v5: remove a real name from the v2 footer line, anonymization.*

*v4: wire the eventfulness bar, a Tier 2 to 4 competitor's change is reportable only when it clears the bar in `configuration.md`, defined in `analysis-rules.md` §1.*

*v2: strategy brief added as a standing section after reader feedback.*

*v3: emoji headers specified per section, which they were not in v1 or v2, and inline markers written in as a mandatory list. The original omission is why the first edition improvised its own symbols.*

## `templates/operator-message-blocks.md`

*v0.2 changes: the status block, the decision block, the Details line and the improvement matrix are in force, since setup, the weekly digest and the monthly check already use them; the rest, and the M rules they follow, stay draft until reviewed.*

## `templates/monthly-review-template.md`

*v1.9 changes: the market lens gains Stories that built, with market stories first.*

*v1.8 changes: the market lens ends with Who owns whom, the month's sales, mergers and renames of tracked companies and the trend they show.*

*v1.7 changes: the working record holds the direct competitors to recheck, with the operator's answers.*

*v1.6 changes: Section 1 added. The context line opens with the window the review covers, with both dates and the setting.*

*v1.5 changes: group replaces tier, and signal replaces move where it meant what the system finds.*

*v1.4 changes: the monthly edition is called the monthly review everywhere, replacing monthly page.*

*v1.3 changes: elements are named, never drawn; each read layer draws them through `read-layer-adapters.md`, and the Notion mirror is gone. The yellow highlight stays the one allowed highlight.*

*v1.2 changes: wire the eventfulness bar, a Tier 2 to 4 competitor's change is reportable only when it clears the bar in `configuration.md`, defined in `analysis-rules.md` §1.*

*v1.1 changes: header stamp removed, this file carried a "Created" date at the top and a full version stamp in the footer, identified during the September rework review as the same drift the one-stamp rule exists to prevent.*

*v1: first written definition. The review had existed as a Notion page since August 2026 with no mirror in Project knowledge, and the Theme Watch matrix had no definition anywhere at all, existing only as produced output inside a working record. Drafted against the real August 2026 edition rather than from scratch, so the shape that already worked is preserved. Two sections are genuinely new: the market lens, and the working record as a toggle rather than a sibling page.*

## `templates/read-layer-adapters.md`

*v14 changes: Group replaces Tier on every read layer, with 1 · Direct orange and every other group gray; the views are Threats and By group; the hub columns are Latest signal on, Latest signal and Latest signal graded.*

*v13 changes: Claude Artifact, output page: the weekly digest, the flash report and the monthly review each open on a hub listing every edition, with each edition a view reached by `#` and its view key; the earlier editions are no longer folded under the newest. Working page in `docs/examples/groundline-digest-page.html`.*

*v12 changes: the profiles hub and every profile live on one Claude page, as views reached by `#` and the competitor identifier; each view opens at its top and the page never scrolls Claude's outer page; the first run writes the page's own address into Copy link; styles carry no external fetch; source links open in a new tab, and where the viewer blocks that, a click copies the link. The hub and both Notion views show Latest move on, Latest move and Latest move graded in the same order; Talk/Implement leaves the hub and the views.*

*v10 changes: competitor profiles on a Claude Artifact live in one artifact, the hub as its front page and one page per profile inside it, shared once.*

*v9 changes: Profile fields name every field on the Claude profile page; the Signal history Grade cell stays text; profile chips are compared as words.*

*v8 changes: the profiles hub row, the Claude profile page note (Copy link, Copy profile, folding tables), tier and threat tags per read layer, and competitor profiles as the exception to one page holding every edition.*

*v7 changes: competitor profile rows: chip (inline code on Notion only), green and yellow callouts, title-pair, quote block with a title-pair, bold heading, profile fields; the Notion toggle and empty paragraph follow the current format.*

*v4 changes: rows for the monthly review's source block, numbered lists and the working record toggle.*

*v3 changes: the seven cell colours named, Claude Doc layout written as one ordered list, multi-line callouts, the test note no longer reads as if quote blocks were current.*

*v2 changes: Claude Doc callouts become one-cell tinted tables; the flame-level sentence carries no highlight on any read layer.*

*v1 changes: first version, from Output destination and Digest renders to both destinations. Four read layers, one row per element named in the templates and the language guidelines.*

## `templates/slack-message-template.md`

*v7 changes: in the weekly digest, the intent ask and the intent lines wait for the improvements message after the result, and the paste tip sits under the final post. The hook shows the options only.*

*v6 changes: the short message has three goals: interest, value without a click, a conversation. The three options are three angles (what happened, the trend, what buyers will hear), and bullets never talk about us. One 💬 line links the market to the company, in an intent the operator sets: none, who it touches, question (default) or action. The intent is asked under the first short message, and the others are offered for one edition under every later one. Read more is a link on the words, never a raw address. The closing line is optional and no longer what makes options differ. Thread replies are named the signal that matters most in analytics. Decided on 8 December 2026, on a past edition rewritten in each version. The drafts are named after the tool where readers get pinged.*

*v5 changes: the monthly edition is called the monthly review everywhere, replacing monthly page.*

*v4 changes: the link and the view counts point to the read layer, whichever it is.*

*v3 changes: the optional 🌟 What's for us line added, off by default and set by the user. Its shape and its single-action rule follow the decision recorded on the product board.*

*v2 changes: the fixed-structure example itself used an em dash, two sections above this file's own no-em-dash rule. Corrected, and the title format brought in line with the comma convention used everywhere else since. Version stamp added, this file had none and had gone untouched since August 13, the oldest of the reference files by three weeks.*

## `docs/design-principles.md`

*v1.3 changes: group replaces tier, and signal replaces move where it meant what the system finds.*

*v1.2 changes: the configuration rule now says a skill writes `configuration.md` only after the operator confirms the changed lines in chat; the source of truth is the data folder in the operator's Claude project.*

*v1.1 changes: the configuration rule now says the human owns the configuration, built by hand or in a conversation with Claude.*

*v1.0 changes: first version. Beliefs and the operator and system roles taken from the product vision; one home per content, no hardcoded IDs and keeping the layers in step moved here from the README.*

## `docs/data-contract.md`

*v1.11 changes: the Signal history columns are named, with Story. A third System check, `Story: [name]`, keeps a story's step count through the archive. Your answers gains Not a story.*

*v1.10 changes: Run memory added: one home per fact (settings, Evidence Registry `System check` rows, a run record per run in `runs/`), with the run record's parts. Archive added. What archives and what never does, per object; a six-month window the operator can change in `configuration.md`; `archive/` at the same paths in the same format, nothing deleted; one summary line left in each live file; weekly digests and flash reports never read it; the move happens in the monthly review's write pass on the operator's yes. Size notes the archive.*

*v1.9 changes: the Topic log collection, keyed by run date and topic, kept in files on every backend. Fields: run date, topic, results, found, signals, picked, sources, cause, operator choice.*

*v1.8 changes: Competitor Profiles field Tier becomes Group, Tier rationale becomes Group rationale, and Latest move on, Latest move and Latest move graded become Latest signal on, Latest signal and Latest signal graded. A new Renamed fields table lists the old names, which the checks and skills still read. The body section list names Changelog since last scan, as the profile template does. Renamed fields no longer says values do not change: the group values change too. The first run with a gate offers to rename old names in place. Old values include a bare 1 to 5 and Tier N with a name. In the competitor list, group headings and group titles count as old names. Its other text stays as written. Until the rename runs, every skill writes the store's own form.*

*v1.7 changes: on a Claude Artifact, an edition row's Address is the page address plus `#` and the edition's view key.*

*v1.6 changes: a profile row's Address on a Claude Artifact is the link to that profile's view. Competitor Profiles gains three derived fields, Latest move on, Latest move and Latest move graded, never required for a well-shaped profile. Frontmatter keys may be field names or their snake_case form.*

*v1.4 changes: the default data folder is `competitive-intelligence/` in the operator's Claude project, created by setup, read whole by path, written in place; content documents live there and change on the operator's confirmation; Language Guidelines ships in the plugin.*

*v1.3 changes: the monthly edition is called the monthly review everywhere, replacing monthly page.*

*v1.2 changes: four read layers (Claude Doc, Claude Artifact, Notion, file), one template source with formatting-only adapters and a parity rule, a Read layer addresses collection so each output keeps one index page, and a one-off format that is never a read layer.*

*v1.1 changes: field lists taken from the real stores, with read-layer fields named after the read layer, not the tool. Content documents get a Data table backend, project knowledge.*

*v1.0 changes: first version in the repo. The default source of truth is a local data folder; Notion becomes the first read layer and an optional backend.*
