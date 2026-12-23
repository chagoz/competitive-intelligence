# Change history of the method files

*Each rule, skill and template file, and the data contract, keeps only its current version stamp. A run then does not re-read past changes every week. The changes themselves are kept here, by file, in the order each file kept them. [`CHANGELOG.md`](../CHANGELOG.md) tells the same story in plain words, by month.*

## `rules/analysis-rules.md`

*v1.45 changes: §2.2.3 the bought question marks no option; neither way is applied without an answer.*

*v1.44 changes: §3: corporate events are not scored on threat, and still carry Talk or Implement (§2.5). The old line said neither axis.*

*v1.43 changes: §2.5: every Signal history row carries Talk or Implement, corporate events included: in effect is Implement, announced for later is Talk, Positioning is Talk; a corporate event keeps an empty Threat.*

*v1.42 changes: §2.2.3 the bought question suggests merging into the buyer; neither way is applied without an answer.*

*v1.41 changes: a group of signals (a Theme Watch row, a story, a summary item) takes Talk or Implement only when its signals agree, none when mixed; the since-last-cycle column says New signal for a theme no earlier edition holds.*

*v1.40 changes: readers see two Follow-up words, Open and Closed; the callout is named What's for us; a quiet or unconfirmed direct competitor gets a row under Other competitors, not the quiet line.*

*v1.39 changes: "changed" or "changes", never "moved" or "moves", for what a competitor does (the avoid list).*

*v1.38 changes: §2.5 names the Signal history column Talk/Implement, formerly Grade.*

*v1.36 changes: §5 Who decides: the system chooses who to follow, only people confirmed on a public source, and shows the list on request.*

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

*v46 changes: M18 points to the skill `skills/reply-rule`, not to `CLAUDE.md`.*

*v44 changes: M8 check: a sentence saying what the system did fails anywhere in it, as scripts/check-messages.py checks.*

*v43 changes: the 📤 row covers where the digest lives, asked once after the first digest's pick; the 🔔 row is gone, since the short version asks nothing about a tool. 📣 is the short version, ready to paste; 🛠️ also opens the three things to set up after the first digest; ▶️ also schedules the weekly run; 🏢 also hands over dig deeper's profiles. M14 lists where the digest lives as a decision made now, in place of choosing the post and sharing a page. M15 says the matrix opens from the inputs item after the first digest. M16 leaves out of the 80-word cap the edition a weekly digest with only here shows in its result. Decided by the owner on 20 December 2026. 🗂️ is the names-to-sort message opened from the improvement matrix. After the rule and cold-read reviews of the fourth run, 20 December 2026: 📰 also titles the short version's post, which names the digest as its page does, so 📡 is no longer used. After the reviews of the fifth run, 20 December 2026: 🎯 also heads the weekly pick sheet's title; 🏢 also says dig deeper's profiles are building; AI language: a competitor's label for its AI, such as "agentic", is never ours. After the owner's review of the first digest replay, 21 December 2026: 🛠️ also heads the four things to set up and the tasks on your own data; ⚠️ also marks a page only the operator can open for now, and a warning before editions move; the Slack message rule ends a post on Read more and the address; M15 says the tasks on your own data open from their own item.*

*v42 changes: M10 options are never marked, with no suggested, recommended or your-setting tag and no label set apart in bold; when nobody answers, the run takes a quiet default, never shown as a suggestion. M13 a thin week's keep question marks no option either. Decided by the owner on 20 December 2026. `scripts/check-messages.py` fails a mark on an option or a pick candidate, in brackets or not, such as "Keep, suggested" or "← recommended". THE EMOJI SYSTEM: 🗺️ also heads setup's topics as kept, 💾 setup's files handover, 🏗️ setup's data folder line. After the rule and cold-read reviews of the fourth setup run, 20 December 2026: M10 says a typed reply is the answer, never an option, so no option reads "Type ...", a skip option says what skipping does, and the cost of skipping sits on the line under the question, before the choice; `scripts/check-messages.py` fails a label opening on "Type". 🗺️ also heads setup's open items message when it asks nothing. After the reviews of the fifth setup run, 20 December 2026: that open items message is no longer sent, so 🗺️ no longer lists it.*

*v41 changes: the corporate event exemption is gone: every Signal history row carries 🗣️ Talk or 🔧 Implement, whatever its type.*

*v40 changes: M4 lists checks and read-backs that passed among what a message never says; M18 says the reply is the message, start to end, in every conversation, read by Claude in the project's `CLAUDE.md`.*

*v39 changes: M14 puts saving and publishing profiles with the things the system decides and tells in one line after the fact.*

*v37 changes: the 🛠️ row reads Small fixes for a better next run, and M15's fold line reads "3 more fixes".*

*v36 changes: Part 3 gains Working record, plain words: the record is written for the reader, its three renamed parts are Not kept this month, Dates to read with care and What this month did not read, and Candidates not selected, Date traps found and Coverage gaps are retired. Each item is a bold title, then one or two plain lines, with no For and Against labels and no names of research steps or stores. A part with nothing to show is left out, and each thing is said once.*

*v35 changes: the 🎯 row names the headings that follow the count, Two things or One thing to remember, and the monthly review's The three things.*

*v34 changes: 🏗️ also opens the stop of any other skill run before the data folder is built, and ▶️ the stop of one run before setup is done.*

*v33 changes: M10 labels may be one to five words, each clear on its own, and the no-colon line is gone; the title emoji comes from the emoji list. THE EMOJI SYSTEM adds 📉, 📭, 🩹, 🧩, 🔗, 🎚️ and 🏷️ for the questions a run asks, lists 🏢, 🛑, 📣, 📰, 🛠️, ⏸️, 👥, 💾, 📦 and 🔁 already in use, and widens ✏️ to renamed labels. A check fails an unlisted emoji on a message title or an update headline.*

*v32 changes: Medium is never a level word. Write Moderate. Never stored lists the words a new edition or a new-form profile never holds, read by `scripts/check-data.py`: Prepared by, a signature line, Medium as a level. Each one found is a TO FIX line with its fix, never a stop.*

*v31 changes: failures that share a reason share one line, the reason once, then every source it hit (M3); the check refuses two failure lines with one label and reason in a message; a status block counts its Not read lines as one (M2, M16).*

*v30 changes: unconfirmed competitors that share a reason share one row under Other competitors.*

*v29 changes: gaps in one block that share their opening word and reason are said once.*

*v28 changes: the callout under a lead signal is called What's for us (was So what for us). Gap lines section. Quiet and unconfirmed competitors as rows under Other competitors. Opportunities carry their kind and no numbers. The 🌲 seasonal marker is retired. Unconfirmed also covers sources with no dates. 🔥 opens the item's title. The formatting pre-flight adds three lines (Other competitors rows, gap lines, titles and subtitle) and the blue callout puts its label first, with no icon; the voice example writes "What's for us." with a full stop.*

*v27 changes: meta order in any text is Talk or Implement, then threat, then story; tables keep their column order.*

