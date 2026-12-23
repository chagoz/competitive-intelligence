# Monthly Review Template

*One page per month, produced by the monthly reality check. Replaces the previous pair of sibling pages, a review and a working record, which carried the same month and date and were indistinguishable from outside.*

*It names elements (a grey italic line, a source block, a toggle, the yellow highlight), never a surface's syntax: how each is drawn on Claude Doc, Claude Artifact, Notion or a file lives in `read-layer-adapters.md`. One source, drawn onto each read layer, so there is no copy to keep in step.*

*Who this is for: Product, Sales and C-level. A reading document, not a research archive. Voice rules live in `language-guidelines.md` Part 3: observational, impact first, proof at the close, altitude rule, data-sufficiency gate. `voice.md` holds the company's register and every say and never-say word rule, layered on top; when it is empty, Language Guidelines applies alone.*

---

## Section order

| # | Section | Heading |
|---|---|---|
| 1 | Header stamp and context | Two grey italic lines |
| 2 | The things to remember | Section heading, by the count: 🎯 One thing to remember, 🎯 Two things to remember or 🎯 The three things |
| 3 | Key learnings, one per confirmed learning, none with one learning | Section heading, [emoji] [the finding, as a sentence] |
| 4 | The market lens | Section heading, 🌐 What changed in the category |
| 5 | Where the opportunity sits | Section heading, 💪 Where the opportunity sits |
| 6 | Data-sufficiency note | Section heading, 🔍 Data-sufficiency note |
| 7 | Working record | Toggle, titled Working record, [month] |
| 8 | Two closing lines | Grey italic |
| 9 | Footer stamp | Grey italic: the authority date and the version. No author: who ran it shows once, in the page footer (`digest-template-structure.md`) |

Sections 4 and 7 are new as of September 2026. Everything else is the shape the August 2026 edition already used and which worked.

**Two heading levels maximum.** This is decision support, not reference documentation. Every heading lands in the table of contents, and more levels make it unreadable. Structure below H2 uses dividers and bold paragraph titles.

---

## Section 1, header stamp and context

Two grey italic lines. The first is the header stamp, which names no author. The second is the context, and it opens with the window the review covers, with both dates, then the setting it came from:

- Calendar month: *Covers 1 November 2026 to 30 November 2026, calendar month.*
- Rolling: *Covers 7 November 2026 to 6 December 2026, rolling month.*

The rolling window is the 30 days that end the day before the research pass, here a pass run on 7 December.

The window comes from the Monthly review window setting in `configuration.md`. A review without this line fails the monthly check.

---

## Section 2, the three things

The learnings confirmed at the editorial gate, at most three. The heading follows their count: 🎯 The three things for three, 🎯 Two things to remember for two, 🎯 One thing to remember for one. A thin month is never padded to three: no weaker finding is added to fill the section.

With three or two, each is a bold lead sentence carrying the finding, then one or two sentences of explanation, as a numbered list, and the key learnings follow in Section 3.

With one learning, it is shown once, in full, inside One thing to remember: the bold thesis line, the prose, the source block and What's for us, as a key learning is written in Section 3. There is no numbered summary and no key learning section repeating it, so the next section is the market lens.

The grey subtitle reads *Confirmed at the editorial gate on [date].*, such as *Confirmed at the editorial gate on 1 December 2026.* In a thin month it adds why in one short sentence, such as *Confirmed at the editorial gate on 1 December 2026. Only one learning reached the gate this month.* It stands under the heading at every count, one, two or three. That is the trust signal for the whole page.

---

## Section 3, key learnings

**Headers are the finding, not a standing name.** "The suite that beats us just raised a new round", not "Competitor activity". Impact first, per Part 3. This is why the section names change every month and should.

**Header emojis come from the Part 1 table.** Never an inline marker. The threat circles mean a score and must not be borrowed as section symbols; a reader who sees one in a heading reads the whole section as scored.

**Shape of each learning.**
Bold thesis line, then prose. Then the source block, grey italic, carrying both axes with their markers, the origin chip, the link, the date and the certainty chip. One source line per source, so a reader can check each claim separately.

**Yellow highlight** on the single sentence that carries the surprise. One per learning at most, often none. Where the read layer draws no highlight (`read-layer-adapters.md`, Yellow highlight), the sentence is placed by what it is: in a competitor's own words, a quote with who said it; about us, in the What's for us callout; otherwise, plain at the end of the learning's body.

**How many.** One per learning confirmed at the gate, when there are two or three. With one learning there is none: it is shown in full in Section 2. A key learning that cannot carry its own section header is not a key learning.

---

## Section 4, the market lens

*New. Full rule: `analysis-rules.md` §2.6.*

