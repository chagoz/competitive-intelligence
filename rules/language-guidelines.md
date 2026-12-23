# Language Guidelines

*How every Competitive Intelligence document is written and formatted. Apply without exception.*

*This file owns craft: voice, structure, formatting, the emoji system, inline markers, words to avoid. It does not own positioning. Which words carry the company's position, and how the company frames its own AI, live in `about-us.md`. The test: would a different company forking this system keep the rule? If yes, it is craft and belongs here. See the ownership rule in `docs/design-principles.md`.*

*A company's own voice, how it sounds, lives in `your-workspace/voice.md`. It tunes register and words only. Everything in this file still applies in full, and where the two disagree this file wins on structure.*

---

## PART 1, SYSTEM-WIDE

*Applies to every document type: Weekly Digest, Flash Report, Monthly review, Competitor Profiles.*

### Audience

Each document type states, in its own template, which readers it serves and what those readers need. **Who those readers are is self-knowledge and lives in `about-us.md`**, because a fork has different readers and should not inherit ours.

Two craft rules follow from having more than one reader group, and they are general:

**No single document serves every reader equally.** A document that tries to serve all of them serves none. State the slice.

**Where two reader needs conflict, resolve it with a light touch rather than by splitting the document.** A first-use gloss satisfies a reader meeting a concept for the first time without slowing down a reader who already knows it.

### The Slack message rule

The Slack post is not a teaser. It delivers the core message on its own, efficiently, so someone with thirty seconds gets the actual point of the week, not just curiosity about it. The linked document goes deeper, proof, nuance, full picture, it does not hold the headline hostage to earn a click.

Bad: "Big week for competitors. More inside."
Good: "Claimwise shipped 12 national ECGT transpositions." followed by Read more and the edition's address.

No manufactured suspense. Short, driven, self-contained.

Two words name how the short message varies. An **angle** is how the three bullets tell the week: what happened, the trend, or what buyers will hear. The three options are three angles. An **intent** is what the 💬 line after the bullets does: none, who it touches, question, or action. The operator sets the intent. Bullets talk about the market and the buyers, never about us. Shapes and examples: `slack-message-template.md`.

---

### Sentence shape

Separate from tone: this rule governs how a line is built, whatever the voice. A short line must still read as a sentence a person would say. Cutting words until only nouns and labels remain makes a line shorter and harder to understand. When text has to be short, keep the subject and the verb, say what it means for us first, and move the detail elsewhere.

Bad: "Pricing. Aggressive: three tiers, a free trial, annual discount."
Good: "Pricing is aggressive. They offer three tiers, a free trial and an annual discount."

System labels and tags travel as chips next to the text, never as the words of the text.

**Every profile item has a title and a body.** A point on a competitor profile (an item, a reality check) opens with a short title that says the point, then one or two sentences that explain it. No untitled line, and no title that only names a kind of thing. The digest is not held to this rule: Part 2 and the digest template own the shape of its signals.

**No type words as labels.** Signal, Event, Change and Claim are kinds the system stores. They are never written as a label in reader text: not "Signal: they shipped", not "Claim. They say". Talk or Implement, the threat and the story carry the meaning. The words stay usable in a sentence, such as "three signals this week".

**System lines say what was done, in positive words.** A line the system writes about its own work says what it did: "Every source read", "Read 42 sources across 8 competitors". Not "Nothing missed", "No gaps", "No errors". A gap is said as a gap line, in one form (the weekly digest template), never as a denial.

**Our reading.** A verdict is our reading: our conclusion from public sources put side by side, never a statement the company confirmed. Where a page marks it, it says "Our reading", never "Verdict", "Fact" or "Confirmed".

**Meta order.** In any text, Talk or Implement comes first, then the threat, then the story. A table keeps its own column order.

**One date per profile item.** A profile item shows the day the system read it, "Read [date]". The source's own date is kept apart and shown only on the source. The digest's signals keep their own event dates, per the Recency filter below.

---

### THE EMOJI SYSTEM

**One symbol, one meaning, across every document.** If a new section needs a symbol that is not on this list, add it to this list rather than borrowing one that is already in use.

#### Section header emojis

Every section header carries one.

