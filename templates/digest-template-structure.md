# Digest Template Structure

*The weekly digest page structure, section by section, with the reasoning behind each choice. It names elements (a grey italic line, a callout, a legend), never a surface's syntax: how each is drawn on Claude Doc, Claude Artifact, Notion or a file lives in `read-layer-adapters.md`. Full formatting rules, the emoji system and the mandatory inline markers live in `language-guidelines.md`, Part 1 for system-wide and Part 2 for digest-specific voice. This document is the structural skeleton.*

---

## Page title

`Competitive Intelligence Digest #[N], [Date]`

*No em dashes, including in titles. Earlier digests used one and predate the rule.*

## Section order, with headers

| # | Section | Header |
|---|---|---|
| 1 | Opening subtitle | One line, grey italic, contextual emoji matching the week's theme |
| 2 | Three things to remember | `## 🎯 Three things to remember` |
| 3 | This week in AI | `## 🤖 This week in AI` |
| 4 | Regulation watch | `## 📊 Regulation watch` |
| 5 | Follow-up tracker | `## 🔍 Follow-up tracker` |
| 6 | Competitor pulse | `## 💥 Competitor pulse` |
| 7 | Opportunities | `## 💪 Opportunities` |
| 8 | Next week watch list | `## 🔍 Next week watch list` |
| 9 | Two closing lines | Grey italic |
| 10 | Credits line | Grey italic |

Seasonal editions add 🌲 to the opening subtitle rather than replacing a section header.

**Not every watch list topic gets its own section.** Topics 1 and 2 do, This week in AI and Regulation watch, because they are genuinely cross-cutting and company-agnostic, a reader shouldn't have to hunt through Competitor pulse to find them. Topics 3 and 4 (`watch-list.md`) are different in kind: a positioning shift or a friction removal is inherently about one company, so a finding surfaces naturally in that company's Competitor pulse entry, or in Three things to remember or Opportunities if it's strong enough to earn a slot. The topic pass still runs all four every week, per the digest skill's Step 3, this is about where a finding lands once found, not whether it gets looked for. Add a dedicated section only if a topic's findings start being genuinely cross-cutting rather than company-attributable.

**Section 2 is exactly three items and is called Three things to remember.** Not two, not four, and not renamed. If a quiet week genuinely yields only two, that is a signal about the week worth stating in the subtitle, not a reason to change the section.

**Groups 2 to 4 reach these sections only when eventful.** A non-direct competitor appears in Competitor pulse or Three things only on a change that clears the eventfulness bar (`analysis-rules.md` §1, set in `configuration.md`). Group 1 appears regardless.

**Section 4 is called Regulation watch.** Not Legislation watch. One name, so it is findable across editions.

## Inline markers, mandatory

*From `language-guidelines.md` Part 1. The single most commonly skipped part of the format.*

- Every competitor entry in the pulse carries both axes with both markers: `🔧 Implement · 🔴 High 4/5`.
- Every Follow-up tracker row carries its status and, where a verdict moved, the marker that moved.
- 🔥 on the sharpest signal of the week, no highlight, followed by the So what for us callout.
- Quiet competitors get one grey line and no markers at all, because there is nothing to score.
- A story line, when a signal in this edition is a step of a visible story (`analysis-rules.md` §2.10): one line right under that signal, wherever it shows, in Three things or in the competitor's pulse entry. It reads `🧵 [story name] · step [N] since [month year]: [the earlier steps, oldest first, a few words each]`, such as `🧵 Label checks without asking suppliers · step 4 since March 2026: supplier fatigue article, demo webinar, beta`. A story below three steps never shows. A story the operator called not a story never shows.

A score written without its markers is unfinished. Check this last, before saving.

## Reasoning behind the order

Top 3 first because the fast reader (C-level) may read nothing else. AI and Regulation before Competitor Pulse because they are cross-cutting themes, not company-specific, and deserve their own scan pass rather than being buried inside a competitor's paragraph. Opportunities near the end but before the watch list, because it is the section the scanning reader (Product/Marketing) is actively hunting for, it needs to be findable without reading everything above it.

## Stories in the follow-up tracker

A visible story that gained a step this window is Escalating in the Follow-up tracker when it was tracked there (`analysis-rules.md` §3). A story is not added to the tracker only for being a story: the tracker follows what the editions flagged.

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

*v9*