*v26 changes: Sentence shape: every item has a title and a body; Signal, Event, Change and Claim are never labels in reader text; system lines say what was done, in positive words; "Our reading" defined (approved 11 December 2026); one date per item. Emoji table: ❓ Open questions, 🗃️ Working record, ⚔️ Where they touch us; 🔄 typical section is What changed. The Signal history column Grade is now Talk/Implement.*

*v25 changes: the pre-flight adds one rule: no content is repeated on a page, and who ran an edition shows only in the page footer.*

*v24 changes: M16 sets a length per block from the 10 December test: short messages at most 80 words, the pick sheet keeps each candidate's claim, why it matters and link.*

*v23 changes: Part 4, messages to the operator (M1 to M17), is in force. `scripts/check-messages.py` runs its count checks on a captured run; CONTRIBUTING.md says when to run it.*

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

*v1.48 changes: §11 Reply rule: the rule lives in the skill `skills/reply-rule`; no run or setup writes `CLAUDE.md`, and one an earlier version wrote is left as it is. §12 no longer puts the reply rule in place.*

*v1.47 changes: §11 Resolve before research: a `TO GRADE` line stops nothing; the next monthly check or full profile update grades the rows.*

*v1.46 changes: §6 a reply naming exactly three letters is the confirmation, and on the first digest the answer to where the digest lives confirms the three; the post options come right after the result. §11 Choosing a read layer is asked once, right after the first digest's pick, with a fourth option, only here (`none`), and no option marked; its answer confirms the three and is never asked again. After the pick builds the Notion home page and profiles database with no question, then hands over the link with how to share it once, then the short version, with no question about a tool; the Who needs the short version question is gone, and a ping line already set keeps working. Sharing a Claude page is carried by the weekly digest's result message. Publishing profiles: on the first digest the write pass publishes no profile, and dig deeper draws every profile, starting from the saved files, on the chosen place. §11: dig deeper's profiles-ready message carries the profiles share line in one line, so the profiles version of Share this page once is not sent on its own; §11 keeps its words. After the review of 20 December: §6 quotes changed lines as inline code, and the titles of the Notion home page and Competitor Profiles database join the exceptions written without a separate confirm, the read layer answer being their confirmation; §11 Read layer shows the edition as chat text only with only here; Publishing profiles defines the Claude Doc, one doc holding every profile, and only here, where profiles stay files; the profiles share line says page or doc for the place. After the rule and cold-read reviews of the fourth run, 20 December 2026: §11 where the digest lives is a plain next-step block, with no table and no option paired with "not sure", one line telling a Claude Doc from a Claude Artifact, and the line that the answer is kept said after the choice, in the result; the result says in words where editions live, quotes no settings line (§6 names it as the one change said in words) and words the closing lines plainly; the profiles share line reads like the result's. After the reviews of the fifth run, 20 December 2026: §11 the first digest's result reads Your editions live in a Claude Doc, this one and every next one, links How to share, and says just say so once; the profiles share line drops as you did for your digest. After the owner's review of the first digest replay, 21 December 2026: §11 where the digest lives drops the line telling a Claude Doc from a Claude Artifact and gains E, Not sure: show the difference, which answers with one table, A to D by what each place needs, gives and lacks, then asks again; §6 the weekly run's day and time, picked by the operator, is the second configuration change said in words; §11 a page the run can tell is still private shows a ⚠️ line saying how to share it; dig deeper is one of four things to set up. After the review of the first digest's messages, 21 December 2026: §11 the not-sure table says a Claude Doc reader without a Claude account can't open it, and a Claude Artifact needs a Claude account for each reader unless it is open to anyone with the link, which on Team and Enterprise plans an Owner must allow; the first digest's result and the profiles share line open with ⚠️ Only you can open it for now on a page just created, since it is private at first, and the line goes only when the run can read that it is already shared.*

*v1.45 changes: §6 setup writes the Data folder and Status lines of `configuration.md` with no question when it builds the data folder, since they record what was built, not a choice. §10.1 setup's first digest offer never names a condition the operator skipped in setup. §10.3 gains rows for a direct competitor's website, the company's own website, and marketing or communication guidelines or published copy, each saying what a skip costs.*

*v1.44 changes: §11 Sharing a Claude page gains the Stories page version of Share this page once.*

*v1.43 changes: §11 Reply rule: setup and every run keep the section `## How you reply to me` in the project's `CLAUDE.md`, between its two markers, and never touch the operator's own text; §11 Sharing a Claude page gains the profiles page version of Share this page once; §12 Which runs check puts the reply rule in place with the update check.*

*v1.42 changes: §10.1 search execution needs a Scan line for every listed competitor.*

*v1.41 changes: §11 Publishing profiles, Claude Artifact: a new profiles page holds the competitors the edition names and the profiles the run changed, never every profile; each later run adds the ones it names or changes; the run never stops or asks which profiles go on the page; a competitor with no profile on the page shows as text; each view is drawn only with the kit's components, and a page the page check fails is redrawn. The run checks each new or changed view with the page rules before publishing, and a first profiles page holds at most 12 profiles, highest threat first.*

*v1.40 changes: competitor profile setup also runs from the weekly digest for a listed competitor that has only a starter profile.*

*v1.39 changes: §9 says the write plan is never put off to a later pass, and a line that cannot run is tried again in the write pass, told in one line, never asked, and tried first by the next run.*

*v1.38 changes: a failed page check on a profile is fixed on the page, never by editing the profile file; a faithful page that still fails is published, the data kept, and the failing line goes in the run record.*

*v1.37 changes: the monthly review holds the learnings to remember, three or fewer, headed by their count.*

*v1.36 changes: §11 A skill run before the data folder is built: the monthly reality check, a mission and a competitor profile setup stop with one message that sends the person to `run competitive digest`, which builds the folder, or to setup when a setup document is missing; they never build it themselves.*

*v1.35 changes: the four sharing questions of §11 (who needs the short version, the two first-share confirmations, changing where editions live) each say what no answer does. The short version question no longer offers Teams for now, and the Claude page confirmation links to the new docs section on sharing a page.*

*v1.34 changes: §9 Old names answers read Update the labels and Keep the old labels; the first-share option on a Claude page reads Shared, get the [Slack] post.*

*v1.33 changes: §11 Adding an edition on a Claude Artifact is one insertion after `<div id="editions">` on the one page every kind of edition shares; the stamp line is gone, and a run never edits the home or the footer.*

*v1.32 changes: the callout is named What's for us.*

*v1.31 changes: "changed" or "changes", never "moved" or "moves", for what a competitor does (the avoid list); §11 reading map wording says What changed.*

*v1.30 changes: §9 profile write lines write items (What changed at most three, evidence as items, the oldest past five to the Working record). §11 reading map reads the new section names (What changed, What they are, headings for Where we win, Do not fight here and Open questions, Older evidence), and Older claims and Older evidence keep the items moved under them.*

*v1.29 changes: §11 Reading profiles: one map names the profile parts each run reads by group, and `scripts/read-profiles.py` prints them, so every run reads profiles the same way.*

*v1.28 changes: §10.2 says a gap that would mislead stops the run and a gap that thins it does not; §11's missing data folder stop uses the weekly digest's stop message.*

