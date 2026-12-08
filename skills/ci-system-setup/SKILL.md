---
name: ci-system-setup
description: "Setup skill, two phases. Phase 1, content: welcomes the operator, lists the documents to drop by priority, extracts and maps them, reads the company's voice, asks only for what is still missing (a guided path when there are no files), plays it back one focus per message (how we read you, open questions, a recap of what the first digest needs, the first digest offer), then writes About Us, Competitor List, Watch List and Voice once confirmed. Runs only for a new setup, skipped when these already exist. Phase 2, architecture: builds the data folder in the operator's Claude project, shows the layout and creates the missing parts blank once confirmed, then does the same for Notion only if Notion is a read layer or backend. Never adds competitor data or digest content. Trigger phrases: 'set up competitive intelligence system', 'build notion workspace', 'run workspace init'. Phase 1 runs once per company; Phase 2 is safe to re-run any time."
---

# Competitive Intelligence System Setup

*Where files are: the method files (`rules/`, `templates/`, `docs/`) ship with the plugin, two folders above this skill's folder. The operator's files (`configuration.md`, the content documents, profiles, trackers and outputs) are in the data folder, `competitive-intelligence/` in the Claude project (`operating-rules.md` §11).*

*Two distinct jobs in one skill: getting the content right (who you are, competitors, watch list, voice) and getting the structure right (the data folder everything else reads and writes to, and the read layer where readers go). A brand new fork usually needs both, in order. An already-populated workspace only needs the second.*

## Route first

- The phase is chosen at Step 0, and the choice is stated in the first line. On a fresh setup, the welcome (Step 1.1) is that first line: it states that setup starts, and no separate phase line comes before it.
- If the earlier conversation is gone during Phase 1, start again from the opening (Step 1.1). Re-read any files still attached. Do not resume from remembered answers.
- If Phase 2 was interrupted, check what already exists before creating anything, and confirm each item again.

## Status

**Mode:** Phase 1 runs once, only when needed. Phase 2 runs once per new data folder or read layer, and is safe to re-run any time after that.
**Human gate:** Phase 1 reads before it asks, and nothing it read is written until the operator confirms it. Every item Phase 2 proposes to build gets shown and confirmed before creation, even on a re-run.

---

## Step 0, decide which phase to run

First check that this conversation is inside a Claude project, since both phases save to the data folder there. If it is not, stop before asking anything and say: "Setup needs a Claude project to keep your data. Open Projects, create one, start a conversation in it, then say continue setup."

Then, before asking anything, check whether `about-us.md`, `competitor-list.md` and `watch-list.md` already exist in the data folder with real, specific content, not placeholders.