| Symbol | Means | Typical sections |
|---|---|---|
| 🔄 | What changed since last time | What changed |
| 🎯 | The headline, what to remember | Three things to remember, or Two things or One thing to remember when fewer were confirmed; the monthly review's The three things, Two things or One thing to remember; the weekly pick sheet's title, which picks them. **Only this.** |
| 🗺️ | The map, establishing terms before reporting | Strategy brief, vocabulary table, setup mirror, topics as kept, and closing recap |
| 🗣️ | Their words, Layer 1 | What they claim |
| 🔧 | Verified evidence, Layer 2 | What they actually do, what users say |
| 🤷 | The gap between claim and evidence | Reality check |
| 🕳️ | Market white space, where nobody is playing | Gap and opportunity sections |
| 🌐 | The category rather than a company | Market lens |
| 🔑 | Each setup question | Setup questions and the guided path |
| ▶️ | The next run | Setup, first digest offer; any other skill run before setup is done; scheduling the weekly run |
| 👋 | The welcome | Setup, the opening message |
| 📤 | Where editions live | Where the digest lives, asked once after the first digest's pick, sharing a Claude page, and changing where editions live |
| 💬 | The line to us in the short message, and its intent | The short message's line after its bullets, and the question that sets its intent |
| 📉 | A quiet market: few updates came in for several weeks | The question after a quiet stretch |
| 📭 | No edition this week: nothing passed, so nothing is written | The empty-week message |
| 🩹 | A fix you can make, so the run can go on | The fix message after a thin or empty week |
| 🧩 | A missing piece we need to compare you fully | Mission, when an input is missing |
| 🔗 | Sources and websites: a site to follow, or one that moved | Better sources, a competitor's website lost |
| 🎚️ | Tune a topic: how we search for it, or whether to keep it | The topic checks |
| 🏷️ | A company's name or owner changed | Company bought or renamed |
| 🏢 | A competitor's profile: a new one to save, or profiles building or ready | New competitor gate, profile saved, dig deeper's profiles building and ready |
| 🛑 | The run stopped and waits for you | Search stopped before the pick |
| 📣 | The post that goes out with the digest | The short version, ready to paste |
| 📰 | The digest is ready | The message that hands over the digest, and the title of the short version's post, which names the digest |
| 🛠️ | Small fixes for a better next run | The improvements message after the short version, the four things to set up after the first digest, and the tasks on your own data |
| ⏸️ | The search is not finished, so there is no pick list yet | Search incomplete |
| 👥 | The people we follow at a competitor | Leaders followed, on a new competitor |
| 💾 | Saving what you confirmed | The line before a new competitor is written; setup's files handover |
| 📦 | Moving old history to the archive | Archive, after the monthly review |
| 🔁 | A recheck of a call you made before | The direct competitor recheck, monthly |
| 🗂️ | Sorting your competitors | Names to sort, opened from the improvement matrix |
| 🏗️ | Building your data folder | Setup's line once the data folder is built; first digest, when setup closed before building it; any other skill run before it is built |
| 📈 | Dated log | Signal history |
| 🧵 | A story, steps linked over time | Stories on a profile, a story line in the digest and the monthly review |
| 💚 | Our documented advantage | Where we win |
| ⚠️ | A risk to know about: our exposure or where not to fight, or what your readers will miss | Where they are ahead, on a profile; past editions that stay behind when editions move; a page only you can open for now |
| 🧭 | Who they are, and where overlap sits | What they are, on a profile; our angle, short-form profiles |
| ❓ | What we cannot answer yet | Open questions, on a profile |
| 🗃️ | The audit record, kept and not shown to readers | Working record, on a profile |
| ⚡ | What would move it to another group | Escalation trigger |
| ⚔️ | Where they meet us, head to head | Where they touch us, short-form profiles |
| 🤝 | Partners and influencers | Entries in group 3 |
| 🤖 | AI | Topic section |
| 📊 | Regulation | Topic section |
| 💥 | Competitor activity roundup | Competitor pulse, what is hot elsewhere |
| 💪 | Opportunities | Content angles, sales and product signals |
| 🔍 | Still open, still tracked | Follow-up tracker, open questions |

**On 🔍 and 💥, deliberately widened rather than split.** Follow-up tracker and Open questions are the same family, things still live. Competitor pulse and What is hot elsewhere are the same family, activity across competitors. One symbol each.

**📉, 📭, 🩹, 🧩, 🔗, 🎚️ and 🏷️ added December 2026, for the questions a run asks.** Each says what the question is about at a glance: a quiet stretch is not a fault, so it gets a falling chart, never a moon or a warning. ✏️ (a correction, inline markers below) also opens the question about renamed labels, which corrects old labels. 🏢, 🛑, 📣, 📰, 🛠️, ⏸️, 👥, 💾, 📦 and 🔁 were already on messages and are now on this list. A check (`scripts/check-messages.py`) fails an emoji on a message title in the skills and templates, or in an update headline, that is not in these tables.

**🧵 added December 2026, for stories.** A story is a thread of steps over time (`analysis-rules.md` §2.10). No symbol in this table meant a link across dates, and 📈 already means the dated log itself.

**🌐 added September 2026.** The market lens had no symbol, so an edition borrowed 🔴, which is an inline marker meaning high threat. A symbol carrying two meanings breaks the rule the whole visual language rests on.

**🔑 and ▶️ added November 2026, for the setup snapshot.** They mark its sections; the setup grades follow the one circle scale below.

