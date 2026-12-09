# Competitor Profile Template

*The structure for a competitor profile. This template names elements, never a surface's syntax: how each element is drawn on each read layer lives in `read-layer-adapters.md`. The emoji system and the mandatory inline markers all live in `language-guidelines.md` Part 1. `voice.md` holds the company's register and every say and never-say word rule, layered on top; when it is empty, Language Guidelines applies alone.*

---

## Reader-facing vs internal

**The page body must contain nothing that only makes sense to the people building the system.** No form labels, no build scaffolding. Those are editorial notes for us, and to a reader they are noise. The form is obvious from the sections present. The one grey line the body opens with is the scan context, not a form label.

**Do not write a header table in the page body.** Category, Website, LinkedIn, AI-native, Group, Group rationale, Threat score and the other Competitor Profiles fields in `docs/data-contract.md` are fields of the profile, kept in its file in the data folder. Each read layer draws them in its own place (`read-layer-adapters.md`, Profile fields). Reproducing them in the body puts the same facts in two places and they drift.

**No company name in a section heading.** A fork inherits this template unchanged, and a heading carrying our company name is a defect it would have to edit. Write "Where we win", not our own name.

---

## The date rule (the trust rule)

Too many dates is the single biggest thing that destroys trust in a profile. A reader cannot tell current from historical, so the whole page reads as stale.

- **One authority date per page.** The last-scan date, once, grey italic, in the footer. Nowhere else as a page-level date.
- **Every point inside a section leads with its own date**, where it has one. Date first, then what changed, then why.
- **No trailing date-summary lines.** A signal-history section ends on its last row, then the divider. Do not add a grey "nothing found in month X" line above the footer. It reads as a second, competing timestamp.
- **One exception, the Signal history table**, which uses ISO dates so it sorts and parses consistently.

---

## The title-pair rule (applies everywhere)

Wherever a bold title introduces a paragraph, the title sits on its own line and its text sits on the very next line with no blank line between them. A gap separates one item from the next, never the title from its own text.

This one pattern governs: changelog items, reality-check verdicts, callout lines, the positioning block, and the good-at / falls-short bullets. Tight pairs, space between pairs.

How the tight line and the gap are drawn on each read layer: `read-layer-adapters.md`, Title-pair and Quote block with a title-pair.

---

## The chip grammar

Origin, certainty and verdict are written as chips, not prose and not bare symbols. Because each chip is self-labelling, the table needs no legend above it.

- **Origin:** `Self-declared` or `Independent`. Plain word, no emoji.
- **Certainty:** `✅ Confirmed` · `🟠 Reported` · `◽ Inferred`. Emoji carries the degree at a glance.
- **Verdict:** `🗣️ Talk` or `🔧 Implement`.

A cell reads: `Self-declared` `✅ Confirmed`. A chip carries no colour of its own; the emoji carries the colour signal. How a chip is drawn on each read layer: `read-layer-adapters.md`, Chip. In this template, backticks mark chip notation, not code.

---

## Full shape, group 1

Section order, each header carrying its emoji from the Part 1 table. **Reality check sits second, directly after the changelog**, because it is the core of the analysis. What-they-claim and what-they-actually-do are the supporting proof and come after it.

| # | Section | Header |
|---|---|---|
| 1 | What changed since the last scan | `## 🔄 Changelog since last scan` |
| 2 | The gap between claim and evidence | `## 🤷 Reality check` |
| 2b | Where they are going, group 1 by default, extendable by user setting | `## 🗺️ Bets reading` |
| 2c | What they build towards over time, when a story has three steps | `## 🧵 Stories` |
| 3 | Their claims, Layer 1 | `## 🗣️ What they claim` |
| 4 | Verified evidence, Layer 2 | `## 🔧 What they actually do` |
| 5 | Our documented advantage | Green callout, 💚 icon, **Where we win** |
| 6 | Our exposure | Yellow callout, ⚠️ icon, **Do not fight here** |
| 7 | Dated log | `## 📈 Signal history` |
| 8 | Open items | **Open questions**, bold heading, then grey text |

**Decision callouts.** A decision that waits on a human (a group change, a threat change, a baseline revision) appears as a callout just below the changelog. Open: red background, 🚩 icon, title and text as one block, three lines at most. Closed: grey background, ✅ icon, with the closing line "✅ Closed [date]: [decision]. [Decider]'s decision." A closed callout stays one cycle, then moves to the Working record.

