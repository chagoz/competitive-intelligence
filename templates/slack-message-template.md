# Slack Message Template

*How weekly digest and monthly review findings reach the team as a short message, so people read it and talk about it. Craft lives in `language-guidelines.md`; `voice.md` holds the company's register and every say and never-say word rule, layered on top; when it is empty, Language Guidelines applies alone. The message is drafted for the tool set in `configuration.md`, Where readers get pinged, and pastes into any chat tool.*

---

## What the short message is for

Three goals, in this order:

1. Catch interest.
2. Give value without a click. A reader with thirty seconds gets the point of the week (`language-guidelines.md`, The Slack message rule).
3. Start a conversation in the channel. The teams bring what they see, the system brings the market.

Reading the full edition is welcome, never forced. The message holds nothing back to earn a click.

## Fixed shape

```
📡 Weekly Competitor Digest #[N], [Date]
[Framing line, only in the trend angle]

1. [Bullet]
2. [Bullet]
3. [Bullet]

[💬 Line to us, in the intent set in configuration.md, or nothing]

[Read more](link to the edition on your read layer)
```

The title, the three numbered bullets and the link keep this shape in every option. The bullets stay: a reader scans them in seconds.

## The three options are three angles

Each option tells the same three signals from a different angle. The angle changes every bullet, not only one line.

| Angle | What the bullets say | Example bullet |
|---|---|---|
| What happened | Who did what, plainly | Claimwise shipped 12 national ECGT transpositions. |
| The trend | One framing line names the pattern under the title; each bullet shows how that competitor feeds it | Claimwise turned national coverage into a product, live in 12 countries. |
| What buyers will hear | The question a buyer now asks, and who is asking it | "Do you cover ECGT in every country we sell in?" Brand teams now hear Claimwise say yes for 12. |

**No trend, no trend option.** A trend needs at least two of the three signals pointing the same way, and the framing line must name what they share. When the signals share no pattern, the trend option is not drafted. The run offers the two other angles and says why in one line under them: "No trend option this week: the three signals share no pattern." A trend is never invented to fill the slot.

**Bullets talk about the market and the buyers, never about us.** No bullet judges our coverage, our gaps or our plans. This works with a thin About us, because it needs only what the competitors did. It also keeps strategy and roadmap out of a channel everyone reads.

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

*In the weekly digest, the ask and the intent lines below wait for its improvements message, after the result (`skills/weekly-digest/SKILL.md`, Phase 3), and the paste tip sits under the final post. The hook shows the options only.*

**At the first short message.** While the setting still reads "not yet chosen", the three options come first, written with the default, question. Then one message, worded as below, shows this edition's line in each intent that can be carried. Intents that cannot be carried are named with what they need.

```
**💬 What should the line after the bullets do?**

It links the week to your company. This edition's line in each version:
**A.** Question (default): 💬 [this edition's question]
**B.** Who it touches: 💬 [this edition's line]
**C.** Action: 💬 [this edition's line]
**D.** None: no line, the message stays on the market.
[Not available: [intent], needs [what is missing].]

**Next:** pick the one to keep for every edition, or skip and keep the question.
```

The letters stay fixed: an intent that cannot be carried keeps its letter out of the list and moves to the Not available line.

The pick is written to `configuration.md` and quoted back. Each Slack post record in the data folder notes when this question was asked. Skipped, the default stays and nothing is written. The question comes back under the next short message. When the setting still reads "not yet chosen" and the two latest Slack post records both note the question as asked, the run removes "not yet chosen", quotes the changed line, and does not ask again.

**At every later short message.** Under the options, one line names the intent used, then one line per other intent that can be carried, with this edition's line. An intent that cannot be carried gets one line with its reason. None is left out when no line was written.

```
*Written with intent: question, from your settings. For this edition only:*
*Who it touches: 💬 [this edition's line]*
*None: no line*
```

When the set intent cannot be carried, the first line says so instead: `*No 💬 line: who it touches needs a team list in About us. For this edition only:*`. An intent that cannot be carried is worded the same way everywhere: `Not available: action, needs the What's for us line switched on`.

A pick swaps only the 💬 line, in all three options. It holds for this edition only. The setting changes only when the operator says so, and the run quotes the changed line.

## Named after the tool

The drafts carry the name of the tool where readers get pinged: Slack post options for `slack`, Teams post options for `teams`, post options for `other`. With `none`, no drafts are written. The shape is the same in every tool.

## Read more is a link, never an address

The words "Read more" carry the link to the edition on the read layer. No raw address shows in the message. The draft writes it as `[Read more](address)`. Under the options, this line always closes the message:

```
*To keep Read more a link when you paste, select "Read more" and add the link with your chat tool's link shortcut.*
``` A post sent through a Slack connector writes it as `<address|Read more>`.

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

## Analytics, after the post goes live

Track total reactions with emoji breakdown, thread reply count, and the read layer's view counts at 24 hours and one week, entered by hand. Log these to an impact tracker so engagement patterns become visible over time, not just remembered anecdotally. Thread replies matter most: they show the conversation the post exists to start. Low click-through on a strong post is not a failure. If the Slack message rule (`language-guidelines.md`, Part 1) is followed, the post delivers the core message on its own.

---

*v7*
