# Competitor Profile Template

*The structure for a competitor profile. This template names elements, never a surface's syntax: how each element is written in the data folder lives in `docs/data-contract.md` (Items in files), and how each is drawn on each read layer lives in `read-layer-adapters.md`. The emoji system and the mandatory inline markers all live in `language-guidelines.md` Part 1. `voice.md` holds the company's register and every say and never-say word rule, layered on top; when it is empty, Language Guidelines applies alone.*

---

## Reader-facing vs internal

**The page body must contain nothing that only makes sense to the people building the system.** No form labels, no build scaffolding, no section subtitles written into the file. Each section's subtitle is fixed, listed in the section table below, and drawn by the read layer. One exception: a starter profile's last line (Starter profile, below) tells how to fill it in sooner, since the page is visibly thin until then.

**Do not write a header table in the page body.** Category, Website, LinkedIn, AI-native, Group, Group rationale, Deals lost, Real threat, Threat score and the other Competitor Profiles fields in `docs/data-contract.md` are fields of the profile, kept in its file in the data folder. Each read layer draws them in its own place (`read-layer-adapters.md`, Profile fields). Reproducing them in the body puts the same facts in two places and they drift.

**No company name in a section heading.** A fork inherits this template unchanged, and a heading carrying our company name is a defect it would have to edit. Write "Where we win", not our own name.

**No person's name in the body.** A decision is written as the operator's, never as a named person's, and the profile carries no signature line.

**Readers see the current picture, not the audit record.** Signal history and the Working record (Earlier changes, Older claims, Older evidence, closed decisions) are kept in the profile. No reader page draws them. On Notion, where the page is also the store, they sit in one closed Working record toggle (`read-layer-adapters.md`, Working record). The operator reads them in the data folder or asks for them.

---

## The item (the one shape for every point)

Every point a profile stores is an item: What changed, Reality check, What they claim, What they actually do, Where we win, Do not fight here, the lead of Where they touch us, What would change the picture and decisions. An item has these parts, each stored apart, so every read layer draws the same item the same way and a fix is made once.

| Part | What it holds | Required |
|---|---|---|
| Title | A short line that says the point, sentence case, no final period. Never a type word (Signal, Event, Change, Claim) and never a number | Always |
| Body | One or two sentences that explain it, subject and verb kept (`language-guidelines.md`, Sentence shape) | Always |
| Read | The day the system read it, ISO date | Always |
| Dated | The source's own date, ISO, a month (`2026-10`), or `undated` | When the item has a source |
| Threat | The threat the run gave it, in the sheet's form: `High 4/5`, `Moderate 3/5`, `Low 2/5` (`analysis-rules.md` §3) | On What changed, What they claim and What they actually do, when a run scored it |
| Talk/Implement | `Talk` or `Implement` | On What changed, What they claim and What they actually do, when it applies |
| Story | The story name, written exactly as its other rows write it | When the item is a step of a story |
| Origin | `Self-declared` or `Independent` | When the item has a source |
| Certainty | `Confirmed`, `Reported` or `Inferred` | When the item has a source |
| Sources | One or more named links | When the item has a source |
| Verdict | `Talk` or `Implement`, then one short clause of consequence for us | On Reality check items only |
| Status | `Open decision` or `Decided` | On decision items only |
| Sharpest | `yes` on the one sharpest item, if there is one | Optional |
| Note | A longer reading, only when the body cannot hold it | Optional |

**One date per item.** Read is the one date a reader sees on an item. Dated, the source's own date, is kept apart and shown only where the read layer offers it on the source (on a Claude page, in the source's tooltip). Words like "page modified", "undated" or a publish date never go in the title or the body.

**Type words stay data.** Signal, Event, Change and Claim are stored as the Type of a Signal history row and never written as a label in an item's title or body. Talk/Implement, threat and the story carry the meaning.

**Threat is the item's own.** It is the score the run gave that point when it scored it, written once with the item and never changed. It is not the competitor's Threat score. An item no run scored keeps no Threat: a threat is never guessed after the fact.

**Old items stay as they are.** An item written before this version, without its parts apart, is kept as written. A run writes every new item in this shape and never rewrites an old one by guess: an old item is rewritten only when a run reads its source again, and its Read date is then that run's date.

**Moving to the item shape, section by section.** The first run that writes a new item into a section still in the old form makes these mechanical moves, and nothing else. An old Working record heading below level 2 is raised to `## 🗃️ Working record` first, so what moves lands under it.