**Changelog.** Opens with a one-line grey italic scan-context note. Then the top 3 things that moved this cycle, each a title-pair led by its date (date, then what changed, then why). If nothing moved, carry the previous 3 forward. If important new things came in, those replace the weakest. Close with a grey italic baseline note (no new signal / threat unchanged) if applicable. This section tells a reader what is current, so it carries the most weight. For an adjacent, partner or emerging profile, a new change counts as moved only if it clears the eventfulness bar (`analysis-rules.md` §1, set in `configuration.md`); a continued or escalating signal already being tracked is not re-gated, and group 1 logs movement regardless.

**Reality check.** Each gap is an H3, with a blank line between H3s so it scans. Four elements under each header, in this order, and nothing else:

1. **One grey line naming the divergence.** One or two clauses. Not a claim paragraph and an evidence paragraph, the divergence itself. If it takes more than two clauses, the gap is not yet understood well enough to publish.
2. **One thesis line**, one sentence, saying what the gap means for the reader in plain words. It gives the reasoning in brief and does not restate the sources. If it needs more than one sentence, the gap is not yet understood well enough to publish.
3. **The sources, as labelled links carrying their chips.** `Self-declared` `✅ Confirmed` then the source name, linked. The chips carry origin and certainty, so the grey line never restates them in words.
4. **The verdict**, quote block with a title-pair: bold Verdict title, then one clause of consequence on the next line, in the same block.
5. Nothing else.

**Why this is short.** Every gap already carries its evidence in the chips and the link. Restating who said it, when, and how sure we are, in prose above a line that says exactly that, is duplication that makes the section unreadable. A reader who wants the detail opens the source.

**What does not belong here.** Speculation about why a competitor's documents disagree, unless it changes what a seller does. And any gap whose verdict is about the limits of our own evidence rather than about them, for example "unassessable rather than absent". Those are coverage limits and they go in Open questions.

**Stories.** Each visible story (`analysis-rules.md` §2.10): a story with three steps or more, and no Not a story line for it under Your answers in `configuration.md`. Each story is a title-pair. The bold title is the story name, then a dot and the step count with the month of the first step, such as **Label checks without asking suppliers** · 4 steps since March 2026. The next line lists the steps, oldest first, separated by a dot: the date, then a few words, such as *12 March, article on supplier fatigue · 2 April, demo webinar · 30 April, beta in release notes · 14 May, launch event*. A step that shipped carries 🔧 and a claim 🗣️. An event carries its own grade marker, and a corporate event step carries none. No story with fewer than three steps shows. With no visible story, the section is left out, with no empty heading.

**What they claim.** Opens with the positioning block, below. Then the claims table, latest item first. Columns: Claim/Signal, Source, Origin & certainty (chips), Verdict/Notes. Show the top 5 by date. Older rows go in a toggle titled "Older claims", holding their own table. No legend above the table; the chips self-label.

**What they actually do.** Same table shape, Layer 2 evidence, "Older signals" toggle.

**Bets reading.** Shown on group 1 profiles by default. A user setting extends it to all groups. Each bet carries the three tags defined in `analysis-rules.md` §2.8: evidence class, conviction and distance from us. A bet missing a tag is excluded, not shown partial. Distance is named in one clause, as §2.8 requires.

**Where we win.** Green callout, 💚. Specific, documented advantages only, each a title-pair. Every line survives a rebuttal. Keep it coloured, it is the cheering-up moment.

**Do not fight here.** Yellow callout, ⚠️. Not optional on a group 1 profile. A profile with only wins is a sales sheet, not intelligence. Title-pairs.

**Working record.** Signal history is the audit record. It sits in a toggle at the bottom of the profile, titled by what is inside, and nothing is deleted when a profile is rewritten. Anything the body no longer shows moves there.

**Open questions.** Bold heading, then grey text. Never buried as plain grey with no heading.

**Tracked employees.** Via the Tracked Employees field. Do not duplicate as text.

---

## The positioning block

Opens the What they claim section, before the claims table. Three lines maximum, in title-pair form.

> **Positioning**
> Currently: [descriptor, verbatim]. Previously: [descriptor, verbatim], last seen [date].
> [One line of reading, only where there is a gap or a change.]

Line 2 carries both descriptors verbatim, never paraphrased, since the comparison is the point. Where the change date is a range rather than a date, write the range: "last seen as X in March 2024, first seen as Y in June 2026". Do not pick a midpoint. Press cadence is irregular and false precision here is worse than an honest range.

Line 3 appears only when there is something to read: a gap between the descriptor and the boilerplate, or a change since the last check. No change means two lines and nothing else, and line 2 names one descriptor: "Currently: [descriptor, verbatim], unchanged since [date]." Never write "no change" as a third line.