*v1.27 changes: the profile setup line says it follows confirmed leaders instead of proposing employee list candidates.*

*v1.26 changes: §11 Choosing a read layer says what silence does (M11).*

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

*v33 changes: Phase 2 Part A no longer writes `CLAUDE.md`: the reply rule is the skill `skills/reply-rule`.*

*v32 changes: Part B builds the Notion home page and Competitor Profiles database with no question, once the first digest's pick chose Notion; a Notion backend item (items 3 to 6) still waits for a yes. Step 1.7, step 5: Run my first digest anyway on a missing website is the first digest's answer for that gap, never asked again. After the review of 20 December: a skip of that website at the website check counts the same; the Phase 2 introduction, the configuration lines, Phase 2 output and Gotchas say the Notion home page and Competitor Profiles database are built and recorded with no question, and only items 3 to 6 wait for a yes; the configuration lines are quoted as inline code.*

*v31 changes: setup asks for a yes only at the closing recap and for a Notion item in Part B. The mirror and the topics are played back with no confirm, a line left alone stands, and each topic shows as one line, its full lines kept in the watch list file. Open spellings, duplicates and conflicts go in one open items message before the recap. The closing recap has one job, confirm: short lines for you, direct competitors, others as a count, topics, with no grades table and no gap list. The first digest offer is one ask of at most 60 words that opens with the one thing still missing, or says it is ready, and explains nothing of the system. The files handover is two lines. Part A builds the data folder without a question, writes its configuration lines and says one line; the scheduled-run and new-version closing lines are gone. A message with nothing to decide carries no next-step block, no option is marked, and a name placed direct in the operator's own file stays direct with no question. Decided by the owner on 20 December 2026. After the operator test run of 20 December: every setup question has its words, its labels and its silence line (Step 1.7, The questions, worded); a group the operator gives a competitor is kept, and only names with no group go to sort; the line on why direct matters shows with the direct pick only; the website check lists only the names it checks; the questions keep one fixed order, the open items message always last; the guided-path guidance shows only after a reply with only a name; a "no ..." phrase that names what others sell fills what you are not; the welcome's second option reads Ask me questions instead; the files handover carries 💾 and reads a one-letter confirm back, the data folder line carries 🏗️, the topics as kept carry 🗺️; Part B says nothing when it does not run. After the review of 20 December: a skip is said once, with its cost, in the open items message before the recap, and a group the operator typed that matches none is said there once too, its names kept to sort; a name with a qualifier in brackets is one name, the bracket kept as a note; the first digest offer never asks again for a website skipped at the website check; the competitor question has one wording, in the table; the mirror's source line, the You are not line from a "no ..." phrase and the topic why lines have their wording, and a topic with no why in the operator's words shows with no why line; the topics picker with nothing proposed reads Type the topics to follow. After the third operator test run of 20 December: a question the operator skipped is never named again in the first digest offer, which names the gap furthest from met among those not skipped, ties going by a fixed order, or shows as ready; each gap the offer can name has its title, cost line and A label; the You are not line from a "no ..." phrase shows the phrase in quotation marks with (your words); the closing recap's In all line uses the one count form, "15 competitors, 3 of them direct", then the other groups; its Topics line separates names with " · "; the mirror read from answers alone reads Read from your answers; the topics as kept are not sent when no topic has a why line; Part A runs at the closing recap's confirm, and the data folder line rides in the files handover, one message instead of two; the open items message has cost lines for a skipped website, a skipped direct competitor's website and skipped guidelines. After the rule and cold-read reviews of the fourth run, 20 December 2026: the welcome has a header that carries the point, stays under 80 words, keeps one voice (we) and drops How it works and its Read more link, and its five items no longer read as duplicates; no question offers a "Type ..." option: the line under it says what to type and what skipping costs, and the skip option names what it does; the website is not asked again when the operator gave two lines instead; the website check has no skip option, answers line by line, and tries the site of a company named in brackets with the name before asking; You are not is filled only from an explicit "we are not" or "we don't" statement, so "no equity" no longer fills it; the mirror leaves out lines that ask nothing here and no longer invites a correction while the next question is asked, corrections going to the recap; the topics question asks why each topic matters, the topics as kept are sent only to play back what the operator did not just type, and a topic with no why counts as skipped, so the first digest offer never leads with it and is a plain offer when only skipped or optional things are missing, with B reading Run my first digest now; the open items message with nothing to ask carries 🗺️, uses plain business words, stays under 80 words and names untyped groups by their names only; the closing recap's options read Confirm and save and Correct a line, and its In all line reads "15 competitors: 3 direct, 6 adjacent, ..."; the files handover is one line, "Saved. To change anything, just tell us.", with no read-back of the letter and no files, folder or project named. After the reviews of the fifth run, 20 December 2026: the welcome lists its documents on one line, two lines before its options, and its first option reads I'll send files; every skip label makes sense alone (Skip, start without company details; Skip, leave your scope open; Skip, name no competitors; Skip, rank by threat only), and no skip cost names a step still to come; the name question reads "its name"; the website check has a skip option, Skip, keep them without websites, and names a competitor kept with its owner "[Name], part of [Owner]" there, in the recap and on the first digest's pick sheet; the topics example fits any company and speaks to you; the voice ask reads Send your brand or writing guidelines; the open items message is sent only when something is open, skips are not listed again before the recap, and the names to sort show once, in brackets on the recap's count line; the recap shows You are not and You win on, and its count line reads "15 competitors in all: 3 direct, ..."; the first digest offer says the run stops for the pick of three, and its B reads Not now, run it later, with one line on how to start it later.*

*v30 changes: Phase 2 Part A step 6 puts the reply rule in place in `CLAUDE.md` (`operating-rules.md` §11, Reply rule).*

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

*v18 changes: the update check no longer writes `CLAUDE.md`.*

*v17 changes: no option is marked (M10).*

*v16 changes: the update check also puts the reply rule in place (`operating-rules.md` §11, Reply rule); messages follow M1 to M18.*

*v15 changes: a mission run before the data folder is built stops with the message of `operating-rules.md` §11 and points to `run competitive digest`.*

*v14 changes: A missing company side is asked with 🧩, Go ahead without it or I'll send the page.*

*v13 changes: the result gives one Not reached line per reason, naming every source or company it hit (M3).*

*v12 changes: "changed" or "changes", never "moved" or "moves", for what a competitor does (the avoid list).*

*v11 changes: profiles are read by part, through `scripts/read-profiles.py --run mission`.*

