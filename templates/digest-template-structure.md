# Digest Template Structure

*The weekly digest page structure, section by section, with the reasoning behind each choice. It names elements (a grey italic line, a callout, a legend), never a surface's syntax: how each is drawn on Claude Doc, Claude Artifact, Notion or a file lives in `read-layer-adapters.md`. Full formatting rules, the emoji system and the mandatory inline markers live in `language-guidelines.md`, Part 1 for system-wide and Part 2 for digest-specific voice. This document is the structural skeleton.*

---

## Page title

`Competitive Intelligence Digest #[N]`

*No date in the title: the edition's date is stored once, in the date line. A Claude page shows it above the title (`docs/design-system.md`, F2); Notion and a file show the date line at the end. No em dashes, including in titles. Earlier digests carried the date and an em dash, and predate the rule.*

## Section order, with headers

| # | Section | Header |
|---|---|---|
| 1 | Opening subtitle | One line, grey italic, no emoji |
| 2 | Three things to remember (Two or One in a thin week) | `## 🎯 Three things to remember` (`Two things` or `One thing` in a thin week) |
| 3 | This week in AI | `## 🤖 This week in AI` |
| 4 | Regulation watch | `## 📊 Regulation watch` |
| 5 | Follow-up tracker | `## 🔍 Follow-up tracker`, rows in the stored form below |
| 6 | Competitor pulse | `## 💥 Competitor pulse`, then Other competitors last |
| 7 | Opportunities | `## 💪 Opportunities`, each with its kind |
| 8 | Next week watch list | `## 🔍 Next week watch list`, one row per competitor or topic |
| 9 | Two closing lines | Grey italic |
| 10 | Date line | Grey italic: the date and the version, such as `9 December 2026 · v1`, the day first. No author |

**Who ran the edition shows once, in the page footer.** The edition text never names an author: no "Prepared by" in the opening line, no name in the date line. The run saves who published in one field, `data-by` (`read-layer-adapters.md`), and the footer reads it: "By a run with the operator" or "By a scheduled run", set by how the research pass started (`read-layer-adapters.md`, Claude Artifact, output page). Content is never repeated on a page (`language-guidelines.md`, Formatting pre-flight).

**The legend follows the opening subtitle.** One grey italic line of the score and source codes sits under the opening subtitle, after the run-anyway line when there is one, and before Three things to remember. It is drawn as the Visual language legend rule in `language-guidelines.md` Part 1 shows it, and it serves every marker on the page.

A seasonal edition says so in the opening subtitle's words, such as "A short holiday edition." The opening subtitle carries no emoji.

**A run the operator ran anyway** carries one gap line under the opening subtitle, naming the problem and what it may hide (`weekly-digest`, Step 5.2), in the gap line form below.

**Not every watch list topic gets its own section.** Topics 1 and 2 do, This week in AI and Regulation watch, because they are genuinely cross-cutting and company-agnostic, a reader shouldn't have to hunt through Competitor pulse to find them. Topics 3 and 4 (`watch-list.md`) are different in kind: a positioning shift or a friction removal is inherently about one company, so a finding surfaces naturally in that company's Competitor pulse entry, or in Three things to remember or Opportunities if it's strong enough to earn a slot. The topic pass still runs all four every week, per the digest skill's Step 3, this is about where a finding lands once found, not whether it gets looked for. Add a dedicated section only if a topic's findings start being genuinely cross-cutting rather than company-attributable.

**Section 2 holds the picked items and is titled by their count.** A normal week has three, under `## 🎯 Three things to remember`, never four and never renamed otherwise. A thin week, one or two candidates kept for a short edition (`weekly-digest`, Step 9), holds just those, under `## 🎯 Two things to remember` or `## 🎯 One thing to remember`. The section never pads to three, and the opening subtitle says the week was thin in a few words. An empty week has no edition at all.

**Say each thing once.** No line restates its heading, its count or its threat level, and no section repeats the opening subtitle. When the week has one direction, the opening subtitle says it once, in one plain clause, such as "The market points one way: look at suppliers before asking them." Three things to remember then starts with its first item, with no intro line. Any other section gets an intro line only when it adds a fact its items do not show; in the Follow-up tracker and the Next week watch list, such a line is grey, so it never reads as a row. When a section checked topics and found nothing, it ends with one grey italic line: "Nothing new on [short names]." Short names only, no certainty marker, no bold title, never a full signal block. When a source could not be read, a gap line follows it, in the gap line form below.