- An old claims or evidence table moves, as written, to the Working record under Older claims or Older evidence, so the section holds items only and stays newest first.
- The old What changed points move, as written, to the Working record under Earlier changes.
- The section's stored subtitle line and an old signature or "Last scan" footer line are dropped: subtitles are fixed by the read layer, and the scan date comes from the run record.

An old section heading is renamed to its current name at the start of the run, without asking (`docs/data-contract.md`, Renamed fields).

---

## The date rule (the trust rule)

Too many dates is the single biggest thing that destroys trust in a profile. A reader cannot tell current from historical, so the whole page reads as stale.

- **One authority date per page.** The last-scan date is the date of the newest run record that changed the profile. Each read layer shows it once, in the page's system row or footer. It is never written into the body.
- **One date per item**, its Read date (The item, above).
- **No trailing date-summary lines.** A section ends on its last item. Do not add a grey "nothing found in month X" line. It reads as a second, competing timestamp.
- **One exception, the Signal history table**, which keeps ISO dates in its own columns so it sorts and parses consistently.

---

## Full shape, group 1

Section order, top to bottom. Identity first, then what is current, then the analysis, then the evidence. Each section's subtitle is fixed and drawn by the read layer, never stored in the file.

| # | Section | Header | Subtitle | Holds |
|---|---|---|---|---|
| 1 | What they are | `## 🧭 What they are` | none, it is the lede | One paragraph: what they are, base, size or funding, who they sell to |
| 2 | What changed | `## 🔄 What changed` | What changed since we last looked? | Decision items first, then at most three items, then the threat line |
| 3 | Reality check | `## 🤷 Reality check` | Do they deliver what they claim? | Reality check items |
| 4 | What they claim | `## 🗣️ What they claim` | What do they say about themselves? | The positioning block, then the latest five claim items |
| 5 | What they actually do | `## 🔧 What they actually do` | What can we verify? | The latest five evidence items |
| 6 | Bets reading | `## 🗺️ Bets reading` | Where are they heading? | Group 1 by default, extendable by user setting |
| 7 | Stories | `## 🧵 Stories` | What do they build towards over time? | Visible stories only; left out when there is none |
| 8 | Where we win | `## 💚 Where we win` | Where do we hold the advantage? | Items, specific and documented |
| 9 | Do not fight here | `## ⚠️ Do not fight here` | Where are they ahead? | Items, not optional on group 1 |
| 10 | Open questions | `## ❓ Open questions` | What we cannot answer yet | A numbered list |
| 11 | Signal history | `## 📈 Signal history` | not shown to readers | The dated table, below |
| 12 | Working record | `## 🗃️ Working record` | not shown to readers | Earlier changes, Older claims, Older evidence, closed decisions |

**What they are.** One paragraph, the lede. Said once: no other section restates what they are. The sharpest reason they matter to us is the Real threat field, one sentence, not a section.

**Decisions.** A decision that waits on the operator (a group change, a threat change, a baseline revision) is an item at the top of What changed, with a Status part: `Open decision` while it waits, `Decided` once the operator answers, with the decision in one sentence as its body. A level named in a decision is written "<Level> threat <n>", such as *Threat raised from Low threat 2 to High threat 5*, never "High 4" (`docs/design-system.md` R4). Decision items do not count towards the three. A decided item stays one cycle, then moves to the Working record.

**What changed.** At most three items, the changes found since the last scan, newest first by Read date. The last scan is the previous run of any kind that read this competitor (weekly, flash or monthly). A run that finds nothing new leaves the items as they are: the previous items stay until a run writes new ones. Only when a run writes new items here do the previous ones move to the Working record, under Earlier changes, with every part kept. For an adjacent, partner or emerging profile, a new change counts only if it clears the eventfulness bar (`analysis-rules.md` §1, set in `configuration.md`); a continued or escalating signal already being tracked is not re-gated, and group 1 logs movement regardless. After the items, one threat line in one of three forms: `Threat stays 4`, `Threat up from 3 to 4` or `Threat down from 4 to 3`. The line says nothing else: the scan date is the page's, not the section's.

**Reality check.** Each gap is an item whose parts read:

1. **Title:** the question, ending with a question mark, such as "Do supplier answers carry across buyers?".
2. **Body:** what we found, one or two sentences. If it takes more, the gap is not yet understood well enough to publish.
3. **Verdict:** `Talk` or `Implement`, then one short clause of consequence for us, such as `Talk, reuse stops at each buyer's own account`.
4. **Origin, Certainty, Sources, Read and Dated**, as on every item.
5. **Note**, optional, the longer reading.

The verdict is our reading (`language-guidelines.md`, Our reading): public sources put side by side, never a statement the company confirmed. A read layer that labels it says "Our reading". What does not belong here: speculation about why a competitor's documents disagree, unless it changes what a seller does, and any gap whose verdict is about the limits of our own evidence. Those are coverage limits and they go in Open questions.