**What it holds.** Three to five observations about the category rather than about a company, drawn from the Theme Watch activity matrix in the working record below, then Who owns whom, drawn from the profiles' Signal history and not counted in the three to five.

**Where the observations come from.** Five inputs the cycle already collected: the platforms the category sits on, regulatory movement itself, unattributed losses read as buyer behaviour, who owns whom, and companies named by prospects that we do not track.

**Who owns whom.** Always present, as the last paragraph of the section, under the bold title **Who owns whom**. One line per change, stored as `- **<Company>** · <status> · <what changed, with its date>, [<source>](<url>)`. The status is one of three words: New owner (a tracked company was sold or merged, with its new owner named in the note), Bought (a tracked company bought another one, named in the note) or Renamed (with its new name in the note). A deal between two tracked companies is one line. A change found late by the look-back is listed once, its note ending "found late". Then, when two or more changes point the same way, one sentence on the trend, for example several carbon tools joining one owner. A Claude page draws the lines as compact rows (`docs/design-system.md` L2) under the table title; Notion and a Claude doc draw each line as a title-pair, its note as a grey line (`read-layer-adapters.md`, Blocks with a drawn form of their own). If nothing changed, one grey line: *No tracked company changed owner or name this month.*

**Stories that built.** After the observations and before Who owns whom, under the bold title **🧵 Stories that built**. One line per visible story that gained a step this month (`analysis-rules.md` §2.10), stored as `- **<story name>**, step <n>: <latest step>. Told by <Company> and <Company>. <Status>.` The step count is the story's signals so far; the latest step is this month's step in a few words, with no date (the edition carries the month); Told by names every competitor in the story, so the number of competitors is read from it; the status is the story's own (`story-template.md`). For example *- **Label checks without asking suppliers**, step 4: a beta in its release notes. Told by Sorrel. Growing.* A market story, told by two or more companies, comes first. A Claude page draws the lines as the stories table (`docs/design-system.md` L3): Story with the story icon, Signals, Status, and under the name the latest step and "N competitors" with their names in a tooltip. Notion and a Claude doc draw the same table, the latest step and "N competitors: names" as a grey line under the name (`read-layer-adapters.md`, Blocks with a drawn form of their own). If no story built, the paragraph is left out.

**Labelling.** An observation from the not-ours block of the matrix says so in the sentence. Never presented as one of our theme watches. The reader must be able to tell the difference between a change in the market and a change of ours.

**Why it sits here.** After the company learnings and before the opportunities, because an opportunity should be able to draw on both.

**If nothing changed.** One grey line saying so, and Who owns whom still follows. Do not pad it to reach three. A genuinely quiet category is a finding. For an adjacent, partner or emerging competitor, changed means a change that clears the eventfulness bar (`analysis-rules.md` §1, set in `configuration.md`); a claim with no observable change behind it does not count. Group 1 always appears.

---

## Section 5, where the opportunity sits

A numbered list, divider between each item. Observation plus why it matters, never an instruction. No imperative verb opening an item.

Each opportunity carries its proof, in the same source-block form as a key learning, where the proof is external.

Three is a comfortable maximum. This section is what the scanning reader is hunting for, so it needs to stay findable rather than becoming a list.

---

## Section 6, data-sufficiency note

Grey italic. States how many reality checks exist, and therefore whether the page is reporting current state or direction of travel. Two points are not a trend.

Also records any group change made at this gate, with a pointer to where the reasoning lives.

---

## Section 7, the working record

Toggle, titled Working record, [month]. Holds the full research pass, in these parts:

- Lost deals in the period: the lost-deal table, with the unattributed rows kept and read rather than discarded
- Direct competitors to recheck: each with the operator's answer, or none
- Theme Watch activity matrix
- Not kept this month: the key learning candidates the gate did not keep, each with why, so the cut stays visible
- Follow-ups closed: those closed this cycle
- Registry and record corrections: those made this cycle
- Dates to read with care: dates that look sure but are not, such as a listing with no posting date
- What this month did not read: each source or question that could not be reached, and why, stated honestly

**Each part name stands alone on its line.** Its items follow it, one paragraph each, and no part is exempt: when Lost deals in the period holds one sentence rather than a table, it is still its name alone, then one bold title and its line. A lost-deal table may follow the part name directly.

**A part with nothing to show this month is left out.** No "None this month" and no line saying the part is empty.

**Each thing is said once.** It appears under the part that explains it best, and a second reason goes in its lines. A source or input that was not read is named once, under What this month did not read, and the parts it would have filled, such as Lost deals in the period or Direct competitors to recheck, are left out that month. A source already named in the Theme Watch gap line under the table is not named again under What this month did not read.

**Each item is a bold title on its own line, then one or two plain lines.** The title names the thing, such as a company's announcement or a source, and is never a bullet. The lines say what is known and why it was kept out, read with care or not read. Two items never share a paragraph. Stored, the title line ends in a backslash, a hard line break (`read-layer-adapters.md`, Title-pair).