**Groups 2 to 4 reach these sections only when eventful.** A non-direct competitor appears in Competitor pulse or Three things only on a change that clears the eventfulness bar (`analysis-rules.md` §1, set in `configuration.md`). Group 1 appears regardless.

**A direct competitor whose signal leads Three things keeps its pulse entry, without that signal.** The entry shows only the company's other news this window, or, when there is none, one grey line: "Nothing else this week." The picked signal is not repeated in Competitor pulse (`language-guidelines.md` Part 2, Competitor sections).

**Section 4 is called Regulation watch.** Not Legislation watch. One name, so it is findable across editions.

## Inline markers, mandatory

*From `language-guidelines.md` Part 1. The single most commonly skipped part of the format.*

- Every scored competitor entry in the pulse carries both axes with both markers: `🔧 Implement · 🔴 High 4/5`. An entry holding only corporate events carries its Talk or Implement mark alone on its marker line, such as `🗣️ Talk`, and no threat score, since corporate events are not scored on threat (`analysis-rules.md` §3).
- Every Follow-up tracker row carries its status word, Open or Closed, and, where a verdict changed, the marker that changed.
- 🔥 on the sharpest signal of the week, no highlight, followed by the What's for us callout.
- Quiet and unconfirmed competitors get one row under Other competitors and no markers at all, because there is nothing to score. A direct competitor whose only signal leads Three things gets one grey line and no markers: its pulse entry reads "Nothing else this week."
- A story line, when a signal in this edition is a step of a visible story (`analysis-rules.md` §2.10): one line right under that signal, wherever it shows, in Three things or in the competitor's pulse entry. It reads `🧵 [story name] · step [N] since [month year]: [the earlier steps, oldest first, a few words each]`, such as `🧵 Label checks without asking suppliers · step 4 since March 2026: supplier fatigue article, demo webinar, beta`. A story below three steps never shows. A story the operator called not a story never shows.

A score written without its markers is unfinished. Check this last, before saving.

## Stored forms

*Each part of an edition is stored in one form, so every read layer shows it as it is and a page never guesses what a line is by its words. The forms below are the File column of `read-layer-adapters.md`; the page components they feed are named in `docs/design-system.md`.*

