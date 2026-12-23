# Slack Message Template

*How weekly digest and monthly review findings reach the team as a short message, so people read it and talk about it. Craft lives in `language-guidelines.md`; `voice.md` holds the company's register and every say and never-say word rule, layered on top; when it is empty, Language Guidelines applies alone. The message pastes into any chat tool, and is named after Slack only when `configuration.md`, Where readers get pinged, sets `slack`.*

---

## What the short message is for

Three goals, in this order:

1. Catch interest.
2. Give value without a click. A reader with thirty seconds gets the point of the week (`language-guidelines.md`, The Slack message rule).
3. Start a conversation in the channel. The teams bring what they see, the system brings the market.

Reading the full edition is welcome, never forced. The message holds nothing back to earn a click.

## Fixed shape

```
📰 Competitive Intelligence Digest #[N]
[Framing line, only in the trend angle]

1. [Bullet]
2. [Bullet]
3. [Bullet]

[💬 Line to us, in the intent set in configuration.md, or nothing]

Read more: [address of the edition on your read layer]
```

The title names the edition as its page does, such as `Competitive Intelligence Digest #[N]`, so a reader who opens the link finds the same name. It carries no date: the chat shows when it was posted. The title, the numbered bullets and the link keep this shape in every option: one bullet per confirmed signal, three, or one or two in a thin week. The bullets stay: a reader scans them in seconds.

## The three options are three angles

Each option tells the same confirmed signals from a different angle. The angle changes every bullet, not only one line.

| Angle | What the bullets say | Example bullet |
|---|---|---|
| What happened | Who did what, plainly | Claimwise shipped 12 national ECGT transpositions. |
| The trend | One framing line names the pattern under the title; each bullet shows how that competitor feeds it | Claimwise turned national coverage into a product, live in 12 countries. |
| What buyers will hear | The question a buyer now asks, and who is asking it | "Do you cover ECGT in every country we sell in?" Brand teams now hear Claimwise say yes for 12. |

**No trend, no trend option.** A trend needs every confirmed signal pointing the same way (at least two, never one), and the framing line must name what they share, so it fits each bullet under it. When the signals share no pattern, the trend option is not drafted. The run shows the two other angles, with no line on the missing one: no sentence says there is no trend. A trend is never invented to fill the slot.

**Bullets talk about the market and the buyers, never about us.** No bullet judges our coverage, our gaps or our plans. A bullet says what an AI does, never the competitor's label for it, such as "agentic" (`language-guidelines.md`, AI language). A signal whose event date was not confirmed never reads as this week's news: its bullet ends on "(date not confirmed)". This works with a thin About us, because it needs only what the competitors did. It also keeps strategy and roadmap out of a channel everyone reads.

## 💬 The line to us: one intent, set by the operator

One optional line after the bullets links the market to the company. Its intent is a setting in `configuration.md`, **Short message intent**. The same intent applies to all three options.

| Intent | What the line does | Needs | Example |
|---|---|---|---|
| none | No line. Market only | Nothing | |
| who it touches | Names the teams the week reaches, with no instruction | A team list in About us, such as Sales, Product or Customer Success | 💬 Why it matters here: ECGT is what our customers buy from us, so these questions reach Sales and Customer Success first. |
| question (default) | Asks the channel what they see. Invites replies | Nothing | 💬 Over to you: has national ECGT coverage come up in your customer calls yet? |
| action | One action for one team | The What's for us line switched on, with its team list | 💬 For us: prepare a clear answer on national ECGT coverage (Sales), because Claimwise shipped 12 national transpositions this week. |

The question names one signal and asks about what the team sees, never about what the team should do. The action line reuses the edition's What's for us action, confirmed at the gate, in its shape (below).

**What an intent can carry.** An intent is carried when its Needs column holds. Who it touches needs a team list in About us: the teams that meet buyers or act on the market. Reader groups, such as C-level or general readers, do not count. Action needs the What's for us line switched on in `configuration.md`, with its team list. None and question are always carried.

**When the set intent cannot be carried,** the line is left out of all three options. The intent line under the options says why (below).

## Asking the intent, and offering the others

*In the weekly digest, the ask waits for its improvements message, after the short version (`skills/weekly-digest/SKILL.md`, Phase 3). Once the intent is chosen, the short version shows the intent lines of At every later short message, below, under its options.*

**At the first short message.** While the setting still reads "not yet chosen", the three options are written with the default, question, and nothing is asked after them. The question below is one row of the improvements list, "Choose how your team post ends" (`skills/weekly-digest/SKILL.md`, Phase 3), and shows only when the operator picks that row: one message, worded as below, shows this edition's line in each intent that can be carried. Intents that cannot be carried are named with what they need.