**Plain words only.** The reader meets the record on the page, so it is written for them, not for the method. No labels that weigh a case, and no names of research steps or stores. Say what was found and what is missing, as in the example: "The filing has no date, so it can't be placed in November." `monthly_check.py` fails an old part name, items joined in one paragraph, and a method word on its list.

**Never linked as a read.** It is the audit trail. The review above is the document.

**Why it lives here rather than as its own page.** Two sibling pages with the same month and date are indistinguishable from outside, and readers stopped being able to tell which one to open.

**Open question, September 4, 2026.** Whether the Theme Watch matrix belongs outside the toggle. The market lens is already the matrix's read, in the open, so the question is whether a reader needs the grid itself or only the observations drawn from it. Unresolved, revisit at the next template review.

---

## The Theme Watch activity matrix

Inside the working record toggle. The system's only market-level object: indexed by theme, not by company, read across every tracked company.

| Theme watch | Activity this cycle | Since last cycle | Reading |

**Every active row stores its score and its Talk or Implement.** The Reading cell opens with the row's marks in the sheet's form, then its sentence: `🔧 Implement · 🔴 High 4/5 · <reading>`. Talk or Implement follows `analysis-rules.md` §3: the row takes it when all its signals agree, and leaves it out when they are mixed or carry none (`⚪ Low 2/5 · <reading>`). The score is the threat the run gives the row, so a Claude page writes it "High threat 4" like every other threat and never a bare level.

**Quiet rows and unread themes.** A row with nothing this cycle reads `Nothing this cycle` in Activity, an empty Since last cycle and `⚪ Quiet` as its Reading. A theme the run could not read is not a row: it is a gap line right under the table (`digest-template-structure.md`, Gap line). Unread themes that share a reason share one line, such as `*Not scanned, no web search this run: Approval workflow, Evidence trail, Pricing.*`; a theme alone reads `*Not scanned: <theme>, <reason>.*`.

**Drawn on a Claude page** as one item per active row (`docs/design-system.md` I1): the theme as title, the meta line (Talk or Implement when stored, the threat, then New signal when it is new), the reading as body, and Activity this cycle as a facts row, with Since last cycle beside it when it is Heating, Cooling or Unchanged. Quiet themes share one grey line, *Quiet this cycle: <theme>, <theme>.*, and the gap lines under the table are drawn as they are stored, with the alert icon, after the quiet line. No legend line sits above the table: the meta line says the level in words. Notion and a Claude doc draw the same items from the read layer guide's own pieces, the meta line and Activity this cycle as grey lines, Since last cycle at the end of the Activity line (`read-layer-adapters.md`, Blocks with a drawn form of their own).

**Rows, block one.** One per theme watch, in the order `about-us.md` lists them. That list is owned there and referenced here, never restated. It changes only when the company's strategy changes.

**Rows, block two.** Observed in the market, not ours. One row per observation. Open, rewritten each cycle, never merged into block one. A market theme does not become one of ours by appearing often enough; that is a strategy decision made by a human.

**Activity this cycle.** Dated evidence only, per `analysis-rules.md` §2.1. Company-attributed where a company did it, source-attributed where the input came from regulation, a loss or a platform. "Nothing this cycle" is written as such, not left blank.

**Since last cycle.** Heating, Cooling or Unchanged, read off the previous edition, or New signal when no earlier edition holds the theme. Nothing new is stored to produce it.

**Reading.** The row's marks, then one sentence. This is the scannable column.

**No trailing summary.** The matrix ends on its last row.

---

## Distribution

The review gets a post for the tool where readers get pinged, using the digest's mechanism: three drafted options. The impact tracker waits until posting is automated, as for the digest.

A monthly document with no distribution does not get read, which is why this one went unread for two cycles before anyone noticed.

---

## Pre-flight

Everything in the `language-guidelines.md` Part 1 checklist, plus:

- Section 2's heading follows the count of confirmed learnings, never padded to three; with one learning it holds that learning in full and no key learning section repeats it
- Every source line carries both axes, the origin chip, the date and the certainty chip
- No inline marker used as a section header
- The market lens labels its not-ours observations
- The market lens ends with Who owns whom, or its grey none line
- Every active Theme Watch row stores its score, and its Talk or Implement when its signals agree; a theme with no earlier edition reads New signal
- Unread themes are gap lines under the Theme Watch table, one line per reason, never rows
- Stories that built lines carry the step count, the latest step with no date, and every competitor that tells the story
- The working record is a toggle, not a sibling page
- In the working record, each part name stands alone and each item is a bold title, then one or two plain lines
- One authority date, in the footer
- No em dashes, scanned before saving

---

*v1.17*