**One circle scale, December 2026.** A coloured circle on a threat score or a setup grade means a level of attention, the same in every output: 🔴 and ⭕ act now, 🟡 keep an eye on it, ⚪ calm, nothing happening, 🟢 ready. Threat uses 🔴 High, 🟡 Moderate and ⚪ Low. Setup readiness uses 🟢 Good, 🟡 Thin and ⭕ Missing. 🟢 means Good input and only that: it never marks a threat, and ⚪ never marks an input. ⭕ is hollow because something is absent, and it is an alert. Missing used to be ⚪, which also meant calm for a threat, so a stranger could read a gap as fine; it moved to ⭕, and the setup exception is gone. ⚪ draws no attention on purpose: a Low threat tag is grey on every read layer. 🟡 means keep an eye on it in both places, so a moderate threat and a thin input share it on purpose: the level is the same. Certainty keeps its own chips, ✅ 🟠 ◽, always written with their word.

**❗, ➕ and ℹ️ added November 2026, for the first digest.** The low-quality warning first marked a good-practice gap 🟡, which already means moderate threat in the scores a few lines below. ➕ replaced it, so no symbol carries two meanings on one sheet. A thin setup input keeps 🟡, since it asks for the same level of attention (One circle scale, above). The markers now sit in the digest's How you can improve quality today table, with the legend above it like any other.

#### Inline markers, mandatory and never skipped

*This is the part most likely to get dropped under time pressure, and it is the part that carries the most reading value. A verdict without its marker is an unfinished verdict.*