**If they exist with real content** (an existing company's case): skip Phase 1 entirely, say so plainly, and go directly to Phase 2.

**If they do not exist, or are template shells:** run Phase 1 first, then Phase 2 once Phase 1's output is confirmed.

Never run Phase 1 "just in case." Asking someone to re-answer who their company is when that document already exists and is correct is exactly the friction this check avoids.

---

## PHASE 1, content

*Only runs per Step 0. Gather what exists before asking anyone to write: attach, map, fill. The operator's job is to hand over what they have and confirm what was read, never to author documents from scratch.*

### Step 1.1, the opening

One message: why setup matters, how a week works, then the documents that make it fast, by priority. Organise by what each document gets the operator, never by the input families, the reference files or their sections.

The wording, adapted only to fix a fact:

> 👋 Welcome. Our job is to help you run competitive intelligence as a weekly habit, with low effort: the system does the watching, and you stay the editor who decides what matters.
>
> **How it works.** Competitive intelligence means knowing what your competitors do, early enough to act. Each week we read your market and bring you a short list of the signals we found. You pick the three that matter most, we write that week's edition around them, and you share it with your team. That pick is your one weekly decision. [Read more]([System repository]/blob/main/docs/using-the-system.md)
>
> What we can't do is know your company better than you. Setup is the step that makes every later edition sharp, and the fastest way through it is to drop what you already have. By priority:
>
> 1. Your website, plus the exact pages where your best content lives (product, about, blog, press): who you are, the lens for everything we find.
> 2. Lost-deal list or CRM closed-lost reasons: who costs you deals.
> 3. Strategy, positioning or product direction note: where a competitor could cost you deals.
> 4. Sales battlecards or competitor list: who else to watch.
> 5. Marketing or communication guidelines: your tone.
>
> Any file I can read works: PDFs, slides, docs, spreadsheets or links. Nothing to hand? Tell me and I'll ask a few short questions instead.
>
> Setup takes about 10 minutes if you drop files, about 25 if I ask you questions.
>
> **Next:** A. Drop your files and links *(suggested)* · B. Nothing to hand, ask me questions

The welcome is the first line of the conversation; it never names the reference files. The How it works lines are the one explanation of the method the operator gets before setup: what competitive intelligence is, the weekly rhythm and their weekly decision, nothing on the mechanics, which sit behind the Read more link. Every Read more link in a setup message is built from the System repository address in `configuration.md`, or, while that line is missing or still the example, from the `repository` field of the plugin's `.claude-plugin/plugin.json`, as a full address, since a chat cannot open a path inside it; never from memory. The welcome is the one message allowed past the three-to-five-line rule (Step 1.7), because it carries the rhythm and the documents together. It shows no option panel: the operator reads it, then types or drops files.

**Help scales with demonstrated need.** The How it works lines and the list are all the help the opening carries. Give where-to-find guidance for a document only when the operator asks about it. Full guidance belongs to the guided path (Step 1.6).

### Step 1.2, extract and map

Read every attachment, link and typed answer. Fetch each link. For the operator's company website, read by what setup needs, not by a page count:
- **Always:** home (positioning, value promise, voice), product or features (what they are, the job they do), pricing (business model, segment, who they sell to), about (company facts, mission, market, often why now), customers or case studies (who buys, buyer roles, markets).
- **When they exist:** solutions, industries or "for teams" pages (segments and target buyers), comparison or "vs" pages (competitors named in the operator's own copy), and the blog's five latest posts from the last 12 months, by the publish date printed on the post, never an updated date; a post with no publish date is read but never counts among the latest (why now, themes, product direction, voice).
- **Skipped at setup:** integrations or partners, press, careers and changelog. They feed later digests, not setup.

One page per type, the one the site's navigation links to; for pricing, the page that prices the core product, when the navigation's pricing page covers another product. A type the site does not have is noted and not looked for elsewhere. Pages the operator links to directly are always read in full, on top of these. A link that cannot be fetched is noted with its address and treated as not read. Map each passage to the six input families. One document can feed several families, and one family can draw on several documents.

| Family | Lands in | Section |
|---|---|---|
| Who you are | `about-us.md` | What we are, value drivers, theme watches, ICP, buyer archetypes, product direction |
| Competitors | `competitor-list.md` | Direct or watched, by group, with identifiers |
| Watch topics | `watch-list.md` | One block per topic |
| Voice | `voice.md` | The voice profile (Step 1.4) |
| Deal evidence | `about-us.md`, and the competitor step | Loss patterns; it also places each named competitor as direct or watched |
| Regulation coverage | `about-us.md` | Regulation or standards coverage |

For every family, keep its sources by name, so each extracted line can say where it was read.

**What counts as material.** Only what the operator's company wrote. In an attachment that carries an earlier assistant's output, such as a pasted chat, only the human lines are material; restatements and claims of what was done are ignored. One exception: a list the operator hands over counts as the operator's word once confirmed, whoever compiled it, such as a competitor list built with search or a review site's alternatives page. Its names are read back in one message, "This is what we collected: confirm or edit", before any sorting question. A competitor name found only in the operator's own published copy, such as a blog post, is collected the same way: shown under "This is what we collected: confirm or edit", never put in the running list until confirmed. A list pasted twice is read once, silently. Where part of a file is unreadable, such as garbled characters, that part is not read and the readable words around it still are.

**A dense answer is mapped like an attachment.** When one reply fills several families at once (a website, links, competitors and a description), every family it fills skips its question.

**Only what was read.** A gap stays a gap. Nothing is inferred from the company's category, from another company, or from general knowledge, and nothing is filled to make a document look complete. Where two sources disagree, keep both and mark the conflict for the confirmation step. Do not resolve it silently.

### Step 1.3, pre-qualify, silently

Grade each family against its checklist. The checklists are owned by the first-result design; they are held here until that design graduates to `docs/`, after which this table is replaced by a reference.

| Family | Qualifies when the material contains |
|---|---|
| Who you are | The category named; one thing the company is not, as a scope boundary (Step 1.5, item 2: a product, buyer, market or model it does not serve; a product attribute such as "no fees" does not count); one value driver framed as a buyer outcome |
| Where a competitor could cost you deals | At least 3 theme watches (`analysis-rules.md` §3) |
| Competitors | At least 8 names the operator gave, with no upper limit, every one counted whatever its group, at least 3 of them direct (on deal evidence or the operator's call), each ambiguous direct name with a confirmed website; no other group is needed |
| Watch topics | A topic plus why it matters; what to scan for, the noise floor, where it moves and how often can be completed in setup; a missing where it moves or how often shows as a fix and never lowers the grade |
| Voice | At least a paragraph of the company's own customer-facing prose |
| Deal evidence | Optional at setup, never graded as a gap: named lost deals, or a loss pattern tied to a competitor |
| Regulation coverage | Optional at setup, never graded as a gap: a status per regulation is asked at the first regulation finding (`operating-rules.md` §10.3) |

Two readings keep the checklist consistent. **Category named:** a plain description of what the company sells, in its own words, counts; a label borrowed from a competitor's row does not. **Ambiguous name:** a common word, a place or person name, or a name shared with another known company. When unsure, treat the name as ambiguous.

Buyer roles and frictions, ICP segments and product direction are bonus inputs (Step 1.5): they never lower a verdict. Each graded family gets one verdict: **Good** (every criterion met), **Thin** (something present, a criterion missing), or **Missing** (nothing read). A Thin or Missing verdict records the exact criterion that failed.

**Qualification is silent during intake.** No verdict, praise or warning is shown while the operator is attaching or answering. The verdicts are handed to the guided snapshot (Step 1.7) and first show in its closing recap.

### Step 1.4, the voice read

From the same material, read how the company talks into a voice profile. Use customer-facing material only. The best input is marketing or communication guidelines, which state the voice outright; next is an existing corpus of published copy: website, deck slides, one-pagers, brochures, posts, newsletters. Internal notes and strategy memos describe the company, they are not its voice. Text marked for external use counts wherever it is held, including inside an internal document.

The profile, labelled **Your voice, as we read it**:
- **Register:** two or three "this but not that" pairs, plus the position on the four tone dimensions: formal or casual, serious or funny, respectful or irreverent, matter-of-fact or enthusiastic. A register the operator states outright ("plain English") is recorded here with its source, and does not stand in for the reading.
- **Words:** what they say, and what they never say. Recurring words observed in their copy count as what they say; a never-say rule comes only from a rule the company states, since absence from copy proves nothing. Every "say X, never say Y" rule the company has belongs here, with its source, even when it looks like craft and even when the material files it under positioning. Company rules on how copy is built, such as a signal that a person decides wherever AI is mentioned, belong here too. `voice.md` is the only home for word rules, with two exceptions: the category name and the words the company uses to describe its own AI stay in About Us, because they are the position itself; and a rule Language Guidelines already states is not copied, since craft already applies. Words may be a short list; the setup summary shows the most distinctive few.
- **Close to your words:** one sentence taken from their material, keeping their own key words and order, labelled as close to their words rather than quoted, so it never needs to be exact and is never presented as a quote. Never written for them: a sentence that cannot be traced to a passage of their material is left out.
- **About competitors:** how their material talks about competitors: named or unnamed, and in what tone. Kept for later output use and not shown in the three-line snapshot block. If the material never mentions competitors, write "not seen".
- **Also caught:** enrichment, filled only when the material shows it, each line with its source: audience shifts (whether the tone changes by reader); formatting habits (heading case, numbers, percent style, spelling variant); claim discipline (how claims are backed, such as figures with attribution or third-party quotes); signature phrases that recur; how they name people (customers, clients, members, "your team"); do and don't pairs, only where their guidelines state them; languages and locales they publish in. Never asked, never graded, never counted toward the Voice verdict, and left out silently when nothing shows. A conflict inside these items, such as mixed spelling, is recorded in `voice.md` and never raised at confirmation.

Store the profile in `voice.md`, in the template's structure, with each line's source. It is a company layer on top of `language-guidelines.md` and never edits it: Language Guidelines keeps structure and craft for every company, `voice.md` only tunes register and words. About Us, Positioning vocabulary keeps only the terms that carry the position: how the category is named and how the company describes its own AI. When the Voice family is Thin or Missing, leave the lines that the material cannot support empty, never derive a voice from the company description, and ask once as below.

**The voice ask, once.** When the Voice family is Thin or Missing after mapping, in either path, ask one skippable question, placed as Step 1.7 step 3 sets it, naming the best input first: "Do you have marketing or communication guidelines? If not, published copy works: your website, a brochure, posts or a newsletter." A link that is given is read like an attachment; when it too comes back as summaries only, ask once more, in one line, for a pasted passage. Never ask the operator to describe their own voice, and never count typed answers to other questions as customer-facing prose.

### Step 1.5, fill the gaps

Ask only for what the minimum valuable set still lacks after mapping. Never ask for anything the material already answered, and never ask the operator to restate a document. These questions are asked inside the guided snapshot (Step 1.7): item 1 before the mirror when the material lacks it, items 2 to 5 as its questions (step 3).

**Never ask twice.** Keep a running record of every item answered, including an answer given early, out of order, inside an answer to another question, or in a correction. Before any question, check the record: an item already answered is shown for confirmation at the recap, never asked again. A skipped item is not asked again either, except from the fork in Step 1.7, step 5.

The minimum valuable set (Step 1.7 sets the order in which it is asked):
1. Company name, plus a website or two lines on what it does. This feeds the mirror. When two lines were given, the website is still asked once, skippable: it is the company's identifier.
2. The category, and one thing the company is not. Together they let a competitor signal be read as coming toward the company or moving away. A valid answer is a scope boundary: a product, a buyer, a market or a business model the company does not serve. Contrast lines about the work ("a system, not a project") and credibility claims ("not a newcomer") do not answer it; they are kept as positioning, and the question is asked once more with an example of a boundary. A date or figure in an answer that conflicts with the material is raised as a conflict question (Step 1.2).
3. At least 8 competitors, with no upper limit, at least 3 of them direct, with a confirmed website for each direct name that is ambiguous. Run as the competitor step below.
4. At least 3 watch topics, each with why it matters. What to scan for and a noise floor are asked as one short follow-up per topic.
5. At least 3 theme watches, as `analysis-rules.md` §3 defines them. Asked in plain words: "Where could a competitor cost you the most deals? Finish the sentence: if a competitor got better at ..., we would lose deals or ground." One answer per line, with **Next:** A. Type your answers *(suggested)* · B. Skip. Answers are kept as written: never rewritten, never offered back as proposed wordings. Only an answer that is unclear gets one open question on the spot: "Can you tell me more about this one?" An answer is unclear when it cannot be told what a competitor could cost them, which includes an answer that names only a company, an event or a feature (`analysis-rules.md` §3); the operator's reply to the open question is kept as written, and an answer still not passing §3 is kept and graded Thin, never rewritten. With fewer than 3, no follow-up asks for more: the gap shows in the closing recap. Once 3 are given, ask "Anything else?" one time, skippable, and never again; not at all after a clarification on the same step, or after the operator moved on.

**Bonus, never required.** Buyer roles and their frictions, ICP segments and product direction sharpen scoring but are not part of the minimum set. They never lower a grade and are never shown as a gap. Once the minimum set is met, or when the operator chooses to fill thin spots, one message offers them together as optional ("Want to sharpen it? Tell me who buys and what blocks them."), skippable in one word.

**The competitor step.** A competitor is whatever the operator's buyers weigh against them, and only the operator's evidence or call makes one (`analysis-rules.md` §1.1). Every name on the list comes from the operator; search never adds one, it can only propose. A company found while reading or gathering that is not in the operator's material is proposed under "This is what we collected: confirm or edit" only when it passes same buyer and same job, each with a source, the operator's own copy included (the radar bar, `analysis-rules.md` §1.2). At most five names are proposed in all, those found in the operator's own copy included and shown first. None joins the list or counts toward the 8 before the operator says yes. Competitor is the umbrella word: every name the operator gives is a competitor and counts toward the 8, whatever group it ends up in, alternatives buyers already use included. Setup has one sorting job, finding which are direct: the real threats. Every other name is kept as "to sort after your first digest", which closes the first digest (`weekly-digest` SKILL, write run). The step has two short questions, each skippable, asked only for what the material did not already answer:

1. **Who do your buyers compare you with?** Names are enough: at least 8, and every name beyond is kept. One line under the question, the step's only nudge: "The more competitors you name, the sharper your digest." Point to where the names are, rather than memory: the sales team, the lost-deal list, the CRM's closed-lost reasons, the evaluations lost or won. Asked once. When the answer leaves fewer than 8, or fewer than 3 direct, the gap is never asked again: its distance line and fastest fix show only in the first digest step (Step 1.7, step 5).
2. **Which of these are direct competitors, the real threats?** A pick of the full list, by number. One line before the question, always shown, even when the operator named the direct ones early; it is the one line allowed before the pick: "Direct competitors are read in full every week. The others are reported when something happens." A name is direct on a qualifying loss or an active evaluation (`analysis-rules.md` §1.3: a loss inside the recency window and on the category or a nearby product area listed in `configuration.md` Settings, or a prospect demonstrably weighing them against the operator), or on the operator's own call, recorded as such with no deal asked for. Anything can be direct on the operator's call, including a tool or a default. A tick with no deal or occasion behind it, a single mention, or only a loss outside the recency window is recorded with the operator's call as its route, the loss kept on the entry. A name placed direct in an attached file with no deal or occasion behind it is confirmed once in one line ("Is this one direct on your call?"), never assumed. A no or a skip keeps it to sort, never direct. The deal or the occasion is never asked for; never a group number either.

Setup never asks which names are tools or defaults buyers use instead. A name the operator volunteers as one is recorded as an alternative buyers already use, still counted toward the 8 and never scored as a threat by the system. A score the operator sets is kept.

**Every count names both numbers.** Wherever the competitor count shows, it reads "9 competitors, 2 of them direct", so a request reads as about directness, not volume.

**Check spellings, only when needed.** After an answer that names companies, a line just above the next-step block of the next message appears only when a name looks misheard or sits close to a name already on the list: "Check the spelling: Acme Analytcs, or Acme Analytics?" Two names that are plainly different companies are never asked about as duplicates, and names that look right are never read back. The flagged name gets a proposed spelling or a "same as X?"; the operator confirms or corrects it in the same reply as the message's own answer. A read-back left unanswered keeps the names as given, and the open spelling or duplicate shows again in the closing recap. A proposed spelling resolves a name the operator gave; it never adds one.

**Websites are found, not asked for.** For each direct name that could be mistaken for another, look up the candidate website for the name the operator gave and ask "Is this the one? Name: domain", as a yes or no per name. Looking up the identifier of an operator-given name is allowed; it never adds a name. When no candidate is found, ask for the website once, skippable. All the checks go in one message, which counts as one question. A name whose spelling is still open is checked under the spelling the operator confirms, or both spellings are put in its line. Each name is its own numbered line; a single "yes" to several lines is read as yes to every line that proposed a website, and a skip for a line that asked for one. A direct name that is not ambiguous needs no website, and neither does a plainly well-known product (a spreadsheet tool, for example); the recap shows a website only where one was checked.

**The four checks run in the background, on every name the operator gave** (`analysis-rules.md` §1.2). They never add a name and never move a direct competitor down. A direct name with a low score gets one note line in the recap, as §1.2 sets it. They surface as at most two plain questions in all, just before the closing recap: a name to sort that passes all four ("Do buyers weigh this one against you in deals?"; when several pass, the one with the most overlap on same buyer and same job, then the first named), and a name §1.2 flags as looking off ("This one looks far from what you do. Do your buyers really compare you with it?"). The operator's answer stands. A bare yes to the first question makes the name direct on the operator's call, recorded as such; only an answer that names a deal or an evaluation records that route.

**Below 8, or below 3 direct.** The distance line shows only in the first digest step (Step 1.7, step 5), in one line naming what is missing ("Two more direct competitors and your first digest is at full quality."), pointing to the sales team and the lost-deal list. It is never asked again inside the questions, and the recap shows it only as the count in its table, never in its gap list. Never fill the gap from search. Setup proposes at most five companies found while reading or gathering, under the radar bar (the competitor step above), and none joins the list without the operator's yes; suggesting companies from an open market search is a separate feature, never part of setup. The distance is a quality label, never a gate: the first digest can always run (Step 1.7, step 5).

**One short question at a time.** Each question is one line, and every question can be skipped. A skip is recorded against its family and the flow moves on. What a skip costs, and how it is shown, belongs to skip-aware setup, not to this step. Nudge, never block.

**Confirm, never rewrite.** When the set is gathered, the operator sees what was read, with each source, and confirms or corrects the lines that are off. The voice profile shows as its three lines, plus one summary line when anything was caught ("Also caught: 3 things about how you write, kept in your voice file"); About competitors and the caught items themselves stay internal. A skipped item shows as "not given", followed by one plain line on what it costs, taken from the input map in `operating-rules.md` §10.3. No other verdict is shown. The confirmation is shown as the snapshot's closing recap (Step 1.7, step 4).

**The confirmation is the one step that cannot be skipped.** Nothing is written to a document before it is confirmed. If the operator skips or does not answer, ask once more in one line; if there is still no confirmation, stop Phase 1 with nothing written, list each skipped item once with its cost line, and say that replying "confirm" picks it up from here.

### Step 1.6, the no-files guided path

Runs when the operator says they have nothing to attach, or replies to the opening with only a name.

**Full guidance lives here, offered once.** One short message, headed 🔑, on where each document usually lives: the website's about and product pages; the sales drive for the pitch deck or one-pager; the CRM's closed-lost reasons, or the sales lead, for competitors; the marketing drive for marketing or communication guidelines. When the operator replied with only a name rather than choosing questions, add: "Or answer a few short questions and we start from there." When they chose questions, leave that line out.

Then ask set item 1 from Step 1.5, the company name and website, one short question at a time, each skippable: a website that can be fetched is read through Steps 1.2 to 1.4 like an attachment, and every family it answers is not asked again. A website that cannot be opened is said in one plain line, as a fact and not a verdict, followed by the other half of set item 1: two lines on what the company does. The rest of the minimum valuable set, and the voice ask, are asked inside the guided snapshot (Step 1.7), as on every path.

Collect only the minimum valuable set. Everything else is left for the snapshot to name by what it would get the operator.

### Step 1.7, the guided snapshot

*The reward for setting up, delivered as a guided sequence: one focus per message, so nothing the operator has to answer is buried. A single end-of-setup summary was tried first and was too dense: its reply ask was missed. The sequence also carries the gap filling of Step 1.5 and the confirmation, so the operator meets one flow, not a questionnaire followed by a report.*

**Every message has the same shape, every time.** A header in bold, with its symbol, on every message, never dropped: 👋 for the welcome, 🗺️ for the mirror, the closing recap and a stop with nothing written, 🔑 for every setup question, the guided path included, ▶️ for the first digest step. Then a bold lead sentence that says the point first and keeps its subject and verb, three to five supporting lines, and detail left in the files. Sentences are short, one idea per paragraph, never a long block; a list the operator reads or answers from is a bulleted or numbered list, never options run together in a sentence. Labels such as **Why it matters** or **We look for** are bold everywhere, never italic. A field with nothing in it shows its text in italic, *not in what you gave us*, so an empty line never looks filled. Then a next-step block, set apart from the content, with one suggested action and the alternatives, written out, each choice with a bold letter and on its own bullet line:

> **Next:**
> - **A.** Yes, this is us *(suggested)*
> - **B.** Correct a line

In this skill, next-step blocks are written on one line for brevity ("A. Confirm · B. Correct a line"); on screen, each choice is its own bullet with its letter in bold.

**Letters for choices, numbers for items.** Choices in a next-step block carry letters (A, B, C); items in a list the operator picks from or corrects (names, topics, recap lines) carry numbers. A reply of one letter is that choice. At the closing recap, a bare number is read as the line to correct, never as Confirm; before writing, a one-letter confirm is read back in one line ("Taking A as Confirm.").

**Never suggest an interpretation.** When a reply could be read more than one way, such as a bare list of names, the question that clarifies it marks no option as suggested.

**In a setup question, the pick comes first.** The lead sentence is the question, the options follow it, and any reminder of what was given comes after, in at most two lines. Messages with a fixed lead (the mirror, the closing recap, the first digest step) keep their lead and carry their pick in the next-step block. A message that asks the operator to choose always offers a skip, except the closing recap's confirm.

**A panel only to pick from a list.** The written next-step block is always there and is the contract. A clickable option panel is added only when the operator picks items from a list of four or fewer, such as proposed topics, a topic's purpose or a short sorting question: no item is marked suggested, since the operator's own list is never pre-ticked, and typing stays open. A message to read, to type into or to confirm never shows a panel: the welcome, the mirror, the website check, a free-text question, the closing recap and the first digest step. A list longer than four is written in full and numbered, with no panel, and the operator types the numbers. Where the surface cannot render a panel, the operator types the answer and the flow is the same. A panel never carries an option the written block does not.

**Plain words.** Every message says what the operator gets, then what to do. Method names never reach the screen. Every sentence keeps a subject and a verb. Text written at run time, such as a What you gain cell, uses the words in the table below too: what the system finds is a signal, never a move, even when the operator's own files say move.

| Internal term | What the operator reads |
|---|---|
| Scan, scan line | What we look for |
| Noise floor | What we leave out |
| Topic source | Where it moves |
| Topic pace | How often it moves |
| Watch topics | Topics to follow |
| Gate, unlock the digest | Ready for your first digest |
| Group 1 | Direct competitors |
| Group 2 | Adjacent competitors |
| Group 3 | Partners and influencers |
| Group 4 | Emerging and niche |
| Group 5 | Alternatives buyers already use |
| Watched, groups 2 to 4 together | Others to keep an eye on |
| Not yet placed in a group | To sort after your first digest |
| Finding, candidate | Signal |
| Deal evidence | Deals you lost |
| Sources, Evidence Registry | Sources we check |
| Identifier, domain | Website |
| Recap, confirmation | What we'll watch |
| Register | The way you speak (tone) |
| Theme watches | Where a competitor could cost you deals |

"Competitors" is the only word for companies on the list; never "players". Group numbers never reach the screen; the group names do.

**The sequence.**

**1. The opening.** Step 1.1. Steps 1.2 to 1.4 run silently on what comes back.

**2. 🗺️ This is how we read you.** The mirror, the operator's first editorial act.
- An italic line naming what it was read from.
- A bold lead sentence: what the company does, in its own words.
- Four lines, one each: **Your market**, **Why now** (what changed in the market that makes the offer needed now), **You win on**, **You are not**. A line the material does not answer reads *not in what you gave us*, in italic; nothing is inferred to fill it.
- **Your voice, as we read it**, three lines: **The way you speak (tone)** (at most two "this, not that" pairs and the position on the tone dimensions), **Words** (up to three they say, up to two they never say), **Close to your words** (the sentence from Step 1.4, without quotation marks, or the line left out). On rich input this is the compression: everything else stays in `voice.md`. When nothing was read, the block is one line: "Your voice: not in what you gave us yet."
- Any conflict kept in Step 1.2, one line each, as a question: "Your files disagree: founded in 2019 or 2020?" A conflict the operator does not answer here carries to the closing recap.
- **Next:** A. Yes, this is us *(suggested)* · B. Correct a line.
- A reply that adds material instead of confirming is read through Steps 1.2 to 1.4, and the mirror shows again with only the changed lines.

**3. 🔑 The questions.** Straight after the mirror, one question per message, asking only for what the minimum valuable set still lacks (Step 1.5), at most once each, never an item already answered (Step 1.5, never ask twice). No grade, no table and no distance show while the operator is giving: those wait for the closing recap, so the operator stays in the mood of handing over and switches to reading only once.
- **Order:** what you are not, when the mirror left it empty; the voice ask (Step 1.4) right here when the page reader returned summaries and Voice is Thin, otherwise last; the competitor step; where a competitor could cost you deals; the topics step; then the four-check questions (Step 1.5); then the bonus message (Step 1.5).
- Optional rows are never asked here; only the fork in step 5 and the bonus message offer them.
- An addition is read through Steps 1.2 to 1.4 and re-graded silently.
- A typed "skip" skips the question being asked; a question skipped once is not asked again.
- A typed "move on", "next", "continue" or "can we move on" closes the current topic: what was given is kept as it stands, its follow-ups and "Anything else?" are dropped, and the next topic starts. It never ends the questions; the closing recap may still show that topic as thin.
- Every name given counts toward the 8, whatever group it ends up in.

**The operator sets the length.** There is no question limit. The questions end when each gap has been asked once, or as soon as the operator says the setup feels long ("this is getting long", "enough", "let's run it"). On an early stop, every question not yet asked or still on screen is dropped, the four-check questions included, and a dropped topics step leaves topics not given (topics are never kept for the operator unpicked), and the next message is the closing recap (step 4), followed by the first digest step (step 5) with what is still missing named as its quality.

**The competitor step, inside the questions.** Step 1.5's two questions, one message each, with the running list of names shown in every competitor message so the operator never works from memory. The line on why direct matters comes before the second question, or at the top of the next message when the operator named the direct ones early. The spelling check (Step 1.5) appears only when a name needs it, and the website check runs on the direct names right after the second question: one name per line, each answered on its own (yes, no, or the website typed), so no name is lost inside another's answer.

**The topics step, inside the questions: "What topics we'll follow for you".**
- A picker of at most four proposed topics, drawn only from the operator's material and answers: the regulation and market changes they name, the AI or product changes in their space. Related items are grouped into one topic from the start, with its items listed under it (for example one "Regulation" topic with each rule the operator named listed under it), so the operator rarely needs to merge. Typing adds their own.
- A topic about finding customers, such as companies that just reached the size the operator serves, is a topic like any other.
- Then one message with every picked topic and its proposed lines, **Why it matters**, **We look for**, **We leave out**, **Where it moves** and **How often it moves**, to confirm or change. Setup proposes the last two from what it read: a source the material or the first searches name, and a pace of weekly, monthly or quarterly. It asks no separate question for them. A source it cannot name is left empty and shows in the closing recap. **Next:** A. Confirm all *(suggested)* · B. Change one · C. Skip.
- A topic too vague to run, with no scope, or so broad that signal cannot be told from volume, gets one sharpening question, as a picker of two to four purposes ("What do you want from industry news: prospects, a shift in how buyers buy, or competitor launches?").
- A reply at the lines step that adds a topic, without changing the others, confirms the others as shown; only the new topic's lines are proposed next.
- A topic is never accepted as typed without its lines: why it matters, what we look for and what we leave out, plus where it moves and how often when setup can propose them. Lines skipped here show in the closing recap, and confirming the recap confirms them. Topics the material already states with what to scan for and a noise floor are shown for confirmation in the closing recap only. When the picker is skipped, the topics the material names are kept and their proposed lines go to the closing recap.
- A topic also needs why it matters. The purpose chosen in a sharpening question is that why; for any other new topic, the why is proposed with its other lines.

**4. 🗺️ Here's what we'll watch for you.** The closing recap, and the confirmation of Step 1.5: the one place to correct before anything is written, and the one step that cannot be skipped. It opens with where the operator stands, then what will be watched.
- **Where you stand**, the one time the Step 1.3 verdicts show, as two bold-labelled lines, never mixed in one sentence, every count from the setup test in `operating-rules.md` §10.1 named, minus the Evidence Registry, which is empty on every fresh setup: **What you have:** 6 competitors, 2 of them direct, 3 topics to follow, 3 places where a competitor could cost you deals. **What your first digest needs:** 8 competitors in total, 3 of them direct, 3 topics, 3 places. When nothing is missing, the second line reads: "Nothing missing: your setup is ready for a first digest."
- A legend line, 🟢 *Good* · 🟡 *Thin* · ⭕ *Missing*, then a table, columns **Input**, **Status**, **What you gave us**, **What you gain**. The grade marker sits alone in Status. Rows: Who you are, Competitors, Topics to follow, Where a competitor could cost you deals, The way you speak (tone). Below them, without a status, the optional rows: Deals you lost, Regulation, and More about your buyers, each reading *optional* with what it would add. Sources we check reads *fills as each competitor's profile is set up*. **What you gain** says the consequence for the operator, never the mechanism: Deals you lost reads "Know which competitors are most dangerous to you right now, so you watch them closely", not "which competitors cost you deals". Every gap is named by what filling it gains, never as a deficit.
- Then **What we'll watch**, as bullets, short: what was already confirmed in the questions takes one line. Who you are, in one line, and where a competitor could cost them deals, each on its own line. Direct competitors, each with its route and its website, and a note line for any the four checks scored low. Then any alternatives buyers already use the operator volunteered, then the names to sort after your first digest, each list on one line. Every name the operator gave appears in exactly one list; before sending a recap after a correction, check that the counts before and after add up, and that no name was dropped. Topics to follow, one line naming them when each was confirmed with its lines; a topic whose lines were not yet confirmed shows them here. A topic with no source or no pace says so on its line, as "where it moves: not found yet" or "how often it moves: not set". The way you speak, in one line, and the "Also caught" line when it applies.
- **Still open**, one numbered block, only when something is: every unanswered spelling read-back, possible duplicate and conflict between sources, each as a short question the operator can answer by its number. An item left unanswered at confirm is kept as given; a conflict keeps both readings, marked open in `about-us.md`.
- **What's still needed**, at most three gaps, "not given", each with one plain line on what it costs, derived from the condition it feeds and its rank in `operating-rules.md` §10.3, the ones that lower the first digest's quality first. A competitor count below the floor is not listed here: it shows only in step 5. A count that is met is never shown as missing.
- **Next:** A. Confirm *(suggested)* · B. Correct a line · C. Fill the gaps first. C reopens the questions on what is still needed, in the order step 3 sets, each asked once, then this recap shows again with only the changed lines. Shown only when something is still needed.
- A reply that adds material is read through Steps 1.2 to 1.4, and the recap shows again with only the changed lines. A reply that only answers Still open items is applied, and the next message shows the changed lines with the confirm, nothing else. A reply that is a bare list of names is read back with the places it could go (direct, to sort), none suggested. A name added or made direct at the recap gets its website check (Step 1.5) in that same message when it could be mistaken for another.
- On confirm, the four documents are written (Phase 1 output) and handed over as the Phase 1 output section sets, before the next step.

**5. ▶️ Ready for your first digest.** The offer, and the fork that closes the snapshot: two choices, never more. The first digest can always run. When the setup test is not met, the run is labelled low quality, and nothing guarantees it meets the conditions the test checks.
- When the distance is zero: "Your first digest can run now. It takes about 10 minutes, and you can leave this window.", then what it covers (the direct competitors in full, the others when something happens, the topics over the last 12 months, since it is the first), and "Sources we check fill as each competitor's profile is set up."
- When the distance is not zero: "Your first digest can run now, at low quality: it has 6 competitors, 2 of them direct, where at least 8 are needed, so it can miss signals that matter and we can't guarantee what it finds.", naming every condition not met, the same conditions the digest's How you can improve quality today table will list (`operating-rules.md` §10.1). Then the fastest fix, one line, for the condition furthest from met, furthest meaning the largest share still missing ("One more place where a competitor could cost you deals brings it closer to full quality.").
- One short block on what comes next, so the operator knows what they will receive and decide: "You'll get a short list of the signals we found. You pick the three that matter most, we write the edition around them, and you share it with your team."
- When the data folder is not built yet, one more line says the digest runs once the folder is set, which comes first, with one italic line saying what it is: *the folder in your Claude project where the system keeps your competitor history.*
- Then up to three thin spots, those in the distance first, then the rows still graded 🟡 or ⭕, then the optional rows, each in one line naming what filling it adds, never as a deficit. Skipped rows are named here too: this is the one place a skipped gap is offered again, because the operator is choosing.
- **Next**, distance zero: A. Run your first digest now *(suggested)* · B. Fill the thin spots first. Distance not zero: A. Fill the thin spots first *(suggested)* · B. Run it anyway, at low quality. When the data folder is not built, the run choice reads Set up and run my first digest, with ", at low quality" when the distance is not zero.
- The run choice goes to Phase 2 when the folder is not built, then the first digest. **Fill the thin spots first** reopens the questions on the thin spots in the order step 3 sets, optional rows included, each asked once, then the bonus message; when they end, this step shows again with its two choices.
- On a stop with nothing written (Step 1.5, the confirmation), the stop message carries the 🗺️ header.
- A reply that is neither choice but adds material, such as new names, reopens the questions on what it changes, then this step shows again. Never an apology, never a verdict.

### Phase 1 output

Four reference documents, `about-us.md`, `competitor-list.md`, `watch-list.md` and `voice.md`, written in the structure of the existing templates and populated entirely with this company's confirmed material, never with any other company's content as a default or placeholder. The voice profile lands in `voice.md`. On confirm, setup writes them into the data folder itself, then hands them over with this block, one line per file saying what it is:

> **Your four setup files are ready**
>
> - `about-us.md`: who you are, the lens every finding is read through.
> - `competitor-list.md`: who we watch, and which are direct.
> - `watch-list.md`: the topics we follow for you.
> - `voice.md`: how you speak, so the digests sound like you.
>
> They are saved in your Claude project, in the folder `competitive-intelligence/`. To change one later, tell me what to change: I show you the new lines and save them once you confirm.

`language-guidelines.md` is system craft and is never written by setup; when the voice is thin, output still follows it in full.

The family verdicts from Step 1.3, the skips from Step 1.5, and each line's source are kept for the guided snapshot (Step 1.7).

**Point them at the ownership rule in `docs/design-principles.md`.** Positioning belongs to About Us, company voice to Voice, craft to Language Guidelines. A copy in two files is how the two versions start.

### Sufficiency check at the end of setup

Run the setup check from `operating-rules.md` §10 against the four documents, About Us, Competitor List, Watch List and Voice: the Search setup tests and the input map, inputs only. The snapshot carries the result to the operator: the closing recap shows the distance to the first digest and states the inputs that fail or are missing with what they cost, and the first-digest step always offers the run, labelled low quality when the distance is not zero. A skip is never silent. The Evidence Registry is empty on a fresh setup and is disclosed as a known thin input, not a blocker: it fills run by run as profiles are set up.

### Gotchas, Phase 1

- Extraction reads, it does not guess. A line that no source supports persists in every later run, so it is never written.
- No commentary during intake. A verdict shown early spends the one reward moment and turns an upload into a test.
- The operator never sees the family list or the reference files. Documents are named by what they get the operator, as the opening lists them.
- Copying another company's competitors, watch list or voice into a new workspace is the failure this phase exists to prevent.
- No search result reaches the competitor list. A suggestion the operator does not know is noise on the one list that has to be trusted; finding new competitors is a separate suggestion feature, never part of setup. Looking up the website of a name the operator gave is not that, and is allowed.
- One focus per message. A message that asks two things gets one of them unanswered.
- Method names never reach the screen. The plain-words table in Step 1.7 is the vocabulary of every setup message.
- A message that ends mid-sentence, as dictated input often does, gets one line inviting the rest, and the flow carries on with what arrived.
- A question about the method itself, such as what counts as a competitor, gets a one-line answer in plain words before the step continues.
- A fetch tool that returns summaries instead of the page text weakens the voice read. Say so once in the mirror's source line and, when the voice is Thin, ask for a pasted passage or an attached file as the first question after the mirror.
- Phase 1 does not run again once these documents exist.

---

## PHASE 2, architecture

*Structure only, never content.*

**Is:** Part A builds the data folder, `competitive-intelligence/` in the operator's Claude project, blank, in the layout `docs/data-contract.md` defines. Part B, only when Notion is a read layer or a backend for some object, checks for the Notion items and creates whichever are missing, blank. Records the folder and any titles in `configuration.md` once the operator confirms.

**Isn't:** content. This phase never adds a competitor, a digest, an evidence source, or any row of real data.

**Safe to re-run.** Every check looks for what already exists before proposing to create anything.

**Writes `configuration.md` only after the operator confirms**, showing the changed lines (`operating-rules.md` §11).

### Before this phase

Read `configuration.md`, plus the shape references: `docs/data-contract.md`, `competitor-profile-template.md`, `evidence-registry.md`, `skills-index.md`.

### Part A, the data folder

*The data folder lives in the operator's Claude project, so scheduled runs reach it with the computer off and the operator reads it from any device.*

1. **Check you are in a project.** Step 0 already checked it; check again when Phase 2 runs on its own, with the same stop message.
2. **Check before touching.** List what the project already holds under `competitive-intelligence/`. If parts of the layout exist, report them and check every CSV header against the contract; a header that does not match is reported as misshaped, with the missing field names, and left for the operator to fix, never rewritten. On screen, in plain words: "This tracker file is set up differently from what the system expects. Missing columns: ..." If two items share one path, stop and ask which one to keep (`operating-rules.md` §11). Never edit, move or delete anything else in the project; only add what is missing. If nothing is missing, say so, skip the plan and go to step 5.
3. **Show the plan, wait for yes.** One short list of what is missing: `profiles/`, `outputs/weekly/`, `outputs/flash/`, `outputs/monthly/`, `outputs/missions/`, `outputs/slack/`, and `evidence-registry.csv`, `employee-list.csv`, `digest-impact.csv`, `digest-actions.csv`, `read-layer-addresses.csv`, `topic-log.csv`, each with a header row holding that collection's fields exactly as `docs/data-contract.md` names them, in that order, and `configuration.md` from the template when it is missing, with its System repository line filled from the plugin's `repository` field. On screen the plan is grouped in plain words, never as a raw list of paths: one line for the competitor history (profiles), one for past editions (outputs), one for the trackers the system keeps (the CSV files), one for your settings, then the paths in italic under a Read more link to `docs/data-contract.md`. Create nothing before the operator confirms.
4. **Create, then read back.** Write each missing file with the project's write tool, at its path under `competitive-intelligence/`. A folder exists once a file is in it, so each empty folder gets a one-line `README.md` saying what it holds. Never ask the operator to upload a data file: an uploaded file cannot be replaced, so the system could not keep it up to date. Read every file back and check every CSV header against the contract.
5. **Record and confirm.** Show the Data folder line and the Status line for `configuration.md`, and write them once the operator confirms. Then say, in one line, that scheduled runs created in this project reach the data with the computer off.
6. **Updates, one line.** Close with this line, as it is, and ask nothing: "When a new version is out, your next run will tell you and show you how to get it." (`operating-rules.md` §12).

**When it cannot proceed, stop and name the fix.** Not in a project: the step 1 message. A write that fails: say which file, read back what is there, and never retry blind, since a retry can land the same write twice. When Part A stops, Part B does not run.

### Part B, the read layer and any Notion backend

Run only when `configuration.md` declares Notion as a read layer, or as the backend for any object. Otherwise say in one line that Part B was skipped and why. The read layer is usually still empty at setup: it is chosen the first time the operator shares an edition (`operating-rules.md` §11, Choosing a read layer), and Part B runs then if the choice is Notion. Claude Doc and Claude Artifact need nothing built; a file read layer needs only its shared folder to exist, checked at that point.

**Build only what Notion is used for.** As a read layer, Notion needs the home page, where outputs are published, and the Competitor Profiles database, where each profile is rendered as a page. Items 3 to 6 below are built only for an object whose Data table row names `notion` as its backend: a collection kept in files is never duplicated in Notion.

**On a fresh setup,** `configuration.md` holds example titles only. Propose the example as the title, and ask the operator to confirm or rename it before searching or creating.

#### The six Notion items, checked one at a time

For each: search Notion for the title given in `configuration.md`. If found, confirm it matches the expected type and move on. Do not touch it, do not migrate or merge anything into it, even if an old or oddly-named version exists alongside. If not found, show the proposed shape and wait for confirmation before creating.

**1. Competitive Intelligence home page**
Type: page. Shape if creating: a hub page with a short description and placeholder links to the four items below.

**2. Competitor Profiles**
Type: database. Propose these properties, wait for confirmation:
Name (title) · Category (text) · Website (URL) · LinkedIn (URL) · AI-native (select: Yes, No) · Group (select, labels and colours per `templates/read-layer-adapters.md`, Profile fields) · Group rationale (text) · Talk/Implement (select) · Latest signal on (date) · Latest signal (text) · Latest signal graded (select: 🗣️ Talk, 🔧 Implement) · Threat score (select, labels and colours per the same row) · Last updated (date) · Evidence sources (text) · Tracked Employees (relation to Competitor Employee List)

Then create its two views, Threats as the default and By group, per `templates/read-layer-adapters.md`, Profiles hub.

Zero rows on creation. The tables inside each row, What they claim, What they actually do, Signal history, are page content written per-row by Competitor Profile Setup and the Monthly Reality Check. Do not model them as properties.

**3. Competitor Employee List**
Type: database. Shape: Name (title) · Company (relation to Competitor Profiles) · Role (text) · Seniority score (select: 1-3) · LinkedIn activity score (select: 1-3) · Combined score (formula or number) · LinkedIn URL (URL) · Last reviewed (date). Zero rows.

**4. Digest Impact Tracker**
Type: database. Shape: Digest (title) · Date posted (text, kept as written) · Channel (text) · Link to digest (URL) · Slack message link (URL) · Total reactions (number) · Reactions 24h (number) · Reactions 1 week (number) · Emoji breakdown (text) · Reactors (text) · Thread replies (number) · Total page comments (number) · Page comments 24h (number) · Page comments 1 week (number) · Commenters (text) · Read-layer views 24h (number) · Read-layer views 1 week (number) · Measurement status (select: Awaiting 24h, Awaiting 1 week, Complete, No Slack link) · Actions (relation to Digest Actions), plus the remaining fields `docs/data-contract.md` lists for this collection, as numbers, dates or text. Zero rows.

*Channel is not optional. Channel choice is editorial and varies by edition, so engagement cannot be read without knowing where a post actually went.*

*Measurement status drives the sweep and is not decoration. Awaiting 24h is set when a row is created. No Slack link is a designed failure path, not an error state.*

*Reactors and Commenters hold names as text. They exist so a segment read is possible by eye without the system holding a segment table, which would be one company's org chart living inside a forkable system.*

*Only two fields cannot be filled by API: the two read-layer view counts, which no read layer gives a run, Notion included. Everything else, including page comments and commenters, is machine-readable. Do not describe the whole tracker as manual.*

**5. Digest Actions**
Type: database. Shape: Action (title) · Type (select: Commitment, Request, Question, Correction) · Surface (select: Notion page comment, Slack thread, Slack DM, Meeting) · Section (text) · Person (person) · Raised (date) · Link (URL) · Status (select: Open, In progress, Landed, Dropped) · Outcome (text) · Digest (relation to Digest Impact Tracker). Zero rows.

*This is the database that answers what the digest caused, which engagement counts cannot. It was missing from this skill until September 8, 2026, so a fork would have inherited a measurement layer that could count attention and never record a consequence.*

*Status and Outcome are human entry only, by design. No automation can know whether the work happened, and no future session should infer either from activity elsewhere.*

*Section anchors an action to a block of the digest. It is the field that answers whether the digest is getting better, rather than whether it is being read.*

*Surface includes Slack DM and Meeting deliberately. That is where the response usually happens, and neither is machine-readable, so rows are added by hand. An empty table is a finding about the habit, not about the digest.*

**6. Evidence Registry**
Type: database. Shape: Source (title) · Company (relation to Competitor Profiles) · Source type (select: Help centre, G2, Capterra, TrustRadius, Gartner Peer Insights, Careers/Job board, Press/Newsroom, LinkedIn, Product pages, Pricing page, Positioning descriptor, Review-site category, Public company register, Analyst coverage, Partner-facing surface) · **Source URL** (URL) · Priority (select: Critical, High, Medium) · Check frequency (select: Weekly, Monthly, Quarterly) · Last checked (date) · Notes (text). Zero rows.

*The URL field is named **Source URL**, not URL. Notion treats a property literally named URL as reserved and requires a prefix on every write. This is a known defect; do not recreate it.*

If an old page or database with a similar name already exists: leave it exactly as it is. Create the new one alongside and flag the old item's existence in your output, but do nothing to it.

#### Confirmation flow, per item

1. Show the proposed type and full field list.
2. Wait for explicit confirmation. Never create on an assumption, even when the shape is copied from a template file.
3. On confirmation, create it blank.
4. Report its title and type so the human can record it in `configuration.md`.
5. Move to the next item. Do not batch-confirm all six unless explicitly asked.

### Phase 2 output

A short status table: the data folder and each item, found or created, type, any old or stray item flagged for awareness but left untouched. Then record each Notion item's exact title in `configuration.md`, once the operator confirms the lines shown. The skills find each resource by that title, so an unrecorded or mistyped title makes the resource unfindable at runtime.

### Gotchas, Phase 2

- An existing file, page or database is never touched, read into, merged or archived, even one that looks like an old version of what this phase builds.
- The data folder is always `competitive-intelligence/` in the operator's Claude project. Never write anywhere else in the project.
- Each item is confirmed before it is created, including on a re-run.
- No content or row is added in this phase, and `configuration.md` changes only after the operator confirms.

---

## What this skill never does, either phase

Does not run on a schedule. Does not guess at content to save time. Does not touch existing files or Notion items it was not asked to build. Does not write competitor data, digest content, or any row-level information. That boundary is what keeps this skill safe to re-run.
---

*v27*