**What they claim.** Opens with the positioning block, below. Then the latest five claim items, newest first by Read date. Older claim items move to the Working record, under Older claims.

**What they actually do.** The latest five evidence items, Layer 2, newest first by Read date. Older ones move to the Working record, under Older evidence.

**Bets reading.** One item per bet. Each bet carries the three tags defined in `analysis-rules.md` §2.8: evidence class, conviction and distance from us. A bet missing a tag is excluded, not shown partial. The evidence classes and the distance are stored as parts (`- Evidence:`, `- Distance:`) and drawn as the item's meta line; conviction is the How committed they are text. What it means for us closes the item and names the distance in one clause, as §2.8 requires; a Claude page draws it as the What's for us callout (`docs/design-system.md` C1) with its own label. Notion and a Claude doc draw the bet as an item, its tags as a grey meta line, How we know and How committed they are as title-pairs, What it means for us as the blue callout and the Read date as a grey line (`read-layer-adapters.md`, Blocks with a drawn form of their own). Stored as:

```
### <the bet, one line>
- Evidence: <Shipped product>, <Partnership>
- Distance: <On our path | Adjacent | Divergent>
- Read: <ISO date>

**How we know**
<The evidence, one or two sentences.>

**How committed they are**
<The conviction: what they spent to make it true.>

**What it means for us**
<Where it lands against our direction, naming the distance in one clause.>
```

**Stories.** Each visible story (`analysis-rules.md` §2.10): a story with three steps or more, and no Not a story line for it under Your answers in `configuration.md`. Each story is written as its name, its step count and the month of its first step, then its steps oldest first, each a date and a few words. The steps are the Signal history rows whose Story cell carries the name. No story with fewer than three steps shows. With no visible story, the section is left out, with no empty heading.

**Where we win.** Items, each a specific, documented advantage that survives a rebuttal. As many as the evidence holds, stacked.

**Do not fight here.** Items, each a place where they are ahead. Not optional on a group 1 profile: a profile with only wins is a sales sheet, not intelligence.

**Open questions.** A numbered list, one question per line, each ending with a question mark.

**Tracked employees.** Via the Tracked Employees field. Do not duplicate as text.

---

## The positioning block

Opens the What they claim section. Three parts, stored apart:

| Part | What it holds |
|---|---|
| Quote | Their current descriptor, verbatim, in quotation marks |
| Previously | Their previous descriptor, verbatim, then `last seen [date]`; left out when it never changed |
| Reading | Our one-line reading, only where there is a gap or a change; left out otherwise |

The quote and the previous descriptor are never paraphrased, since the comparison is the point. Where the change date is a range rather than a date, write the range: "last seen as X in March 2024, first seen as Y in June 2026". Do not pick a midpoint. Never write "no change" as a reading.

**Two fields, two speeds.** The descriptor is the one-line self-category in the lede of a press release, "X, the leader in Y, today announced". It changes first. The boilerplate is the standing About paragraph at the foot of the release. It changes late, and only on a decision. The distance between them is the finding: a gap means a shift in progress, alignment means a shift completed or none at all.

**What is not captured.** Homepage headline, navigation structure, product names, review-site category. Tested and dropped in September 2026: a homepage headline changes for search optimisation rather than positioning, navigation and product names are not reliably archivable, and review-site category has no retrievable history. The review-site category is recorded in the Evidence Registry as a present-state fact and reaches the profile only as a reading, never as a field.

**History.** A descriptor change is written to Signal history typed Positioning. The block says where they are now, the table says when it changed. Neither repeats the other.

---

## Signal history, all groups

*The audit record. One table, most recent first, on every profile regardless of group. Not shown to readers.*

| Date | Type | What happened | Talk/Implement | Threat | Source | Story | Read | Title |
|---|---|---|---|---|---|---|---|---|
| 2026-05-14 | Event | They showed label checks that run without asking suppliers | 🔧 Implement | 🔴 High 4/5 | `Self-declared` `✅ Confirmed` company events page | Label checks without asking suppliers | 2026-05-18 | Launch event for automatic label checks |
| 2026-05-12 | Acquisition | They acquired a small analytics team to grow their reporting | | | `Self-declared` `✅ Confirmed` company newsroom | | 2026-05-18 | Bought an analytics start-up |

**Columns.**

*Date*, the source's own date, ISO format, most recent first.