| Symbol | Means |
|---|---|
| 🔴 | High threat, 4 to 5 |
| 🟡 | Moderate threat, 3; in the setup recap, Thin input |
| ⚪ | Low threat, 1 to 2 |
| ⭕ | Setup readiness: Missing, an alert, the input is not there yet (setup recap only) |
| 🟢 | Setup readiness: Good, the input is enough (setup recap only) |
| 🗣️ | Verdict: Talk, announced or claimed, nothing verified as shipped |
| 🔧 | Verdict: Implement, verified as running or shipped |
| 🔥 | Flame-level signal, the sharpest thing in the document |
| 🚩 | Decision awaiting a human |
| ✅ | Decision closed and recorded |
| ✏️ | A correction: made after publication, or to labels we renamed in an update |
| 🗑️ | Retired or superseded |
| ✅ | Certainty: Confirmed, high confidence regardless of origin |
| 🟠 | Certainty: Reported, credible but not fully verified |
| ◽ | Certainty: Inferred, our own read stated as opinion |
| ❗ | Setup gap: critical correction, an input ranked Critical is missing (rows of the weekly digest's improvements message) |
| ➕ | Setup gap: good practice, an input ranked Important or Refinement is missing (rows of the weekly digest's improvements message) |
| ℹ️ | Information the operator should know, not a verdict (first-digest notes) |

**Where inline markers are required, without exception:**

- Every **Verdict** cell in a claims table. Write `🗣️ Talk` or `🔧 Implement`, never the bare word.
- Every **Verdict** line in a reality check gap block.
- Every entry in a **Signal history**, whatever its type, on the talk or implement grade.
- Every graded step in a **story** line, 🗣️ or 🔧.
- Every **two-axis score** wherever it is displayed. Format: `🔧 Implement · 🔴 High 5/5`. Both axes, both markers, always together.
- Every **gate or decision** state, 🚩 open or ✅ closed.

**Corporate events carry the marker too.** A Signal history row typed Funding, Acquisition, Partnership, Integration, Senior hire, Ownership change or Positioning carries 🗣️ Talk or 🔧 Implement like every other row. In effect is Implement. Announced for later is Talk. Positioning is Talk. Full definition: `analysis-rules.md` §2.5.

**Never use an inline marker as a section header.** The threat circles in particular read as a score, and a reader who sees one in a heading will read the whole section as scored. If a section needs a symbol, take it from the section table above or add one.

**Origin tags stay as text**, `[Self-declared]` and `[Independent, verified]`. Deliberately not symbols. That distinction carries too much weight to compress into a glyph a reader might misread at a glance.

**Note on the databases.** Competitor Profiles carries Threat score, Group, Talk/Implement and Latest signal graded as tags. Latest signal graded grades one signal, the newest; Talk/Implement grades the competitor as a whole. Threat score tags carry their marker in the label as well as the colour (🔴 High 4), so the score reads the same in the table, on the hub and in a profile. Group tags are orange for 1 · Direct and grey for every other group. Their label, a number and a name, keeps a grey group tag apart from a grey threat score. Labels and colours per read layer: `templates/read-layer-adapters.md`, Profile fields.

**Writing a group.** A group has three written forms, each in its own place. Values, tags and competitor-list headings use the number and the name: 1 · Direct. Method prose uses the word group and the number, in lower case inside a sentence: group 1, groups 2 to 4. Operator copy uses the business name only, such as direct competitors (`ci-system-setup` plain-words table). Never Tier, except where a store still uses its old names until they are renamed (`operating-rules.md` §9, Old names after an update). Never a bare number on screen, except a value the store still holds in that old form.

---

### Formatting pre-flight

Run before publishing to any read layer, no exceptions. Each element is drawn per read layer through `read-layer-adapters.md`:

- Grey italic on all subtitles and legend lines
- What's for us and impact callouts use a blue callout, label first
- **Section header emoji on every header, from the table above. Never an inline marker.**
- **Inline markers applied everywhere the list above requires them. Check this last, it is the one that gets skipped.**
- Two-axis scores always shown together, never collapsed, both with markers
- Source honesty tag on every Layer 2 claim, linked when available
- Dates on every Layer 2 citation, no evidence presented as new without its date visible
- OKR tags: blue inline text inside callouts, grey inline text outside. Max 3 per document.
- Flame-level signal: 🔥 opens the sharpest item's title; no highlight
- Quiet and unconfirmed competitors: one grey row each under Other competitors, no scoring; unconfirmed competitors that share a reason share one row
- Gap lines open with one of the five gap words (Gap lines, Part 2)
- Item titles without a number or a final full stop; no emoji in the opening subtitle
- Visual language legend placed directly above any colour or symbol system, except the one listed under the legend rule
- No em dashes anywhere, scan before saving
- No content repeated on a page. A fact, a name or a line appears once. Who ran an edition shows only in the page footer, never in the text: no "Prepared by", no name in the date line

If any item is unchecked, the document is not finished.

### Colour registers

| Colour | Meaning | Used on |
|---|---|---|
| Blue callout | Impact / action | "What's for us" and monthly impact statements |
| Blue inline text | OKR signal inside a callout | OKR tags inside blue callouts |
| Grey inline text | Low urgency / meta | Subtitles, quiet sections, legends |
| Yellow highlight | Surprise in a monthly learning | Monthly review only, the one sentence that carries the surprise; Claude pages draw none (`read-layer-adapters.md`, Yellow highlight) |
| Red callout, 🚩 | A decision waiting on a human | Open group, threat or baseline decisions on a profile |
| Grey callout, ✅ | A decision that is closed and past | Closed decisions on a profile, kept one cycle, every group |
| Green callout, 💚 | Our documented advantage | Where we win, on a group 1 profile |
| Yellow callout, ⚠️ | Our exposure | Do not fight here, on a group 1 profile |
| Orange and grey tags | Group | 1 · Direct orange, every other group grey, on every profiles hub |

### Visual language legend rule

Any table, matrix, or element using colour codes or symbols gets a grey italic legend directly above it, before the element, not below. Reading order: know the code, then read the table. The symbols in a legend stay upright: only the words are italic, since italic slants and blurs an emoji. On a surface that cannot mix the two in one line, the legend is set upright.

Example score legend: 🗣️ Talk (announced, not shipped) · 🔧 Implement (verified, shipped) · 🔴 High (4-5) · 🟡 Moderate (3) · ⚪ Low (1-2)

Example source legend: Self-declared = competitor's own words · Independent, verified = third party with no incentive to favour them

Apply this rule to: tables with emoji columns, scoring matrices, follow-up tracker status columns, any custom visual language introduced in a document.

*One exception, the items in `competitor-profile-template.md`. Their markers are drawn next to self-labelling words (High 4/5, Implement, Confirmed), so a legend above them adds noise rather than clarity.*

### Recency filter

Only evidence dated within the current research cycle presents as new. Older evidence stays in the standing profile, referenced, not repeated. Full rule: `analysis-rules.md` §2.1, including the corporate events exemption in §2.5.

Bad: "Users report the setup is slow." (no date, reads as current)
Good: "A March 2026 G2 review flagged setup speed. No newer reviews raise it."

### Source honesty

Every claim tagged Self-declared (competitor's own words) or Independent, verified (third party, no incentive to favour them), dated, linked when available. Full rule: `analysis-rules.md` §2.2.

Bad: "Groundline cuts admin time by 60%."
Good: Self-declared, Groundline website, citing an unnamed customer survey: "60% less admin time."

### Words to avoid

| Avoid | Use instead |
|---|---|
| Leverage | Use |
| Holistic | Specific alternative |
| End-to-end | Name the actual scope |
| Seamless | Describe what actually happens |
| Empower | Name the concrete action |
| Synergy | Avoid entirely |
| AI-powered / AI-driven | Describe what the AI actually does |
| Game-changer | Describe the actual change |
| Leading (self-declared) | Use specific proof points |
| Move, for what the system finds | Signal |

No em dashes. Anywhere. Ever.

*This list is craft for every company. A company's own say and never-say rules live in `voice.md`; the terms that carry its position, such as its category name, live in `about-us.md`.*

### AI language

Describe what the AI does. Never echo competitor hype.

Bad: "Their cutting-edge AI transforms reporting workflows."
Good: "Their AI reads uploaded invoices and fills the matching fields."

A competitor's label for its AI, such as "agentic", is its word, never ours: a candidate, a bullet or a post says what the AI does instead.

*This is craft, and it applies to writing about anyone's AI. How the company positions its own AI is a position, not craft, and lives in `about-us.md`.*

### Scoring system, two axes, always shown together

Full model: `analysis-rules.md` §3.

Axis 1, is it real? 🗣️ Talk (announced only) vs 🔧 Implement (verified shipped).
Axis 2, does it matter? 🔴 High (4-5), 🟡 Moderate (3), ⚪ Low (1-2). Independent of Axis 1, a pure announcement can still be High if it strikes a core theme watch.

Always displayed together with both markers, never collapsed into one number.

The level words are High, Moderate and Low. Medium is never a level: write Moderate, as the circle scale and the page rules do (`docs/design-system.md`, Threat words).

### Never stored

*Words new content never holds: a new edition, and the new items and new Signal history rows of a new-form profile. `scripts/check-data.py` reads this table and prints a TO FIX line for new content that holds one, with the fix from the last column (`docs/data-contract.md`, Checked content). Old editions and the old lines of a profile keep their words. A month-first date (October 20, 2026) is written day first. A signature is a line of its own: a name and x Claude, or a Last scan footer ending in one. A product name such as "Sorrel x Claude" inside a sentence is not a signature.*

| Never write | Kind | Write instead |
|---|---|---|
| `Prepared by` | phrase | Remove it. The page footer says who ran the edition. |
| `[name] x Claude` | signature | Remove the line. The page footer says who ran the edition. |
| `Medium` | level | Medium is never a level. Write Moderate. |
| `Month D, YYYY` | date | A date is written day first, with the month in full: 20 October 2026. Write the day, then the month, then the year. |

### Never on a page

*Words the Stories page never shows a reader: names of the store's own tables, columns and rows. They tell a reader how the system files things, not what happened. `scripts/check-pages.py` reads this table and fails a Stories page whose visible text holds one (rule R8, `docs/design-system.md`). A page draws what is stored; when there is nothing to draw, the part is left out, never explained in store words.*

| Never write | Kind | Write instead |
|---|---|---|
| `Signal history row` | phrase | Name the signal: its date and what happened. |
| `Signal history` | phrase | Write signals. |
| `Story cell` | phrase | Name the story. |
| `Story column` | phrase | Name the story. |
| `Evidence Registry` | phrase | Name the source, or leave it out. |

---

## PART 2, WEEKLY DIGEST

*Reader slice: fast readers who need proof and understanding in the same glance, deeper experts who need the source and date on every claim, and scanners hunting for opportunity. Reader groups are defined in `about-us.md`.*

### Voice and structure

Direct, fast, built for a Slack-speed read. Event and source first, "what's for us" last. This is an internal working document, the reader wants the point fast, not softened.

Example: "Groundline launched a Help Center. What's for us. Self-serve onboarding should already be part of our sales conversation."

One idea per sentence. No compound sentences. Split at commas connecting independent thoughts.

Plain regulation names. Every regulation gets a one-line plain language gloss on first use.

Short is the default. 100 words max per competitor section on a quiet week. Longer only for a direct threat.

Enrichment, not repetition. References and acts on reality check findings, does not re-explain them at the same depth.

Bad: restating the full gap story at reality-check depth inside the digest.
Good: "Groundline's two user-confirmed gaps (see the August monthly review) are worth surfacing in sales conversations this week."

### Section emojis

Use the system-wide table in Part 1. The digest's standing sections map as follows: 🎯 Three things to remember · 🗺️ any vocabulary or map section · 🤖 This week in AI · 📊 Regulation watch · 🔍 Follow-up tracker · 💥 Competitor pulse · 💪 Opportunities · 🔍 Next week watch list.

Section subtitles always grey italic.

### Competitor sections, four formats

**Active competitor:**
```
### [Company name]
[Company] was [very active / active] in [period]. They mainly talked about [theme].
🗣️ Talk · 🔴 High [score]/5   OR   🔧 Implement · 🟡 Moderate [score]/5
[Bullet points, 3 max, each carrying a source honesty tag if citing Layer 2 evidence]
```

**Quiet or unconfirmed competitor:** no section of its own. It is one grey row under the label Other competitors, at the end of Competitor pulse: the name, the status word Quiet or Unconfirmed, then a short note. Quiet: the sources were read, they carry dates, and nothing cleared the bar; the note gives the last signal date. Unconfirmed: a source could not be read, or what opened carries no dates; the note says which. Unconfirmed competitors that share a reason share one row: their names, separated by commas, then Unconfirmed and the note once. Form: `digest-template-structure.md`, Stored forms.

**Direct competitor already in Three things:** its pulse entry shows only its other news, in the active format. With no other news, one grey line and no markers: "Nothing else this week." The signal picked for Three things is never repeated in the pulse.

**Flame-level signal:** 🔥 opens the item's title, no highlight, then the What's for us callout.

### Gap lines

Anything a run could not do is said in one grey line that opens with one of five words and a colon: Not scanned, Stopped early, Could not be read, Not confirmed, Missing. Then what it concerns and, when it matters, what it may hide: "Could not be read: Sorrel's careers page, so its hiring this week may be missing." When two or more gaps in one block share their opening word and their reason, say them once: the reason after the opening word, then what was missed: "Not scanned, no web search this run: Approval workflow, Evidence trail, Pricing." Never another opening, never a block, never red. A neutral note ("Nothing new on CSDDD.") is not a gap line and never uses these words as its opening.

### What's for us block

Only on high-threat flagged signals. Fixed label, What's for us, never varied (form: `digest-template-structure.md`, Stored forms). Blue callout, two to three sentences, OKR tag on the last line.

### Closing

Two closing lines, grey italic, last before the date line. Double divider between every group 1 profile.

### Slack bullet formula

Each bullet: one sentence on what a competitor did, told for the market and the buyers, never about us. Shapes and angles: `slack-message-template.md`.

### Flash Report

When findings consolidate around one topic with direct business consequences, the edition is renamed a Flash Report rather than numbered. Keeps the Digest's speed and directness, still Slack-bound, but given the higher stakes, holds a slightly more measured tone, closer to "here's what we found and why it matters" than a routine quick take. Full structure: `templates/flash-report-template.md`.

---

## PART 3, THE MONTHLY REVIEW

*Reader slice: fast readers making a strategic read rather than a weekly pulse check, plus company-wide readers who may be meeting a concept for the first time. The proof bar is higher than the digest's. Reader groups are defined in `about-us.md`.*

*Structure: `monthly-review-template.md`.*

### Voice, observation not instruction

The reader is Product, Sales, or C-level. The goal is to nurture a decision, not hand one down. No imperative verbs opening an item (Investigate, Decide, Confirm, Publish). Open with what was observed, let the implication sit there rather than stating the conclusion for the reader.

Bad: "Investigate the feedback from those two accounts as a product signal, not a messaging problem."
Good: "Two buyers, two deals, the same doubt. Both independently raised versions of the same concern this quarter, one on setup time, one on data accuracy, both claims we lead with."

### Structure, reversed from the Digest

Impact first, proof at the close. Shape: impact statement, one or two sentences of context, then a proof line, source-honesty tagged, dated and linked.

Bad: leading with the event ("Groundline hired a new VP of Partnerships") and ending with why it matters.
Good: leading with the implication ("Two competitors are quietly repositioning above us") and closing with the named hire and date as the proof.

### Altitude rule

Every claim answers "what does this mean for the business or buyer," not "what does the feature do." If the sentence can't complete that in one clause, it stays in the working record instead.

Bad: "No in-platform partner messaging."
Good: "Buyers are asking for something we already offer and a group 1 competitor doesn't, worth confirming this is said explicitly in sales conversations."

### Working record, plain words

The working record sits on the reader's page, so it is written for the reader. Three of its parts carry reader names. Not kept this month holds the candidates the gate did not keep. Dates to read with care holds dates that look sure but are not. What this month did not read holds the sources and questions the run could not reach. Their old names, Candidates not selected, Date traps found and Coverage gaps, are retired. Each item is a bold title, then one or two plain lines. No labels that weigh a case, such as For and Against. No names of research steps or stores. Structure: `monthly-review-template.md`, Section 7.

Bad: "For: standing evidence of a weaker year. Against: the filing has no date."
Good: "The filing has no date, so it can't be placed in November."

### Sufficiency, trend condition

The trend check is the monthly-only condition of the sufficiency check (`operating-rules.md` §10). If there isn't enough reality check history for a genuine time comparison, don't stretch two points into a trend. Run a dedicated fresh search against the theme watch list itself, topic by topic, not company by company, to establish an honest current-state baseline instead.

Bad: calling two reality checks a "four-month view."
Good: "Two reality checks exist so far, not enough for a trend line. This section reflects a fresh baseline search instead."

### Market lens voice

Same observational register as the rest of Part 3. An observation drawn from the not-ours block of the matrix says so in the sentence. Never present a market theme as one of our theme watches.

### Opportunities section

No numbers, divider between each item. Each opportunity stores its kind on its own line before its title: Sales point, Content angle or Product signal. Team code-tag kept, decoupled from any directive verb. Frame as observation plus why it matters, never as an instruction.

---

## PART 4, MESSAGES TO THE OPERATOR

*In force from 2.4.1 (10 December 2026). Every message a skill shows the operator during a run: the gate sheet, questions, status, results and suggestions. Not the digest, the review or the post, which Parts 1 to 3 own. The shapes the rules point to live in `templates/operator-message-blocks.md`. Why these rules exist: the risk of a noisy message is a tired operator and a gate approved without judging.*

Each rule is written so a reviewer, human or agent, can check it on a captured run. **Check** says how. `scripts/check-messages.py` runs the checks a count can settle and lists the others for the reviewer (`CONTRIBUTING.md`, When your change touches what an operator reads).

### What reaches the screen

**M1. The first line says what happened or what is needed.** A result, a status or the one decision. Never a file list, a version line or a narration of the run.
Check: the first line opens a result, status or decision block.

**M2. A status block shows the run's health, short.** At most four lines: the window, what was read, how many sources could not be read, how many signals. It asks nothing. A pick sheet uses the short form: one health line under the title, with the full readout on request.
Check: four lines or fewer, Not read lines counted as one (M3), one line on a pick sheet, no question mark.

**M3. A failure that could explain a thin result is always shown.** A source not read, a group not scanned, a research pass stopped early. Failures that share a reason share one line: the label, the reason once, then every source it hit, as in "Not read, the site blocks automated reading: Sorrel newsroom, Brandsure blog." A failure with a reason of its own keeps its own line: "Not read: Inkhaus pricing page, the page no longer exists." These lines go in the status block or right under it, and may take it, or a decision block, past its length (M3 wins over M2 and M16). In the short form, a few words in the health line name them. In the weekly digest a stopped search is resumed before the sheet, so it is never named there (Step 5.1).
Check: every unread source or skipped group in the run record is named or counted on screen, and named in the full readout. No two failure lines in one message share a label and a reason (`scripts/check-messages.py`).

**M4. Information that asks for nothing stays off the screen.** These go to the run log only: writing-layer versions, template versions, timing, plugin updates with no action, the memory notice, files read, the write plan, checks and read-backs that passed.
Check: none of these words or lines appears in the message.

**M5. The version stamp shows only on a mismatch.** When a run read a wrong or missing version of a writing-layer file, one line says so. Otherwise the stamp stays in the run log.
Check: a versions line on screen comes with a mismatch in the run record.

**M6. Two levels, no more.** Level one is the message. Level two is the readout drawn from the run log, shown when the operator replies "details" to one Details line at the end. No third level.
Check: one Details line at most, and no link from the run log to another layer of notes.

**M7. Context comes after the action.** An option's consequence is shown before the choice only when it changes which option to pick. Everything else is said once the choice is made.
Check, judgment: for each consequence line before a choice, would the choice change without it?

**M8. No narration of the method.** No sentence describes what the run did step by step, or why the method works.
Check: no sentence says what the system did, anywhere in it, such as "I read", "I checked", "I made sure", "This run looked" or "Writing layer read", and none explains a rule.

### How a question is asked

**M9. One kind of question per message.** Several items of the same kind may share one question, numbered, such as sorting five competitors. Two different kinds of question are never open at once.
Check: one decision block per message.

**M10. Every question uses the decision block, and no option is marked.** A bold line that says the point, then one option per line: a letter and one to five words naming the result. Options are never marked: no suggested, recommended or your-setting tag, and no label set apart in bold. When nobody answers, the run takes a quiet default: the silence line says what happens (M11), and the message never shows that default as a suggestion. Each label makes sense on its own, read without the question: "Follow Sample Group instead", never "Merge them". The five-word limit applies to labels we write, never to a term the method defines, such as a group name. A reason or cause goes on the line under the question, never in an option. A typed reply is the answer, never an option: a question that asks for typed text says on the line under it what to type, and no option reads "Type ...". A skip option says what skipping does, such as "Skip, sort them later", and what skipping costs sits on the line under the question, before the choice (M7). The emoji on the bold line has one meaning, from THE EMOJI SYSTEM above, and an emoji that is not on that list is never used.
Method names allowed as labels: "What buyers will hear".
Check: options on separate lines, labels of five words or fewer unless the label is a method name listed above, no label opening on "Type", no option with a mark or a bold-only label, and the emoji on a title from the emoji list (`scripts/check-messages.py`, also with `--skills` on every skill and template, and `--changelog` on every update headline). Judgment: a reader who sees only the label knows what happens if they pick it.

**M11. Every question says what silence does.** "You decide now" questions say the run waits. "You decide when ready" questions say the setup stays as it is.
Check: one line on silence in every decision block.

**M12. A code has one meaning.** A reply such as "A" or "2B" can only point to one option. Words count the same as the code: "merge" equals "A. Merge".
Check: no two open questions share letters; the skill reads the label words as an answer. A line that holds only a code like 1A, with no label, fails (`scripts/check-messages.py`).

**M13. The pick of three is never split and never pre-selected.** The candidates come in score order, with no option marked. A thin week (one or two candidates) has no pick: its keep question is a decision block like any other, with no option marked (M10), per the weekly digest's Step 9.
Check: no candidate and no option carries a mark.

### Who decides

**M14. Each decision sits at one level.**
- *You decide now:* the pick, where the digest lives (once, with the first pick), adding a company to the list. The run waits.
- *You decide when ready:* identity changes, radar names, flagged topics, a quiet market, better sources, rule coverage, schedule lines. They go in the improvement matrix, never in a question mid-run.
- *We decide, you can change it:* closing lines, the 💬 line, scheduling, saving and publishing profiles. Said in one line after the fact.
Check: no "when ready" item asked before the digest is delivered.

**M15. Improvements come once, at the end, in one matrix.** Action, what it improves, the time it takes. Sorted by impact, actions under five minutes flagged, at most eight rows. Rows of the same kind are merged into one. Beyond eight, the rest fold into one counted line ("3 more fixes, ask to see them"), per M17. After the first digest, the matrix opens from the inputs item of the four things to set up today, and the tasks on your own data open from their own item, in a table of the same kind (weekly digest, Phase 3).
Check: one matrix per run, after the result; eight rows or fewer; no two rows with the same action.

### Length

**M16. A length per block, never one limit for everything.** Set by test on 10 December 2026: one word limit for every message held, but cut meaning on the pick sheet (claims cut to a few words, reasons made cryptic, source links dropped).
- **Short messages** (result, status, a single question): at most 80 words of prose, a ready-to-paste post excluded, and so is the edition a weekly digest with only here shows in full in its result (`operating-rules.md` §11, Read layer). Only prose counts toward the 80 words. Lines quoted from the operator's files, list items, table rows and a question's options sit outside it. A status block in four lines, its Not read lines counted as one (M3), a decision block in five lines plus its options, a result block in three lines after its header.
- **Pick sheet:** no limit on the whole message. Each candidate shown in full keeps its full claim in one sentence, one plain sentence on why it matters, and its source link. A folded candidate is one line (M17).
- **Never cut to fit** a claim, a date, a score or a source link.
Check: word count of each short message; on the pick sheet, each candidate in full has a claim, a why-it-matters sentence and a link.

**M17. Fewer, better options. Fold the rest, never hide it.** Content is disclosed in proportion to its quality. An option reaches the operator in full only when it passes its quality bar; below the bar it is folded to one line, never deleted, and the operator can ask for its detail. When nothing passes, the message says so and shows the best option with its weak point.
- **Pick sheet (the human gate).** At least three candidates are always shown in full, so the pick of three stays a real choice (M13). A candidate beyond those three that is weak shows one line: claim, score, and why it is weak. It stays pickable on the same footing as the others, and the pick question says so: the operator can pick any candidate, folded or not. Weak, draft definition: Low threat, or event date not confirmed inside the window, or company identity not confirmed, or a single self-declared source with no link.
- **Thin-week sheet.** When only one or two candidates pass, every candidate is shown in full: there is nothing to fold.
- **Post options.** A post is shown only when its angle is real: the trend option when the three signals share a pattern, the buyer option when each signal maps to a question a buyer asks. Each shown post differs from the others in more than wording, and every link in it works.
- **Everything else.** Folded items are counted in the message ("2 weaker options folded") and opened from the Details line.
Check: every option shown in full names the bar it passed (on the pick sheet, the anchor on its Score line); the pick sheet shows at least three in full, and a thin-week sheet shows all of its one or two in full; folded items are counted.

**M18. The reply is the message, start to end.** In every conversation in the project, a run or not, a reply that has worded text is that text and nothing else. A reply with no worded text puts the answer on its first line, then at most three lines the operator needs to act on, 80 words at most, lines quoted from the operator's files not counted. No sentence says what the system did or checked, unless a skill gives its words, such as the one line after the fact in M14. Claude reads this rule in the skill `skills/reply-rule`, whose description it sees in every conversation where the plugin is installed (`operating-rules.md` §11, Reply rule).
Check: no sentence outside the worded message; no sentence such as "I checked", "I changed" or "I made sure" that a skill did not word; a reply with no worded text is 80 words or fewer, quoted lines aside.

### Update headlines

The headline of each `CHANGELOG.md` entry is the bold sentence after the version and the date. Operators see it in the Update available line, so it is a message to the operator like any other. `CONTRIBUTING.md` shows headlines to copy and headlines not to copy.

**U1. The headline says what changes for the operator.** It names what they now see, get or can do. It never describes how the system works inside, which is narration of the method (M8).
Words an update headline never uses: "check", "checks", "checked", "checking", "checker", "compares", "compared", "comparing", "verify", "verifies", "verified", "validate", "validates", "validated", "test", "tests", "tested", "testing", "parity", "script", "scripts", "fixture", "fixtures", "harness", "regex".
Method names an update headline may use: "reality check", "reality checks", "monthly reality check", "monthly check", "monthly checks".
A listed word inside one of these names is allowed, because operators know the name.

**U2. The headline is said in positive words.** It says what is now true. What stays the same is left out: the headline names only what changed.
Denial words an update headline never uses: "not", "no", "never", "nothing", "none", "no longer", "does not", "doesn't", "do not", "don't", "won't", "can't", "cannot", "isn't", "aren't", "didn't", "wasn't", "weren't", "hasn't", "haven't", "shouldn't", "nobody", "neither", "nor".

**U3. One sentence, and a fix release says no more.** The headline is one sentence. A fix release (the last number of the version goes up, such as 2.24.1) has its headline and nothing after it: no text on the line and no note or line below it. A minor release may add detail after the headline. A major release may also add its update note.

Update headline rules apply from version: 2.25.2. Older headlines stay as they were written, and some of them break these rules. Copy only the headlines `CONTRIBUTING.md` marks to copy.

Check: on every pull request, `scripts/check-messages.py --changelog` fails a headline that uses a word from the two lists above, holds a second sentence (a full stop, ! or ? with more text after it, abbreviations such as "e.g." and initials such as "U.S." excepted), or, in a fix release, has text after it on the line or any line below it, up to the next entry. An entry with no bold headline fails too. Judgment, answered by the reviewer: the claim is true of the change, no bigger than what was built, and an operator with no context knows what it means for them.

---

*v46*