**Two fields, two speeds.** The descriptor is the one-line self-category in the lede of a press release, "X, the leader in Y, today announced". It moves first. The boilerplate is the standing About paragraph at the foot of the release. It moves late, and only on a decision. The distance between them is the finding: a gap means a shift in progress, alignment means a shift completed or none at all.

**What is not captured.** Homepage headline, navigation structure, product names, review-site category. Tested and dropped in September 2026: a homepage headline moves for search optimisation rather than positioning, navigation and product names are not reliably archivable, and review-site category has no retrievable history. The review-site category is recorded in the Evidence Registry as a present-state fact and reaches the profile only as a reading, never as a field.

**History.** A descriptor change is written to Signal history typed Positioning. The block says where they are now, the table says when it moved. Neither repeats the other.

---

## Signal history, all groups

*The audit record. One table, most recent first, on every profile regardless of group. Replaces the graded-bullet format used before September 4, 2026.*

| Date | Type | What happened | Grade | Source | Story |
|---|---|---|---|---|---|
| 2026-05-14 | Event | Launch event for automatic label checks | 🔧 Implement | `Self-declared` `✅ Confirmed` company events page | Label checks without asking suppliers |
| 2026-05-12 | Acquisition | Acquired an analytics start-up | | `Self-declared` `✅ Confirmed` company newsroom | |
| 2026-05-06 | Signal | Reviewers report the partner portal could be more intuitive | 🔧 Implement | `Self-declared` `✅ Confirmed` G2 | |

**Columns.**

*Date*, ISO format, most recent first. This is the exception to the prose date style elsewhere on the page, made so the table sorts and parses consistently.

*Type*, one of nine, closed: **Funding · Acquisition · Partnership · Integration · Senior hire · Ownership change · Positioning · Event · Signal.** Event is a moment the company stages or takes part in to show or explain something: a webinar, a summit, a demo day, a launch event, a talk at a conference. Signal is the catch-all for everything else that is not a corporate event or a positioning change. Anything that does not fit stays a Signal rather than earning a new type. Full definition: `analysis-rules.md` §2.5.

*What happened*, one clause. Not a paragraph. If it needs more, the detail belongs in the reality check or the changelog, not here.

*Grade*, 🗣️ Talk or 🔧 Implement with its marker, written as text, not as a chip. Signal and Event rows carry one. **Left empty on the seven other types**, which have no talk-versus-implement state. An empty Grade there is correct and complete, not an unfinished verdict.

*Source*, origin and certainty chips followed by the source name, linked where public.

*Story*, the name of the story the row is a step of (`analysis-rules.md` §2.10), written exactly as the story's other rows write it. Empty when the row is not a step. A table written before this column existed gets it at the next change, with empty cells on the older rows. A run may fill an older row's cell when it links that row to a story.

**All groups.** The medium form gains this section as its last standing section, same header, same table, same rules. Group 5 is the single exception: two short paragraphs, no headers, so an event there is written into the prose.

**No trailing summary line.** The section ends on the last table row, then the divider.

---

## Medium form, groups 2 to 4