*Type*, one of nine, closed: **Funding · Acquisition · Partnership · Integration · Senior hire · Ownership change · Positioning · Event · Signal.** Event is a moment the company stages or takes part in to show or explain something: a webinar, a summit, a demo day, a launch event, a talk at a conference. Signal is the catch-all for everything else that is not a corporate event or a positioning change. Full definition: `analysis-rules.md` §2.5. The type is data: it is never written into a title or a body.

*What happened*, one clause. Not a paragraph.

*Talk/Implement*, 🗣️ Talk or 🔧 Implement with its marker. **Every row carries one, whatever its type.** A corporate event is Implement when it is in effect and Talk when it is announced for later; Positioning is Talk (`analysis-rules.md` §2.5). The column was named Grade before this version; a table that still says Grade is read the same (`docs/data-contract.md`, Renamed fields).

*Threat*, the score the run gave this signal, with its marker, in the sheet's form: `🔴 High 4/5`, `🟡 Moderate 3/5`, `⚪ Low 2/5`. Written once and never changed. Empty when no run scored the signal: the seven corporate event and positioning types, and every row written before the column existed. A run never fills an older row's cell.

*Source*, origin and certainty, then the source name, linked where public.

*Story*, the name of the story the row is a step of (`analysis-rules.md` §2.10), written exactly as the story's other rows write it. Empty when the row is not a step. A run may fill an older row's cell when it links that row to a story.

*Read*, the day the system read it. Empty on rows written before this column existed.

*Title*, the row's short title, as on an item. Empty on rows written before this column existed.

**New columns on an old table.** A table written before Threat, Story, Read or Title existed gets each missing column at its next change, in the order above (Threat after Talk/Implement, Story after Source, then Read and Title last), with empty cells on the older rows. Columns keep this order: the checks read them by position. An older header that still says Grade keeps that word until the rename.

**All groups.** The medium form gains this section too, same header, same table, same rules. Group 5 is the single exception: two short paragraphs, no headers, so an event there is written into the prose.

---

## Medium form, groups 2 to 4

