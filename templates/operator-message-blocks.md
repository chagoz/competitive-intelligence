# Operator message blocks

In force from 2.3.0 (9 December 2026) for the blocks that setup, the weekly digest and the monthly check already use: the status block, the decision block, the Details line and the improvement matrix. Anything else here stays draft until reviewed. This file owns the shape of every message the operator reads in the chat. The rules that a reviewer will check live in `rules/language-guidelines.md`, Part 4 (M1 to M18), in force from 2.4.1. The setup message shape (`ci-system-setup`, Step 1.7) is the first use of these blocks; setup keeps its own copy until it is moved here.

A message is built from blocks, in this order, and only the blocks it needs:

1. Result block
2. Status block
3. Decision block (at most one kind of question per message)
4. Details line

The improvement matrix is its own message, at the end of a run, after the core job is done.

Everything not listed here goes to the run log, never to the chat (M4).

---

## 1. Result block

*Used when the run produced something: a candidate sheet, a digest, a review, a profile.*

```
**[emoji] [What is ready, in one sentence.]**
[Link to the thing]
[One or two lines: the one fact that changes what the operator does next.]
```

- The first line says what happened. It never opens with "I read", "I checked" or "This run looked" (M1, M8).
- The link comes before any explanation.
- At most 3 lines after the header (M16).

## 2. Status block

*Used for the health readout: what was searched and what failed. It is shown early, so the operator can judge how far to trust the result (M2, M3).*

```
Window: [start] to [end], with what it does not cover
Read: [n] competitors; topics: [each named]
Not read, [the reason]: [every source that failed or was empty for it, by name]
Quality: [one word: Good / Thin / Weak]: [n] found, [one reason]
```

Another skill may merge Window into Read when its window needs no line of its own.

**Short form, for a pick sheet.** The title says the task, then one health line, one sentence in plain words: `[n] signals found, [dates]. | [n] signals found, [dates], with gaps: [what is still missing]. | [n] signals found, [dates], fewer than usual: [cause].` A setup input the operator skipped is their answer, never a gap: the line says what the skip changes and that it was skipped, such as `[n] signals found, [dates], ranked by threat only, since you skipped where a competitor could cost you deals.` The verdict word (Good, Thin, Weak) stays in the readout. The four lines above are shown only when the operator asks for details. The weekly digest uses the short form (`skills/weekly-digest/SKILL.md`, Step 9).

- 4 lines or fewer, Not read lines counted as one (M3). No question inside it.
- A failure that could explain a thin result is always shown, never hidden (M3).
- Failures that share a reason share one Not read line, the reason once and then every source it hit. A failure with a reason of its own reads `Not read: [source], [reason].` One Not read line per reason, which may take the block past four lines (M3 wins over M2).
- Versions, timing, files read and plugin updates never appear here (M4). A version shows only when two versions disagree (M5).

## 3. Decision block

*Used for every question. One kind of question per message (M9).*

```
**[emoji] [The question, as the point, in one sentence.]**
[One line of context, only if it changes the choice.]

- **A.** [Label, 1 to 5 words, clear on its own]
- **B.** [Label]
- **C.** [Label]

*No answer: [what happens if the operator says nothing].*
```

- Letters for choices, numbers for items in a list (inherited from setup).
- A typed reply is the answer, never an option: a question that asks for typed text says what to type on its context line, offers no "Type ..." option, and its skip option names what skipping does (M10).
- A code has one meaning in a conversation. "1A" style codes are allowed only when the label next to each code says what it does (M12). A reply in words always counts.
- No option is marked, ever: no suggested, recommended or your-setting tag, and no label set apart in bold (M10). The pick of three is never pre-selected either (M13).
- When nobody answers, the run takes a quiet default: the silence line says what happens, and the default is never shown as a suggestion.
- The silence line is always there (M11).
- Same-kind items (for example, three names to sort) may sit in one block as a numbered list, with one answer line per item.
- Options below their quality bar are folded to one line or counted, never deleted (M17). The pick sheet keeps at least three candidates in full; a thin-week sheet keeps its one or two in full.
- A clickable option panel may be added for a pick of four or fewer, as setup Step 1.7 already sets. The written block stays the contract.

### Decision levels (M14)

| Level | Meaning | Shape |
|---|---|---|
| You decide now | The run cannot continue without the answer | Decision block, no default |
| You decide when ready | The run continues; the answer improves a later run | Decision block with a silence line that keeps the current setting |
| We decide, you can change it | The system acts and says so in one line | One line in the result block: what was done, how to undo |

## 4. Details line

*Used when there is more the operator may want, but does not need to act.*

```
Details: reply "details" for the dates and sources behind this message.
```

- One line, at the end. When the operator replies "details", the run shows its readout, drawn from the run record. Two levels only: the message, and that readout (M6).
- Context that explains a choice comes after the action, never before it, unless it changes the choice (M7).

---

## Improvement matrix

*Used once, at the end of a run, after the core job. Replaces the separate follow-up questions about sources, missing inputs, thin weeks and sorting (M15).*

```
**🛠️ [n] small fixes for a better digest next week**

Each digest shows what it still lacks, like a missing source. A few minutes from you makes the next digest more complete.

| Action | What it improves | Time |
|---|---|---|
| [Verb first, one line] | [Outcome for the operator] | Under 5 min |
| [...] | [...] | 15 min |

*No answer: nothing changes. Reply with a row number to start one.*
```

- The title and the line under it tell an operator who has never seen this message why it is there: the system gets better with each run, and a few minutes of theirs make the next edition more complete. One fix reads "1 small fix". In the monthly check, the title reads "[n] small fixes for a better review next month", and the line reads "Each review shows what it still lacks" and ends "makes the next review more complete".
- 8 rows or fewer, sorted by impact, under-5-minute rows first within the same impact.
- Rows of the same kind are merged into one row (for example, one row for "Add sources for 4 topics", not four rows).
- Discovery items (a new company on the radar, an identity change such as a sale or rename, a topic flag, a quiet market) sit here as rows, unless one needs an answer before the next run. That one becomes a decision block of its own.

---

*v0.9*