```
**💬 How should your weekly team post end?**
The last line says what the week means for us. This week's line in each style:

- **A.** A question
  "[this edition's question]"
- **B.** Which team it affects
  "[this edition's line]"
- **C.** An action to take
  "[this edition's line]"
- **D.** No last line
[Not available: [style], needs [what is missing].]

*No answer: the post ends with a question.*
```

Each sample is this edition's line in that style, at most 15 words, so the question stays within 80 words (M16). Each style is an intent: A question is question, Which team it affects is who it touches, An action to take is action, No last line is none. The letters stay fixed: an intent that cannot be carried drops its option and its line, the other options keep their letters, and it moves to the Not available line.

The pick is written to `configuration.md` and quoted back. Skipped, the default stays and nothing is written, and the row comes back in the next improvements list. Each run that asks keeps the ask and its answer, skipped included, under Asked in its run record (`docs/data-contract.md`, Run memory). After the question is skipped twice in a row, the run stops asking and keeps the default, question. It says so once, in one line, such as "Your team post keeps ending with a question, and we won't ask again. To change it, just say so, such as 'end the team post with an action'." That line goes under Asked too, so no later run says it again. The setting keeps "not yet chosen" until the operator picks an intent: it never changes without the operator's yes.

**At every later short message.** Under the options, one grey line names the style used and the others this post can take instead, by name. "from your settings" becomes "by default" while the setting reads "not yet chosen". An intent that cannot be carried is left out of the line. A reply naming a style rewrites the last line of this post in that style.

```
*Ends with a question, from your settings. For this post only, reply "which team it affects", "an action to take" or "no last line".*
```

When the set intent cannot be carried, the line says so first: `*No last line: which team it affects needs a team list in About us. For this post only, reply "a question".*`. An intent that cannot be carried is worded the same way everywhere, by its style: `Not available: an action to take, needs the What's for us line switched on`.

A pick swaps only the 💬 line, in all three options. It holds for this edition only. The setting changes only when the operator says so, and the run quotes the changed line.

## Named after the tool

The short version pastes into any chat tool, and the run asks nothing about which one. A ping line already set in `configuration.md`, Where readers get pinged, keeps working: Slack post options for `slack`, no drafts with `none`, and post options for any other value, or when the line is not set. The shape is the same in every tool.

## Read more, then the address

A post is pasted as plain text, where a Markdown link shows its brackets. So the post ends on the words "Read more", a colon, then the edition's address on the read layer, as it is, such as `Read more: https://claude.ai/public/artifacts/example#week-2026-11-30`. The chat tool turns the address into a link, so no tip on links is needed. Where a link can be set on the words, it is: a post sent through a Slack connector writes it as `<address|Read more>`.

## Closing line, optional

A light closing line is offered on its own, under the options, never inside them. It is never what makes the options differ. Draft one only when the operator asks for it, or when `voice.md` sets a funny register. It uses the answer to the closing-line question the edition already asked; it never asks again. Three registers, never the same one two weeks running: cult quote, fake kung fu master, absurdist.

## 🌟 What's for us (optional)

This line is off by default. It appears only when the user turns it on in their settings. When it is on, it helps an action move from research into the company, and it has one shape:

[verb] [action] ([team]), because [signal from this edition].

1. The action, opening with a verb, concrete enough to start today.
2. The owning team, in brackets, taken from the team list in the company's about-us file. Never a person.
3. The proof, after "because": the signal from this edition that justifies the action.

One action only. The action is taken from the edition's opportunities section, and the human confirms it at the gate. In the edition it is written as a 🌟 What's for us line. In the short message, with the action intent, it is written as the 💬 line.

## Copy rules

- No em dashes, anywhere
- Short sentences that keep their subject and verb. Bullets stay on the market, so the Sentence shape rule's "what it means for us first" does not apply to them
- Lead with the point, no preamble
- Post to your team's dedicated channel

## Analytics, once posting is automated

No run tracks these while the operator posts by hand: analytics waits until posting is automated (`skills/weekly-digest/SKILL.md`, Analytics). Until then they are entered by hand. Track total reactions with emoji breakdown, thread reply count, and the read layer's view counts at 24 hours and one week. Log these to an impact tracker so engagement patterns become visible over time, not just remembered anecdotally. Thread replies matter most: they show the conversation the post exists to start. Low click-through on a strong post is not a failure. If the Slack message rule (`language-guidelines.md`, Part 1) is followed, the post delivers the core message on its own.

---

*v10*