**Item title.** Every item (Three things to remember, This week in AI, Regulation watch, Competitor pulse bullets that carry a title, Opportunities) opens with its title in bold on its own line, then its body on the next line. The title line ends with a backslash, a hard line break, so the title and its body never run together: `**Inkhaus put claim checking inside the editor**\`. A title has no number, no italics and no full stop at the end. The 🔥 marker, when the item carries it, opens the title. A long item may hold a numbered list inside its body (`docs/design-system.md`, Content kinds).

**What's for us callout.** Under a lead item, a quote block with the fixed label, then the text, then the OKR line when there is one:

```
> **What's for us.** [Two to three sentences.]\
> OKR: [the OKR it touches]
```

**Follow-up tracker row.** One line per tracked item, the status word for readers first: Open or Closed. Open rows come first, then Closed. After the status word: the company and what we were watching, then what happened this window, with the marker that changed when a verdict changed:

```
**Open** · Brandsure: the ECGT module promised in August. A beta waitlist opened, no ship date, still 🗣️ Talk.
```

Readers only ever see Open or Closed. The method's states (`analysis-rules.md` §3) map onto them: Escalating and Still open show as Open, Resolved shows as Closed; an escalating row says what rose. A decision waiting for the operator is never a tracker row: it stays on the competitor's profile as its open decision and is asked in the improvements message, under The decisions (`weekly-digest`, Phase 3). An older edition's decision row (🚩) is carried over as an Open row only for what is still being watched, worded as what we watch. A row tracks a company or a topic readers follow, never the run's own sources or tasks: a source the run could not read is a gap line in the section it concerns, and a task for the operator goes to the improvements message.

**Other competitors.** Quiet and unconfirmed direct competitors (group 1) come last in Competitor pulse, after the active entries, under one bold label line, `**Other competitors**`. Then one grey italic row each, Quiet rows first, then Unconfirmed, each in `competitor-list.md` order (a grouped row sits where its first name does): the name, the status word, then a short note. Unconfirmed competitors that share a reason share one row: their names, in `competitor-list.md` order and separated by commas, then Unconfirmed, then the reason once, such as `*Fernwood Advisory, Verdant · Unconfirmed · Their sites could not be read, so quiet is not confirmed.*` A Quiet row always names one competitor, with its own last signal. Every row but the last ends with a backslash:

```
*Sorrel · Quiet · Last signal 12 October 2026.*\
*Verdant · Unconfirmed · Its site could not be read, so quiet is not confirmed.*
```

Quiet means the sources were read, they carry dates, and nothing in the window cleared the bar; its note gives the competitor's last signal date from its profile, or "No signal yet". Unconfirmed means quiet cannot be confirmed: a source could not be read, or what opened carries no dates to check the window against; its note says which. A direct competitor whose only signal leads Three things keeps its own heading and the line "Nothing else this week.", since it is not quiet. A company whose identity changed (`analysis-rules.md` §2.2.3) is never a row here: it keeps its own entry, with the change as an unscored corporate event line, opened by a visibility line such as "[Company] published nothing dated in this window. Its owner changed before it."

**Gap line.** Anything the run could not do is stored as one grey italic line that opens with one of five words, then a colon: Not scanned, Stopped early, Could not be read, Not confirmed, Missing. Stopped early is written only on a run the operator ran anyway after a stop (`weekly-digest`, Step 5.2); a search that stopped and resumed is complete and says nothing. A gap the run-anyway line already names is not repeated as an Unconfirmed row's note: the row then reads "See the line under the opening subtitle." Such as `*Could not be read: Sorrel's careers page, so its hiring this week may be missing.*` or `*Not confirmed: official EU pages showed only old copies.*` When two or more gap lines in one block share their opening word and their reason, they are written once, the reason after the opening word and what was missed after the colon, in the run's order: `*Not scanned, no web search this run: Approval workflow, Evidence trail, Pricing.*` A single gap keeps its usual form. A line that is not one of these is never written as a gap: a neutral note, such as "Nothing new on CSDDD.", stays a plain grey line. The page draws a gap line with the alert icon and a neutral note with the info icon, by the opening word alone.

**Opportunity.** Its kind on its own grey italic line, one of Sales point, Content angle or Product signal, then the title in bold on the next line, then the text:

```
*Sales point*\
**Own the argument on where claim checking lives**\
Inkhaus puts it in the editor, while reviewers check after the fact.
```

Opportunities are separated by a divider. A certainty line, when an opportunity rests on our own read, closes it as a grey line: `◽ Inferred. Our own read.`

**Next week watch list row.** The competitor or topic as a bold title on its own line, then what to watch on its own line under it, as a sentence:

```
**Brandsure**\
Whether the ECGT module beta gets a date.
```

## Reasoning behind the order

Top 3 first because the fast reader (C-level) may read nothing else. AI and Regulation before Competitor Pulse because they are cross-cutting themes, not company-specific, and deserve their own scan pass rather than being buried inside a competitor's paragraph. Opportunities near the end but before the watch list, because it is the section the scanning reader (Product/Marketing) is actively hunting for, it needs to be findable without reading everything above it.

## Stories in the follow-up tracker

A visible story that gained a step this window is Escalating in the method when it was tracked there (`analysis-rules.md` §3). Readers see its row as Open, and the row says the step it gained. A story is not added to the tracker only for being a story: the tracker follows what the editions flagged.

## What reads from what

- `language-guidelines.md` Part 1 for the emoji system, inline markers and all formatting. Part 2 for digest voice.
- `voice.md` for the company's register and word rules, layered on top of Language Guidelines; when it is empty, Language Guidelines applies alone.
- `analysis-rules.md` for scoring and group criteria
- `operating-rules.md` for the editorial gate
- The previous digest's follow-up tracker, to update status
- The latest monthly review, referenced and enriched, not restated in full
- The Competitor Profiles database, read rather than re-researched, and updated in the same session per the always-true rule

## When this is not the right shape

If findings consolidate around one topic with direct business consequences, this shape buries the point across eight sections. Use `templates/flash-report-template.md` instead.

---

*v15*