Same beats as group 1, fewer sections, with the same item shape. No dual-axis scoring in the body (the profile's fields carry it).

| # | Section | Header | Subtitle | Holds |
|---|---|---|---|---|
| 1 | What they are | `## 🧭 What they are` | none, it is the lede | One paragraph |
| 2 | What changed | `## 🔄 What changed` | What changed since we last looked? | Same rule as group 1, decision items included |
| 3 | What they claim | `## 🗣️ What they claim` | What do they say about themselves? | The positioning block, then up to two claim items |
| 4 | What they actually do | `## 🔧 What they actually do` | What can we verify? | Evidence items. Reality-check-owned, refreshed monthly. With nothing in window, no item |
| 5 | Where they touch us | `## ⚔️ Where they touch us` | How do we compare? | One lead item (the sharpest read), then **They are good at** and **Where they fall short**, each a short list |
| 6 | What would change the picture | `## ⚡ What would change the picture` | What would make them more dangerous? | One item, the escalation trigger |
| 7 | Stories | `## 🧵 Stories` | What do they build towards over time? | Same rule as group 1 |
| 8 | Open questions | `## ❓ Open questions` | What we cannot answer yet | A numbered list |
| 9 | Signal history | `## 📈 Signal history` | not shown to readers | The same table as group 1 |
| 10 | Working record | `## 🗃️ Working record` | not shown to readers | Older items |

**What they actually do is reality-check-owned, all groups, monthly.** Re-scanned against the source types in `evidence-registry.md` with the recency filter each cycle. On the medium form, a weekly run writes What changed and Signal history only; the monthly reality check writes the claim and evidence items. Sections 1, 3, 5 and 6 change only on a real shift.

**Promotion rule.** A group 2 genuinely competing on our core drivers can earn the full group 1 template. Medium form is the floor, not a ceiling.

Group 3 may use `## 🤝 The partnership angle` in place of section 6, for the partnership angle or, for a service competing for the same budget, how that budget is split. Group 5 gets two short paragraphs, no headers, and is read into the market lens. It carries a threat score only when the operator set one (`analysis-rules.md` §1).

---

## Starter profile

*The first profile a listed competitor gets, before its full profile exists.*

A competitor on the competitor list with no profile gets a starter profile from the next weekly run's write plan (`weekly-digest` Phase 1, Step 7), so every competitor a reader sees has a profile from the first digest. Nobody is asked: the competitor list already holds the operator's choice of name and group.

- **Fields.** Name as the competitor list gives it. Group in its value form, `1 · Direct competitors` to `5 · Alternatives buyers already use`, from the heading the name sits under; a name under To sort gets `To sort`, and a name under an older Tier heading gets the group of the same number. Website, and any identifier, only when the list gives them. Group rationale from the list's note, when it has one. Every other field, Deals lost included, is written with its key and left empty. Nothing is invented and nothing is searched for this profile.
- **Body.** One section, `## 🧭 What they are`, holding what the list says about the company in one or two sentences, or nothing when it says nothing. Then the line below, on its own, in italics, with the competitor's name in place of [name]. It is the one operator line a reader page holds (Reader-facing vs internal), and it marks the profile as a starter:

*This profile holds only the basics for now and fills in on its own over the coming weeks. To fill it in sooner, write "update the profile of [name]" in a chat in your competitive intelligence project.*

- **Filled in by a run.** Each weekly run fills in the starter profile of every competitor its edition names, then up to 3 more, group 1 first (`weekly-digest` Phase 2, Step 7). The full profile replaces the starter at the same address, and the line above goes.

---

## The profiles hub

*Every profile is reached from one hub. How each read layer draws it: `read-layer-adapters.md`, Profiles hub.*

The hub serves one job: who each competitor is, how much of a threat, and when they last did something. It is not the profile repeated, so it stays short.

- **Two orders, both sorts, never grouped.** By threat: Threat score high to low, then group. By group: group 1 first, then Threat score high to low.
- **Each row links to its own profile**, at that profile's own address. The profile opens on its own, so a reader can share or extract one competitor at a time.
- **No scan date per row.** The scan date is said once, for the whole hub, from the newest run record.
- **Latest signal** is the newest Signal history row: its date, then what happened. When two rows share that date, the first one listed counts. A row dated only by month or year never counts as the newest. A group 5 profile has no table, so its latest signal is the newest dated event in its two paragraphs.
- **Latest signal graded** is that row's Talk/Implement. It is empty only on an older row not yet graded (`scripts/check-data.py` names it as `TO GRADE`). It is not the profile's Talk/Implement field, which grades the competitor as a whole.
- **The three are fields too:** Latest signal on (the row's date), Latest signal (what happened) and Latest signal graded. Every run that changes a profile rewrites them from its latest signal as defined above, so the hub reads the same on every read layer. The check script compares them with the newest Signal history row; a group 5 profile has no table, so its fields are checked against the read layers only. A profile written before these fields existed gets them at its next change.
- **Talk/Implement stays on the profile, off the hub,** until its method is defined.

---

## Inline markers

*From `language-guidelines.md` Part 1.*

Items store plain words (`Implement`, `High 4/5`, `Confirmed`); each read layer draws the marker that goes with each word (`read-layer-adapters.md`, Chip). The Signal history table keeps its markers in its cells, as since version 2.9.0, and old items keep the markers they were written with.

- 🔥 on the sharpest signal, if there is one: stored as a `Sharpest: yes` part on that item.
- 🗑️ on a retired entry, kept not deleted.
- Never an inline marker as a section header.

Threat scores are **not** restated in the page body. The Threat score field carries the competitor's score, and each read layer draws it with its colour (`read-layer-adapters.md`, Profile fields). An item's own Threat is a different thing: the score of that one point.

---

## Two checks after every write, both reported

**These are different checks and passing one does not imply the other.** A page can render perfectly and still break every formatting rule the system has. That failure happened on September 4, 2026: a profile was read back, confirmed as rendered, and shipped carrying a 600-word unstructured changelog, no grey scan line, no colour register and section emoji used as prose prefixes.

**Check one, does it render.** A read layer can fail silently: a bad block writes "successfully" but renders as raw text. After any write that includes a toggle, callout, table, chip or column, **read the page back and inspect what returned before calling it done.** What to look for on each read layer: `read-layer-adapters.md`.

**Check two, does it comply.** Run `scripts/check-data.py` on the data folder. It prints a `TO FIX` line, with the fix, for a new item without a title, a body or a Read date, a reality check item without its question mark, Verdict, Origin, Certainty, Sources or Dated, a Dated that is not a day, a month or undated, a type word used as a label, and more than three What changed items. A `TO FIX` line never stops the run. The run lists each one at its end, with its fix. On a new-form profile it also prints one for a new Signal history row without a Title, a Read date, Talk or Implement or, on a Signal or Event row, a Threat, and a word listed under Never stored in `language-guidelines.md` inside a new item or a new row (`docs/data-contract.md`, Checked content). Then run the pre-flight in `language-guidelines.md` Part 1 against what came back, and **state which items passed rather than asserting the page is done.**

**After a write that coincided with a connection warning or a timeout, read the page back before retrying.** A reconnect can land the same write twice, and a timeout is not proof that nothing was written.

---

*v24*