*v10 changes: Route first fits a mission (it was a copy of the profile skill's). Messages to the operator: the scope as one proposal with one question, the missing company side, and the result, per M1 to M17. The pre-flight list goes to the run record.*

*v9 changes: keeps a run record in `runs/`.*

*v8 changes: checks for updates once the stores resolve, per `operating-rules.md` §12.*

*v7 changes: group replaces tier, and signal replaces move where it meant what the system finds.*

*v6 changes: names where method and data files are; changes `configuration.md` only after the operator confirms.*

*v5 changes: data access through the configuration Data table and `operating-rules.md` §11. The report is written as a file first, then published to each read layer.*

*v4 changes: title-lookup recovery, a configured title that finds no exact match stops and names the field and the searched value, matching configuration.md.*

*v3 changes: route-first added. Profile write-back moves to the write plan at the end of the research pass. The do-not list is replaced by gotchas.*

## `skills/competitor-profile-setup/SKILL.md`

*v26 changes: the update check no longer writes `CLAUDE.md`.*

*v25 changes: no option is marked (M10).*

*v24 changes: corporate events get Talk or Implement per §2.5; a rewrite grades older rows not graded yet (TO GRADE) once, each with a one-line reason.*

*v23 changes: the update check also puts the reply rule in place (`operating-rules.md` §11, Reply rule); messages follow M1 to M18.*

*v22 changes: a new profile's view on a Claude page is checked with the page rules, R7 included, before publishing.*

*v21 changes: a competitor already on the competitor list, built by a weekly run or a starter profile the operator asks to update, is built without the gate, its name and group taken from the list. New trigger phrase: "update the profile of [name]". On that route a missing website is found per §2.2.2, never asked, the list's group is kept, and the profile publishes once written.*

*v20 changes: a profile setup run before the data folder is built stops with the message of `operating-rules.md` §11 and points to `run competitive digest`.*

*v19 changes: The correction question puts its No answer line first.*

*v18 changes: the save message gives one line per reason a source was not read, naming every source that failed for it (M3).*

*v17 changes: the save message says "what they do", not "their moves".*

*v16 changes: setup writes every point as an item, with Deals lost and Real threat; corporate events get an empty Talk/Implement and a Read date and Title.*

*v15 changes: the gate asks one question: save the name, website and group found. The people to follow are chosen by the system, confirmed on a public source only, held until the write step, and shown on request. New messages: after B, and the people on request.*

*v14 changes: Messages to the operator: the gate as one question on group and people, the line before writing, and the result, per M1 to M17.*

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

*v43 changes: the update check no longer writes `CLAUDE.md`.*

*v42 changes: Step 5 never asks where editions live: with no read layer, or only here, the review is shown in the conversation and published nowhere. Step 6 skips the post options then too, as the weekly digest does. After the review of the first digest's messages, 21 December 2026: the improvement matrix's time reads Under 5 min in plain text, with no ⚡.*

*v41 changes: no option is marked (M10), on the keep question, the direct recheck and the archive question.*

*v40 changes: corporate events get Talk or Implement per §2.5; older rows not graded yet (TO GRADE) are graded once in the write plan, each with a one-line reason.*

*v39 changes: the update check also puts the reply rule in place (`operating-rules.md` §11, Reply rule).*

*v38 changes: Step 5 checks each new or changed view of a Claude page with the page rules, R7 included, before publishing it; a view that fails is redrawn with the page kit's components.*

*v37 changes: a failed page check is fixed on the page, never by editing the review file; a faithful page that still fails is published, the data kept, and the failing line goes in the run record.*

*v36 changes: the improvement matrix uses the template's monthly title.*

*v35 changes: Step 3 writes the working record in plain words, its parts named Not kept this month, Dates to read with care and What this month did not read, each part name alone on its line and each item a bold title then one or two plain lines. `monthly_check.py` fails an old part name, a part name with its items joined under it, two titled items in one paragraph, a title with more than two lines (a table under a part name not counted), and a method word on its list. A part with nothing to show is left out, and each thing appears once: a source not read is named once, under What this month did not read.*

*v34 changes: a thin month closes the gate with the one or two learnings the operator kept, and nothing is added to make three; partial agreement and Phase 2 Step 1 restate however many were agreed. `monthly_check.py` fails a lead heading that does not follow the count of numbered items, and a one-learning review that shows its learning as a summary, not in full, or again in a key learning section.*

*v33 changes: a monthly reality check run before the data folder is built stops with the message of `operating-rules.md` §11 and points to `run competitive digest`.*

*v32 changes: The direct recheck option reads Move one, with the reply hint on its own line.*

*v31 changes: an unread Theme Watch theme is a gap line under the table, grouped with others that share its reason.*

*v30 changes: every active Theme Watch row stores its score and its Talk or Implement; Stories that built, Who owns whom and the bets reading are written in their stored forms; the new view is checked against the page rules after publishing.*

*v29 changes: "changed" or "changes", never "moved" or "moves", for what a competitor does (the avoid list).*

*v28 changes: Step 8 writes What changed, evidence and each reality check as items, the reality check with its question, what we found, verdict, origin and certainty, sources and Read date.*

*v27 changes: profiles are read by part, through `scripts/read-profiles.py --run monthly`.*

*v26 changes: a new Signal history row carries the threat this review gave the signal; no older row gets one.*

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

*v68 changes: the update check no longer writes `CLAUDE.md`.*

*v68 note (no version change): a page a script draws is published from the local copy.*

*v68 note (no version change): Data in the Claude project. A run copies the data files to a local working folder before each script and writes changes back through the project; no script, page rebuild or publish is skipped because files are not on disk (also in monthly-reality-check, competitor-profile-setup, competitive-mission and operating-rules §11).*

*v68 note (no version change): the profiles page builds from profiles whatever the case of their field keys, a threat score or Talk/Implement written with a label or emoji, a note above the first section, and sections in their stored order; the parity check reads the same forms and dates in any form (docs/data-contract.md).*

*v67 changes: Step 5.1, the scan check prints a `Scan check: PASS` line the run copies into its run record; Step 6 scores only after it; the Step 10 checks fail without it or when it comes after the write plan. Step 5, a list that shows no order is read as newest first.*

*v66 changes: Step 7, a corporate event row is written with Talk or Implement per §2.5; the gate sheet shows a corporate event's Talk or Implement mark before "Company change, no threat score".*

*v65 changes: Step 10, a reply naming exactly three letters starts the writing with no second confirmation; a restatement is kept for a partial, changed or unclear reply. On the first digest, the only question after the pick is where the digest lives, and its answer confirms the three. Phase 2 drops the hook message: the digest is written as a file and drawn on its place, then the result gives the link and, the first time, how to share the page once (or, only here, that the data stays the operator's and can be shared later), then the short version, ready to paste with the link, with up to three angles and no question about a tool. Step 7 fills profiles as files only, with no page and no question. Phase 3 opens the first digest's three things to set up today: schedule the weekly run, improve your inputs (sorting the other competitors among them), and dig deeper on every competitor, which builds every profile from the saved files and shows them on the chosen place. After the operator test run of 20 December: a direct competitor whose missing website the operator accepted at setup's first digest offer never stops the run again, and its name search still runs; the stop message's cost line never says the digest is silent on a company the search found, and is shorter; the pick question on a first digest reads Which three lead your first digest; dig deeper says in one line that it started, and its profiles-ready message takes its share line from §11. After the review of 20 December: Step 7 fills the profiles as files in the same turn as the result, and its one line is the only line on profiles in that turn; dig deeper runs in the open in the turn where the operator picks it, with no promise of work done later, and shows the profiles on a Claude Doc too; the inputs item names sorting only when names are To sort, and with no suggestion the message still lists 3 things, the inputs item reading nothing to fix now; the only-here result is the one that shows the edition as chat text, outside the 80-word cap; a website skipped at setup's website check never stops the run; the build offer quotes the lines written as inline code. After the third operator test run of 20 December: a first digest's health line adds Looked back 12 months, since this is your first digest, after the window in dates; a direct competitor with no website on the list is named on it as its own pages not read, with no website on your list; a candidate with a fold reason never takes one of the first three places unless fewer than three have none, and stays pickable; on a first digest Step 7 sends no line and dig deeper's own messages carry the profiles; on a later digest Step 7 runs before the improvements message, its line rides at the end of it in italic, or alone in bold when there is no such message, with both counts defined; Fill the setup gaps replaces the rows of the setup conditions not met and counts as one suggestion. After the rule and cold-read reviews of the fourth run, 20 December 2026: the pick sheet keeps 🎯 on its title only, its health line is one sentence in plain words (with gaps, fewer than usual) and no longer says how far a first digest looked back, its legend shows only the codes the candidates show, says the circles rate the threat to you and includes 🟠 Reported, each candidate has one why line, the Score line says no "proposed anchor", the event date no "inside the window", a weaker candidate reads Weaker: with its reason in plain words, and the Details line offers everything this run read; the check script reads the new health line and Weaker: and still reads the older forms; the result quotes no settings line and words the closing lines plainly; on a first digest the short version asks nothing, three ready-to-paste blocks named by angle, and on a later digest its angles keep their letters; its post is titled with the digest's own name under 📰, with no date, and its paste tip is conditional; the 3 things to set up today keep their three items and order as a next-step block, A to C, each with one plain line, the schedule's saying nothing runs weekly until it is scheduled; the profiles-ready message counts honestly ("14 of your 15"), puts a failure and its fix right under the headline, shares like the result and ends on what happens next. After the reviews of the fifth setup and first digest run, 20 December 2026: the health line says a skipped setup input as skipped, such as ranked by threat only, since you skipped where a competitor could cost you deals, never as a gap; the first digest's legend has no link and no certainty grade, and each Source line carries one label, its origin tag, with the outlet the event date names; a claim says what changed and what an AI does, never "agentic", a competitor kept with its owner reads "[Name], part of [Owner]", Implement needs evidence that the thing runs, and a rank built from search results reads "the first ... we found this year"; a corporate event's Score reads Company change, no threat score; a folded candidate's claim is a full sentence; the pick line no longer repeats the title's question, its silence line reads nothing is written until you pick, and the Details line names the dates and sources; the result says where editions live as this one and every next one, links How to share and says just say so once; the short version says it is for a team chat or email and that each Read more opens the digest, a trend shows only when every signal shares it, and a signal with no confirmed date says so; the 3 things to set up today are labels only, with short lines saying that picking one keeps the others open, that nothing runs weekly until scheduled, and which competitors are to sort; dig deeper's first line gives a time, and its profiles message ends on the items of the 3 things not yet opened, with nothing runs weekly as its silence line. After the owner's review of the first digest replay, 21 December 2026: Step 10 names the not-sure option, which confirms nothing; the short version ends each post on Read more and the edition's address, with no paste tip; the result shows a ⚠️ line in place of its share line when the run can tell the page is still private, and says nothing more when it cannot tell; Phase 3 offers 4 things to set up today, in this order: schedule the weekly run, strengthen your own data, improve your inputs, dig deeper on every competitor, whose line gives the operator's minute apart from the run time and what the profiles show; scheduling asks the day and time, with Tuesday morning named as a common choice in the text and linked to why the day matters, then Claude creates the task, writes its row in `configuration.md` and says so in one line, with the manual steps only when it cannot; strengthen your own data shows a table of 5-minute tasks on the operator's own company (task, time, benefit, document to add), and such a gap is never also an inputs row on a first digest. After the review of the first digest's messages, 21 December 2026: the result on a page or doc the run just created shows the ⚠️ Only you can open it for now line, followed by Share it once and the ••• steps, since a new page is private at first, and drops it only when the run can read that the page is already shared; the same holds for dig deeper's profiles page or doc; the 4 things to set up today drop Pick one: the others stay open, keep Nothing runs weekly until you schedule it, word the first task as a sentence, such as naming where a competitor could cost you deals, and shorten dig deeper's line to what it shows, the operator's minute and the run time, within 80 words; the day question offers Tuesday morning and Wednesday morning, never Monday or Friday, which the linked section warns against, drops Another day and time, since a typed reply is the answer, and opens on Pick a day your team is less busy; the scheduled line says 7:00 your time; a table that asks for a row number, the tasks on your own data or the improvement matrix, names the items still open in one plain line with no letters, and they come back with their letters after the task; the time column reads 5 min or Under 5 min in plain text, with no ⚡, which means an escalation trigger.*

*v64 changes: no option is marked (M10): the build offer, the stop message, the thin and empty weeks, the improvement questions and the identity questions. A thin or empty week names its cause under the question instead of marking an option. The sheet check fails a marked option on a thin-week sheet instead of asking for one, then, after the review of 20 December, on a normal sheet too, reading option lines only. The embedded copy is synced.*

*v63 changes: the update check also puts the reply rule in place (`operating-rules.md` §11, Reply rule).*

*v62 changes: Step 4 writes one Scan line per listed competitor in the run record's Progress, a line covering several companies never counts, and a group 5 alternative gets one search. Step 5 opens an item listed without a date to read its own date, newest first, at most ten per source. The check runs at the end of Step 5.1, before scoring, and again before the sheet; a Scan line that names no source of its own fails, and a list with no name under a group heading fails. A Gotcha records the 15 Dec skip. The sheet check takes `--list` with the competitor list and shows no pick list while a listed competitor has no Scan line; record mode does the same before the empty-week message. The embedded copy is synced.*

*v61 changes: Step 5 checks each new or changed view of a Claude page with the page rules, R7 included, before publishing it; a view that fails is redrawn with the page kit's components.*

*v60 changes: Step 7 writes a starter profile for each listed competitor on the data check's NO PROFILE line, or found by the same comparison where the check is done by reading. Phase 2 Step 7 builds the full profile of every competitor the edition names that has a starter or none, then up to 3 more starters, group 1 first, without asking, and tells the operator in one line how many were started and filled in.*

*v59 changes: the write plan is never put off to the write pass. Each line goes in the run record's Log with its result, closed by a Write plan ran line. The sheet check takes `--record` and shows no pick list until the plan has run; the write pass runs the check in record mode, writes any line left without a result and tries each failed line once more before the result message. What still fails is told in one counted line at the end of the improvements message, never asked, and the next run puts it first in its plan. Before the empty-week message the check runs in record mode.*

*v58 changes: a failed page check is fixed on the page, never by editing the operator's data; a faithful page that still fails is published, the data kept, and the failing line goes in the run record. Parity compares a line holding a middle dot as the reader sees it, a link as its text and a chip without its backticks, so a faithful page passes. The embedded copy is synced.*

*v57 changes: the improvements line reads "Each digest shows what it still lacks".*

*v56 changes: the improvements message is titled "[n] small fixes for a better digest next week", with one line on why the fixes matter, and its fold line reads "more fixes".*

*v55 changes: parity reads the five blocks with a drawn form of their own back from their Notion and Claude doc forms, told from the render, and compares them line by line, word by word. It reads whole pages as Notion and a Claude doc really return them (Notion's bold, split grey spans, escaped brackets, chips, pipe tables and callouts; the doc's title and byline, quote lines and one-cell callout tables), reads a profile's items, callouts and positioning block back into their stored parts, reads a Notion Threat score select such as "🔴 High 4" as its stored score, and compares every word of the page, so a missing or changed line or callout fails.*

*v54 changes: The questions after the result take the approved wording: quiet market 📉, bought and renamed 🏷️, website lost and better sources 🔗, old labels ✏️, four topic checks 🎚️ asked one at a time. The empty week (📭) says why in plain words; in a quiet week B reads Search again, and Fix, then rescan is now Fix, then search again; the fix message (🩹) says how to send the fix and that the week is searched again. Times follow the cadence.*

*v53 changes: parity checks that every name in an Other competitors row is its own link to its own profile.*

*v52 changes: the stop message and the full readout give one Not read line per reason, naming every source that failed for it, across companies (M3); in the improvements message, companies with the same gap share one row; the sheet check catches the grouped readout.*

*v51 changes: parity reads the flash What users actually say, the monthly Stories that built, Who owns whom and Theme Watch, and the profile Bets reading back into their stored forms; after publishing to a Claude page, the new view is also checked against the page rules (scripts/check-pages.py --view).*

*v50 changes: parity reads a Claude page built from the page kit back into stored form (section eyebrows, drawn marks, claims table) before comparing, so a run publishing to a Claude page passes when nothing was dropped or changed.*

*v49 changes: on a Claude Artifact, a flash report joins the one page that holds every edition, and reuses its index row; the parity check's `--view` finds a view by `data-view`, as on the current pages, and still reads an older page's `id="v-"` section.*

*v48 changes: open profile decisions are asked in the improvements message (The decisions); no date in the page or flash title; the run writes every part in its stored form; the run-anyway line is a gap line; the check script's payload mode fails any part not in its stored form; parity reads What's for us or the older So what for us.*

*v47 changes: "changed" or "changes", never "moved" or "moves", for what a competitor does (the avoid list).*

*v46 changes: new Signal history rows carry Read and Title in the last two columns; the profile parity check skips Signal history and the Working record, which readers never see.*

*v45 changes: profiles are read by part, through `scripts/read-profiles.py --run weekly`, or `--run flash` for a Flash Report.*

*v44 changes: the digest text names no author, the opening line included. Who ran the run shows once, in the page footer.*

*v43 changes: Step 7 writes the threat the sheet gave each signal into its new Signal history row, and never fills an older row.*

*v41 changes: Step 5.2, a run stops before the pick when its digest would mislead: a direct competitor none of whose sources could be read after the second search, or a data folder or settings that can't be read. One stop message; the operator fixes it or runs anyway, and a run-anyway digest carries one line naming the problem. Every other gap carries on. Routing gains the stop resume.*

*v40 changes: the restatement after the pick is one bold line (M1).*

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

## `skills/reply-rule/SKILL.md`

*v1, 2.39.0: new. The reply rule, which Claude reads in every conversation about this system; it replaces `templates/claude-md-reply-rule.md`.*

## `templates/claude-md-reply-rule.md`

*Removed in 2.39.0: the reply rule moved to the skill `skills/reply-rule`.*

*v1: the reply rule section, its start and end markers, and how a newer version replaces an older one.*

## `templates/competitor-profile-template.md`

*v24 changes: Talk/Implement is filled on every Signal history row, whatever its type; Latest signal graded is empty only on an older row not graded yet.*

*v23 changes: a Starter profile section: the first profile a listed competitor gets, with its name and group from the competitor list in value form, other fields empty, nothing invented, and one line telling the operator it fills in on its own and how to fill it in sooner, the one operator line a reader page holds.*

*v22 changes: Bets reading names its Notion and Claude doc form.*

*v21 changes: Check two names what `scripts/check-data.py` now checks on new items and new-form profiles.*

*v20 changes: the Bets reading has a stored item form (Evidence and Distance parts, How we know, How committed they are, What it means for us); a level in a decision reads "<Level> threat <n>".*

*v19 changes: Talk/Implement before threat in reader text; What changed subtitle is "What changed since we last looked?" (move is on the avoid list).*

*v18 changes: one item shape for every point (title, body, Read, Dated, Threat, Talk/Implement, Story, Origin, Certainty, Sources, Verdict, Status, Note), stored apart so every page draws it the same way. One date per item. Type words stay data. Reality check rows: the question with a question mark, what we found, the verdict as our reading. What changed: at most three items since the last scan, decisions first, then one threat line. What they claim and What they actually do keep the latest five, the rest in the Working record. Positioning stored as Quote, Previously and Reading. Section subtitles fixed in the template, never stored. Readers never see Signal history or the Working record. Signal history gains Read and Title as its last two columns; Grade is renamed Talk/Implement. Section order: identity, What changed, Reality check, claims, evidence, bets, stories, wins, exposure, open questions. Hub: no scan date per row. Moving to the item shape: old tables move to Older claims or Older evidence, old What changed points to Earlier changes, stored subtitles and signature lines are dropped. On the medium form, weekly runs write What changed and Signal history only. Source: the 11 December 2026 component review and two test runs on real data.*

*v17 changes: Signal history gains a Threat column, the score the run gave the signal, written once and never guessed for older rows. Source is drawn as a small line under What happened on a read layer.*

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

*v15 changes: a Competitor pulse entry holding only corporate events carries its Talk or Implement mark, still with no threat score.*

*v14 changes: Unconfirmed competitors that share a reason share one Other competitors row; a Quiet row names one competitor. A grouped row sits where its first name does.*

*v13 changes: gap lines in one block that share their opening word and reason are written once, the reason after the opening word, what was missed after the colon.*

*v12 changes: Stored forms section (every title, callout line and row but the last ends with a backslash, a hard line break): item titles without a number or final full stop, the What's for us callout, Follow-up rows opening with Open or Closed, quiet and unconfirmed competitors as rows under Other competitors, gap lines opening with one of five words, the opportunity kind on its own line, watch list rows as a title then what to watch. Other competitors lists direct competitors only, Quiet rows then Unconfirmed; Unconfirmed also covers sources that carry no dates; a company whose identity changed keeps its own entry; an entry with only corporate events carries no score line. A decision waiting for the operator leaves the tracker for the improvements message; an older decision row carries over as an Open row on what is watched; a row never tracks the run's own sources or tasks. No date in the page title, no emoji in the opening subtitle; a seasonal edition says so in words.*

*v11 changes: the credits line becomes the date line, with no author. Who ran the edition shows once, in the page footer, read from `data-by`.*

*v10 changes: a run the operator ran anyway carries one grey italic line under the opening subtitle.*

*v9 changes: a story line under any signal that is a step of a visible story. A visible story's new step escalates its follow-up row.*

*v8 changes: group replaces tier, and signal replaces move where it meant what the system finds.*

*v7 changes: the monthly edition is called the monthly review everywhere, replacing monthly page.*

*v6 changes: the 🔥 sentence carries no highlight.*

*v5 changes: elements are named, never drawn; each read layer draws them through `read-layer-adapters.md`.*

*v4 changes: wire the eventfulness bar, a Tier 2 to 4 competitor's change is reportable only when it clears the bar in `configuration.md`, defined in `analysis-rules.md` §1.*

*v3 changes: added a note on where Topic 3 and 4 findings land, since `watch-list.md` grew to four topics after this document was last touched and only two of them had a named section. "Reality Check output" corrected to "the monthly page," the older document type this file hadn't caught up to. Header stamp removed, this file carried both a header and a footer stamp, the exact drift the one-stamp rule was written to stop.*

*v2 changes: emoji headers specified per section, which they previously were not in this document. Inline markers written in as mandatory. Section names fixed to one canonical form each after digest #9 drifted on two of them.*

## `templates/evidence-registry.md`

*v2.4 changes: "changed" or "changes", never "moved" or "moves", for what a competitor does (the avoid list).*

*v2.3 changes: the System check type also holds each story with its step count.*

*v2.2 changes: Source type `System check`, not a source: the one-time identity look-back and the radar names with their seen counts.*

*v2.1 changes: a review site that does not cover the category is recorded once as a category finding rather than as one row per company, and Gartner Peer Insights added as a review base. Also recorded: a document change that names a database field is not done until the database has the field, after the v2.0 source types were declared here and never added to the live select.*

*v2.0 changes: all per-company URL tables removed. This file is now method only, and the live database is the sole authoritative source for addresses. Four source types added: positioning descriptor, review-site category, public company register and partner-facing surface. Date traps found in earlier runs written in as standing rules rather than left in a working record. Careers and pricing rows extended to name the infrastructure-versus-experience read they support.*

## `templates/flash-report-template.md`

*v12 changes: What users actually say names its Notion and Claude doc form.*

*v11 changes: What users actually say has a stored form: one item per competitor, an optional verbatim quote with where it was said, then the source line.*

*v10 changes: no date in the title; stored forms follow the weekly digest template.*

*v9 changes: the credits line becomes the date line, with no author.*

*v8 changes: the story line under a finding that is a step of a visible story, and section 5 reads a company through its story.*

*v7 changes: group replaces tier, and signal replaces move where it meant what the system finds.*

*v6 changes: the monthly edition is called the monthly review everywhere, replacing monthly page and the leftover quarterly review.*

*v5: remove a real name from the v2 footer line, anonymization.*

*v4: wire the eventfulness bar, a Tier 2 to 4 competitor's change is reportable only when it clears the bar in `configuration.md`, defined in `analysis-rules.md` §1.*

*v2: strategy brief added as a standing section after reader feedback.*

*v3: emoji headers specified per section, which they were not in v1 or v2, and inline markers written in as a mandatory list. The original omission is why the first edition improvised its own symbols.*

## `templates/operator-message-blocks.md`

*v0.9 changes: the pick sheet's health line says a setup input the operator skipped as skipped, never as a gap; the Details line names the dates and sources behind the message. After the reviews of the fifth run, 20 December 2026. After the review of the first digest's messages, 21 December 2026: the improvement matrix's time reads Under 5 min in plain text, with no ⚡, which means an escalation trigger.*

*v0.8 changes: the decision block marks no option; when nobody answers, the run takes a quiet default, never shown as a suggestion. After the rule and cold-read reviews of the fourth run, 20 December 2026: the pick sheet's health line is one plain sentence, the verdict word kept for the readout; a typed reply is the answer, never a Type option; the Details line offers everything the run read.*

*v0.7 changes: the improvements line reads "Each digest shows what it still lacks", and "Each review" in the monthly check.*

*v0.6 changes: the improvement matrix opens with a title and one line that say why the fixes matter, with the monthly wording.*

*v0.5 changes: A label is one to five words, clear on its own.*

*v0.4 changes: the status block gives one Not read line per reason, naming every source it hit, and counts its Not read lines as one (M3).*

*v0.3 changes: the rules it points to, M1 to M17, are in force from 2.4.1.*

*v0.2 changes: the status block, the decision block, the Details line and the improvement matrix are in force, since setup, the weekly digest and the monthly check already use them; the rest, and the M rules they follow, stay draft until reviewed.*

## `templates/monthly-review-template.md`

*v1.17 changes: Section 7 names the working record's parts, three of them renamed: Not kept this month, Dates to read with care and What this month did not read. Each part name stands alone; each item is a bold title, then one or two plain lines, in plain words, with no reasoning for and against. A part with nothing to show is left out, and each thing is said once, a source not read only under What this month did not read and never again after the Theme Watch gap line.*

*v1.16 changes: Section 2's heading follows the count of confirmed learnings: 🎯 The three things, 🎯 Two things to remember or 🎯 One thing to remember, never padded to three. With one learning it is shown once, in full, in the lead section, with no key learning section repeating it. The grey confirmed-at-the-gate line stands at every count.*

*v1.15 changes: Stories that built, Who owns whom and the Theme Watch items name their Notion and Claude doc form.*

*v1.14 changes: unread Theme Watch themes are gap lines under the table, one line per shared reason, never rows.*

*v1.13 changes: stored line forms for Stories that built (step count, latest step without a date, every competitor) and Who owns whom (New owner, Bought or Renamed); every active Theme Watch row stores its score and its Talk or Implement; New signal replaces No earlier edition; how a Claude page draws the three.*

*v1.12 changes: the callout is named What's for us.*

*v1.11 changes: the market lens heading says What changed in the category; where a read layer draws no highlight (a Claude page), the surprise sentence becomes a quote with who said it, goes in So what for us, or stays plain at the end.*

*v1.10 changes: the header and footer stamps name no author.*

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

*v26 changes: Claude Doc draws the profiles: one doc holds every profile, the hub table first, then each profile under its own heading with its fields as a two-column table.*

*v25 changes: the first Stories page hands over its link with the Stories version of Share this page once.*

*v24 changes: Claude Artifact, profiles on a new page (which profiles a new page holds, at most 12, missing profiles as text, on the Stories page too) and profile parts: bold only for labels and Talk or Implement; each old-form part drawn with its component (title-pairs as labels, dated lines as items, Positioning as a label and text, Reality check rows as verdict items, Where we win C2 and Do not fight here C3 with their copy icon, claims and evidence tables as the claims table L5 with dates written 11 Sep 2023, section titles as the eyebrow with no emoji). The Section heading row draws the eyebrow, not an `<h2>`.*

*v23 changes: the five blocks with a drawn form of their own get a Notion form and a Claude Doc form, built from the guide's own pieces (item, quote block, table, title-pair, grey italic line, blue callout). The Notion blue callout is written `<callout icon="" color="blue_bg">`: Notion rejects `icon` with no value. A Claude Doc callout no longer sets a 720 px column width, so it narrows with the screen on a phone. Each section divider in a Claude Doc now has an empty paragraph above and below it.

*v22 changes: on a Claude Artifact, the page's script hides a header link holding a page address placeholder, and hides Copy link, send by email and post to Slack while `data-address` holds one. A content link holding a placeholder becomes plain text when the page opens.*

*v21 changes: how a Claude page draws the blocks with a form of their own; the flash and monthly example pages.*

*v20 changes: one Claude page holds weekly digests, flash reports and monthly reviews; the output page note matches the example page (home and footer built when the page opens from each edition's data-kind, data-published, data-by and data-version; no stamp line); sharing is the header's download and copy link plus the share menu, with no buttons inside a profile or an edition; a new edition is one exact insertion.*

*v19 changes: the callout is named What's for us, drawn without an icon on Claude Doc, Claude Artifact and File; a row for the digest's stored forms; grey italic lines include Other competitors rows, gap lines and the opportunity kind.*

*v18 changes: item meta line reads Talk/Implement, threat, story; on Claude pages (Doc and Artifact) the monthly surprise sentence has no highlight, placed by the monthly template.*

*v17 changes: Item and Working record rows; the stories strip is the last six months plus Before, one box per month, each dot in its signal's own threat colour; each story has its own address; profile Open questions are a numbered list.*

*v16 changes: the Signal history table row: Threat as its own column, the source as a grey line under what happened; the file keeps every column.*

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

*v10 changes: the short version pastes into any chat tool and asks nothing about a tool; a ping line already set keeps working, and only `slack` names the drafts after a tool. The 💬 intent question is one row of the improvements list, never asked right after the first short version. After the rule and cold-read reviews of the fourth run, 20 December 2026: the post's title is 📰 Competitive Intelligence Digest #[N], the edition's own name, with no date, and the paste tip reads as a fix for a lost link. After the reviews of the fifth run, 20 December 2026: the trend needs every confirmed signal to share its pattern; a bullet says what an AI does, and a signal with no confirmed date ends on (date not confirmed). After the owner's review of the first digest replay, 21 December 2026: Read more is followed by the edition's address as plain text, since a pasted Markdown link shows its brackets, so the paste tip is gone; a post sent through a Slack connector still sets the link on the words.*

*v9 changes: the 💬 intent question marks no option (M10).*

*v8 changes: The 💬 question reads How should your weekly team post end?, with four styles named as the operator reads them: A question, Which team it affects, An action to take, No last line.*

*v7 changes: in the weekly digest, the intent ask and the intent lines wait for the improvements message after the result, and the paste tip sits under the final post. The hook shows the options only.*

*v6 changes: the short message has three goals: interest, value without a click, a conversation. The three options are three angles (what happened, the trend, what buyers will hear), and bullets never talk about us. One 💬 line links the market to the company, in an intent the operator sets: none, who it touches, question (default) or action. The intent is asked under the first short message, and the others are offered for one edition under every later one. Read more is a link on the words, never a raw address. The closing line is optional and no longer what makes options differ. Thread replies are named the signal that matters most in analytics. Decided on 8 December 2026, on a past edition rewritten in each version. The drafts are named after the tool where readers get pinged.*

*v5 changes: the monthly edition is called the monthly review everywhere, replacing monthly page.*

*v4 changes: the link and the view counts point to the read layer, whichever it is.*

*v3 changes: the optional 🌟 What's for us line added, off by default and set by the user. Its shape and its single-action rule follow the decision recorded on the product board.*

*v2 changes: the fixed-structure example itself used an em dash, two sections above this file's own no-em-dash rule. Corrected, and the title format brought in line with the comma convention used everywhere else since. Version stamp added, this file had none and had gone untouched since August 13, the oldest of the reference files by three weeks.*

## `templates/story-template.md`

*v4 changes: every signal on the Stories page shows its Talk or Implement, company events included.*

*v3 changes: Over time is drawn inside Competitors in this story, as its strip column, never as a separate block, as the design system's L4 says.*

*v2 changes: the strip is the last six months plus Before, each dot in its signal's own threat colour; competitors show by profile Name and link to their own profile; each story has its own address; signals show their source and title; nothing on the page is written by hand.*

## `docs/design-principles.md`

*v1.3 changes: group replaces tier, and signal replaces move where it meant what the system finds.*

*v1.2 changes: the configuration rule now says a skill writes `configuration.md` only after the operator confirms the changed lines in chat; the source of truth is the data folder in the operator's Claude project.*

*v1.1 changes: the configuration rule now says the human owns the configuration, built by hand or in a conversation with Claude.*

*v1.0 changes: first version. Beliefs and the operator and system roles taken from the product vision; one home per content, no hardcoded IDs and keeping the layers in step moved here from the README.*

## `docs/data-contract.md`

*v1.24 changes: the read layer is declared once, at the first digest's pick; `none` means only here, with nothing published. After the review of the first digest's messages, 21 December 2026: a Claude Artifact shared with the organization needs a Claude account for each reader.*

*v1.23 changes: the run record's Asked part logs each question and its answer, or the quiet default taken with no answer; options carry no mark, so no suggested option is logged.*

*v1.22 changes: Archive: the corporate events named under an archived profile's Signal history carry their Talk or Implement mark.*

*v1.21 changes: Checked content: a new Signal history row with no Talk or Implement is a TO FIX line, whatever its type; older rows with none are TO GRADE lines, upkeep only.*

*v1.20 changes: the weekly run record's Progress holds one Scan line per listed competitor.*

*v1.19 changes: a starter profile writes every field key, most values empty, and is well shaped; its Group may read To sort.*

*v1.18 changes: the run record's Log keeps each write plan line with its result, written or failed with its reason, and closes the plan with a Write plan ran count before the sheet shows. The next weekly run reads the lines logged as failed.*

*v1.17 changes: Dated is an ISO date, a month or undated. An item with at least one part line is new. Checked content says what `scripts/check-data.py` checks on new-form stores, which editions count as new (dated 2026-12-10 or later), and that old-form content is never failed. The Signal history table is read under a `##` or a `###` heading. A signature counts only as a line of its own.*

*v1.16 changes: Read layer addresses: on a Claude Artifact, the weekly, flash and monthly index rows hold the same page address.*

*v1.15 changes: Items in files, the one stored shape of a profile item. Competitor Profiles gain Deals lost and Real threat, written at a profile's next change. Body sections renamed (At a glance to What they are, Changelog since last scan and Latest moves to What changed, What's actually true to What they actually do) and Grade to Talk/Implement, all in Renamed fields. Signal history gains Read and Title. The run record gains a Read part. Deals lost is written by the monthly reality check and setup; Real threat by setup, and by the monthly check on a real shift.*

*v1.14 changes: a competitor profile is read by part, not whole.*

*v1.13 changes: Signal history columns gain Threat, between Grade and Source.*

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
