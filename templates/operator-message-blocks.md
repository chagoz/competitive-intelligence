# Operator message blocks

In force from 2.3.0 (9 December 2026) for the blocks that setup, the weekly digest and the monthly check already use: the status block, the decision block, the Details line and the improvement matrix. Anything else here stays draft until reviewed. This file owns the shape of every message the operator reads in the chat. The rules that a reviewer will check live in `rules/language-guidelines.md`, Part 4 (M1 to M17), still a draft: until it is in force, the blocks follow them as guidance. The setup message shape (`ci-system-setup`, Step 1.7) is the first use of these blocks; setup keeps its own copy until it is moved here.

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
- At most 3 lines after the header (M16, interim).

## 2. Status block

*Used for the health readout: what was searched and what failed. It is shown early, so the operator can judge how far to trust the result (M2, M3).*

```
Window: [start] to [end], with what it does not cover
Read: [n] competitors; topics: [each named]
Not read: [what failed or was empty, by name]
Quality: [one word: Good / Thin / Weak]: [n] found, [one reason]
```

Another skill may merge Window into Read when its window needs no line of its own.

**Short form, for a pick sheet.** The title says the task, then one health line: `[n] signals found, [dates]. Good run. | Thin run: [what is still missing]. | Weak run: [cause].` The four lines above are shown only when the operator asks for details. The weekly digest uses the short form (`skills/weekly-digest/SKILL.md`, Step 9).

- 4 lines or fewer. No question inside it.
- A failure that could explain a thin result is always shown, never hidden (M3).
- Versions, timing, files read and plugin updates never appear here (M4). A version shows only when two versions disagree (M5).

## 3. Decision block

*Used for every question. One kind of question per message (M9).*

```
**[emoji] [The question, as the point, in one sentence.]**
[One line of context, only if it changes the choice.]

- **A.** [Label, 3 words or fewer] *(suggested)*
- **B.** [Label]
- **C.** [Label]

*No answer: [what happens if the operator says nothing].*
```

- Letters for choices, numbers for items in a list (inherited from setup).
- A code has one meaning in a conversation. "1A" style codes are allowed only when the label next to each code says what it does (M12). A reply in words always counts.
- One option is marked suggested, except where the operator's own judgment is the job (M13: the pick of three is never pre-selected).
- The silence line is always there (M11).
- Same-kind items (for example, three names to sort) may sit in one block as a numbered list, with one answer line per item.
- Options below their quality bar are folded to one line or counted, never deleted (M17). The pick sheet keeps at least three candidates in full.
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
Details: [link to the run record or file]
```

- One line, at the end. Two levels only: the message, and what the link opens (M6).
- Context that explains a choice comes after the action, never before it, unless it changes the choice (M7).

---

## Improvement matrix

*Used once, at the end of a run, after the core job. Replaces the separate follow-up questions about sources, missing inputs, thin weeks and sorting (M15).*

```
**🛠️ [n] ways to sharpen next week**

| Action | What it improves | Time |
|---|---|---|
| [Verb first, one line] | [Outcome for the operator] | ⚡ under 5 min |
| [...] | [...] | 15 min |

*No answer: nothing changes. Reply with a row number to start one.*
```

- 8 rows or fewer, sorted by impact, under-5-minute rows first within the same impact.
- Rows of the same kind are merged into one row (for example, one row for "Add sources for 4 topics", not four rows).
- Discovery items (a new company on the radar, an identity change such as a sale or rename, a topic flag, a quiet market) sit here as rows, unless one needs an answer before the next run. That one becomes a decision block of its own.

---

*v0.2*