Six sections, same beats as group 1 compressed to lines. No dual-axis scoring in the body (the profile's fields carry it). No wins / ahead split; the essential version lives in section 4.

Opens with one grey italic scan-context line. No form label.

| # | Section | Header | What it holds |
|---|---|---|---|
| 0 | What changed since the last scan | `## 🔄 Changelog since last scan` | Same rule as group 1, compressed. One grey italic scan-context line, then up to three title-pairs led by their date, then the impact callout if there is one. |
| 1 | What they are | `## 🧭 What they are` | Orientation. Category, base, size or funding, who they sell to. One or two lines. Durable, light re-verify each cycle. |
| 2 | What they claim | `## 🗣️ What they claim` | The positioning block, then their positioning in their own words, source-tagged. One or two lines. |
| 3 | What's actually true | `## 🔧 What's actually true` | The Layer 2 outside view, dated, source-honesty tagged. Reality-check-owned, refreshed monthly for all groups. If nothing this cycle: "No in-window signal, baseline only." in grey. |
| 4 | Where they touch us | `## ⚖️ Where they touch us` | Lead with the discovery in a title-pair (the key angle), then good-at and fall-short bullet blocks. The line a seller actually needs. |
| 5 | What would change the picture | `## ⚡ What would change the picture` | The escalation trigger, one concrete line. |
| 5b | What they build towards over time | `## 🧵 Stories` | Same rule as group 1: only a story with three steps or more, left out when there is none. |
| 6 | Dated log | `## 📈 Signal history` | The same table as group 1. Added September 2026, because a corporate event at a group 2 or group 4 company had nowhere to go. |

**The changelog is not optional on the medium form.** It was missing from v5 and earlier, so medium-form profiles carried their newest findings inside whichever section happened to fit. A reader could not tell what was current. Same section, same emoji, same rule as group 1, just shorter.

**Section 3 is reality-check-owned, all groups, monthly.** Re-scanned against the source types in `evidence-registry.md` with the recency filter each cycle; the footer date moves. Sections 1, 2, 4, 5 change only on a real shift, though section 1 gets a light glance each cycle.

**Where they touch us structure.** Lead with the single sharpest read as a title-pair, for example "The threat is a price anchor, not feature parity." Then two labelled bullet blocks, **They are good at:** (short, incisive, but explanatory enough to be useful) and **Where they fall short:** (short, incisive).

**Callouts on medium form.** An escalation or gate note is a coloured callout at the very top: red background and 🚩 for an active escalation; once closed, the grey ✅ callout, the same as group 1. Title-pair inside, condensed to the verdict plus the load-bearing facts only, three lines not five. The rest of the reasoning goes in the body, not the callout.

**Promotion rule.** A group 2 genuinely competing on our core drivers can earn the full group 1 template. Medium form is the floor, not a ceiling.

Group 3 may use `## 🤝` in place of section 5, for the partnership angle or, for a service competing for the same budget, how that budget is split. Group 5 gets two short paragraphs, no headers, and is read into the market lens. It carries a threat score only when the operator set one (`analysis-rules.md` §1).

---

## The profiles hub

*Every profile is reached from one hub. How each read layer draws it: `read-layer-adapters.md`, Profiles hub.*

The hub serves one job: who each competitor is, their latest signal, and whether they acted on it or only talked. It is not the profile repeated, so it stays short.

- **Two orders, both sorts, never grouped.** By threat: Threat score high to low, then group. By group: group 1 first, then Threat score high to low.
- **Each row links to its profile.** The profile opens on its own, so a reader can share or extract one competitor at a time.
- **Latest signal** is the newest Signal history row: its date, then what happened. When two rows share that date, the first one listed counts. A row dated only by month or year never counts as the newest. A group 5 profile has no table, so its latest signal is the newest dated event in its two paragraphs.
- **Latest signal graded** is that row's grade, Talk or Implement, empty when the row has none. It is not the profile's Talk/Implement field, which grades the competitor as a whole.
- **The three are fields too:** Latest signal on (the row's date), Latest signal (what happened) and Latest signal graded. Every run that changes a profile rewrites them from its latest signal as defined above, so the hub reads the same on every read layer. The check script compares them with the newest Signal history row; a group 5 profile has no table, so its fields are checked against the read layers only. A profile written before these fields existed gets them at its next change.
- **Talk/Implement stays on the profile, off the hub,** until its method is defined.

---

## Inline markers, mandatory

*From `language-guidelines.md` Part 1.*

- Every verdict chip in a table: `🗣️ Talk` or `🔧 Implement`.
- Every reality-check verdict line: same, in the quote block.
- Every Signal history row typed Signal or Event carries its grade marker. The seven other types carry none, deliberately.
- Every graded step in a Stories line carries its marker, 🗣️ or 🔧.
- Certainty chips wherever origin is given: `✅ Confirmed` · `🟠 Reported` · `◽ Inferred`.
- 🔥 on the sharpest signal, if there is one.
- 🚩 for a gate awaiting a human, ✅ once closed.
- 🗑️ on a retired entry, kept not deleted.
- Never an inline marker as a section header.

Threat scores are **not** restated in the page body. The Threat score field carries them, and each read layer draws it with its colour (`read-layer-adapters.md`, Profile fields). Talk/Implement is restated in the body because it applies per claim.

---

## Two checks after every write, both reported

**These are different checks and passing one does not imply the other.** A page can render perfectly and still break every formatting rule the system has. That failure happened on September 4, 2026: a profile was read back, confirmed as rendered, and shipped carrying a 600-word unstructured changelog, no grey scan line, no colour register and section emoji used as prose prefixes.

**Check one, does it render.** A read layer can fail silently: a bad block writes "successfully" but renders as raw text. After any write that includes a toggle, callout, table, chip or column, **read the page back and inspect what returned before calling it done.** What to look for on each read layer: `read-layer-adapters.md`.

**Check two, does it comply.** Run the pre-flight in `language-guidelines.md` Part 1 against what came back, and **state which items passed rather than asserting the page is done.** The items that get skipped most: grey italic on every subtitle and legend line, inline markers everywhere the list requires them, a section emoji on every header and never an inline marker, two-axis scores shown together with both markers, and no em dashes.

**After a write that coincided with a connection warning or a timeout, read the page back before retrying.** A reconnect can land the same write twice, and a timeout is not proof that nothing was written.

---

*v16*