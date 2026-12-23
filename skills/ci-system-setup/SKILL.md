---
name: ci-system-setup
description: "Setup skill, two phases. Phase 1, content: welcomes the operator, lists the documents to drop by priority, extracts and maps them, reads the company's voice, asks only for what is still missing (a guided path when there are no files), plays it back one focus per message (how we read you, the questions still open, a closing recap, the first digest offer), then writes About Us, Competitor List, Watch List and Voice once the operator confirms the recap. Runs only for a new setup, skipped when these already exist. Phase 2, architecture: builds the data folder in the operator's Claude project without a question, adding only the missing parts, blank, and says one line when it is ready; then, only if Notion is a read layer or backend, builds the Notion home page and Competitor Profiles database with no question, and shows each missing Notion backend item and creates it once the operator says yes to that item. Never adds competitor data or digest content. Trigger phrases: 'set up competitive intelligence system', 'build notion workspace', 'run workspace init'. Phase 1 runs once per company; Phase 2 is safe to re-run any time."
---

# Competitive Intelligence System Setup

*Where files are: the method files (`rules/`, `templates/`, `docs/`) ship with the plugin, two folders above this skill's folder. The operator's files (`configuration.md`, the content documents, profiles, trackers and outputs) are in the data folder, `competitive-intelligence/` in the Claude project (`operating-rules.md` §11).*

*Two distinct jobs in one skill: getting the content right (who you are, competitors, watch list, voice) and getting the structure right (the data folder everything else reads and writes to, and the read layer where readers go). A brand new fork usually needs both, in order. An already-populated workspace only needs the second.*

## Route first

- The phase is chosen at Step 0, and the choice is stated in the first line. On a fresh setup, the welcome (Step 1.1) is that first line: it states that setup starts, and no separate phase line comes before it.
- If the earlier conversation is gone during Phase 1, start again from the opening (Step 1.1). Re-read any files still attached. Do not resume from remembered answers.
- If Phase 2 was interrupted, check what already exists before creating anything. The data folder only gains what is missing, with no question. In Part B, the Notion home page and Competitor Profiles database are built with no question when missing; each Notion backend item still missing is confirmed again, items 3 to 6.

## Status

**Mode:** Phase 1 runs once, only when needed. Phase 2 runs once per new data folder or read layer, and is safe to re-run any time after that.
**Human gate:** Phase 1 reads before it asks, and nothing it read is written until the operator says yes at the closing recap. Phase 2 builds the data folder without a question, since it only adds blank parts and never changes what exists. Part B builds the Notion home page and Competitor Profiles database with no question, since the operator already chose Notion and both start empty. It shows and confirms each Notion backend item (items 3 to 6) before creating it, even on a re-run, because a backend item sits outside the data folder.

---

## Step 0, decide which phase to run

First check that this conversation is inside a Claude project, since both phases save to the data folder there. If it is not, stop before asking anything and say: "Setup needs a Claude project to keep your data. Open Projects, create one, start a conversation in it, then say continue setup."

Then, before asking anything, check whether `about-us.md`, `competitor-list.md` and `watch-list.md` already exist in the data folder with real, specific content, not placeholders.

**If they exist with real content** (an existing company's case): skip Phase 1 entirely, say so plainly, and go directly to Phase 2.

**If they do not exist, or are template shells:** run Phase 1 first, then Phase 2 once Phase 1's output is confirmed.

Never run Phase 1 "just in case." Asking someone to re-answer who their company is when that document already exists and is correct is exactly the friction this check avoids.

---

## PHASE 1, content

*Only runs per Step 0. Gather what exists before asking anyone to write: attach, map, fill. The operator's job is to hand over what they have and correct what was read, never to author documents from scratch.*

### Step 1.1, the opening

One message: what setup gets the operator, then the documents that make it fast, most useful first, in one line. Name each document as the operator knows it, never by the input families, the reference files or their sections.

The wording, adapted only to fix a fact:

> **👋 Let's set up your weekly competitor watch**
>
> Drop what you already have, most useful first: your website, lost deals, a strategy note, your competitor list or battlecards, your brand guidelines.
>
> Any file or link works. About 10 minutes with files, 25 with questions.
>
> **Next:** A. I'll send files · B. Answer questions instead
>
> *No answer: setup waits for you.*

The welcome is the first line of the conversation; it never names the reference files. Its header carries the point, setting up the weekly watch, and it stays under 80 words, options and silence line included: nothing on the method or its mechanics and no Read more link, since the first digest shows the rest by itself. The documents sit on one line, in that order, so the message keeps two lines before its options (`language-guidelines.md` M16); the label "I'll send files" says what the operator does next. It shows no option panel: the operator reads it, then types or drops files.

**One voice.** Every setup message speaks as we, never I: "we read", "tell us", never "tell me" or "I'll ask".

**Help scales with demonstrated need.** The list is all the help the opening carries. Give where-to-find guidance for a document only when the operator asks about it. Full guidance belongs to the guided path (Step 1.6).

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

**What counts as material.** Only what the operator's company wrote. In an attachment that carries an earlier assistant's output, such as a pasted chat, only the human lines are material; restatements and claims of what was done are ignored. One exception: a list the operator hands over counts as the operator's word as given, whoever compiled it, such as a competitor list built with search or a review site's alternatives page. Its names go straight onto the running list the competitor step shows, where the operator corrects any that is off; they are not read back for a yes first. A competitor name found only in the operator's own published copy, such as a blog post, is different: the operator did not hand it over, so it is offered under "We also found these. Add any?", and only the names the operator picks join the running list. A list pasted twice is read once, silently. Where part of a file is unreadable, such as garbled characters, that part is not read and the readable words around it still are.

**A dense answer is mapped like an attachment.** When one reply fills several families at once (a website, links, competitors and a description), every family it fills skips its question.

**Only what was read.** A gap stays a gap. Nothing is inferred from the company's category, from another company, or from general knowledge, and nothing is filled to make a document look complete. Where two sources disagree, keep both and mark the conflict for the open items message before the closing recap (Step 1.7, step 3). Do not resolve it silently.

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

**Qualification is silent during intake.** No verdict, praise or warning is shown while the operator is attaching or answering. The verdicts stay internal: they choose what the first digest offer names (Step 1.7, step 5), and they never show as grades.

### Step 1.4, the voice read

From the same material, read how the company talks into a voice profile. Use customer-facing material only. The best input is marketing or communication guidelines, which state the voice outright; next is an existing corpus of published copy: website, deck slides, one-pagers, brochures, posts, newsletters. Internal notes and strategy memos describe the company, they are not its voice. Text marked for external use counts wherever it is held, including inside an internal document.

The profile, labelled **Your voice, as we read it**:
- **Register:** two or three "this but not that" pairs, plus the position on the four tone dimensions: formal or casual, serious or funny, respectful or irreverent, matter-of-fact or enthusiastic. A register the operator states outright ("plain English") is recorded here with its source, and does not stand in for the reading.
- **Words:** what they say, and what they never say. Recurring words observed in their copy count as what they say; a never-say rule comes only from a rule the company states, since absence from copy proves nothing. Every "say X, never say Y" rule the company has belongs here, with its source, even when it looks like craft and even when the material files it under positioning. Company rules on how copy is built, such as a signal that a person decides wherever AI is mentioned, belong here too. `voice.md` is the only home for word rules, with two exceptions: the category name and the words the company uses to describe its own AI stay in About Us, because they are the position itself; and a rule Language Guidelines already states is not copied, since craft already applies. Words may be a short list; the setup summary shows the most distinctive few.
- **Close to your words:** one sentence taken from their material, keeping their own key words and order, labelled as close to their words rather than quoted, so it never needs to be exact and is never presented as a quote. Never written for them: a sentence that cannot be traced to a passage of their material is left out.
- **About competitors:** how their material talks about competitors: named or unnamed, and in what tone. Kept for later output use and not shown in the three-line snapshot block. If the material never mentions competitors, write "not seen".
- **Also caught:** enrichment, filled only when the material shows it, each line with its source: audience shifts (whether the tone changes by reader); formatting habits (heading case, numbers, percent style, spelling variant); claim discipline (how claims are backed, such as figures with attribution or third-party quotes); signature phrases that recur; how they name people (customers, clients, members, "your team"); do and don't pairs, only where their guidelines state them; languages and locales they publish in. Never asked, never graded, never counted toward the Voice verdict, and left out silently when nothing shows. A conflict inside these items, such as mixed spelling, is recorded in `voice.md` and never raised at confirmation.

Store the profile in `voice.md`, in the template's structure, with each line's source. It is a company layer on top of `language-guidelines.md` and never edits it: Language Guidelines keeps structure and craft for every company, `voice.md` only tunes register and words. About Us, Positioning vocabulary keeps only the terms that carry the position: how the category is named and how the company describes its own AI. When the Voice family is Thin or Missing, leave the lines that the material cannot support empty, never derive a voice from the company description, and ask once as below.

**The voice ask, once.** When the Voice family is Thin or Missing after mapping, in either path, ask one skippable question, placed as Step 1.7 step 3 sets it, naming the best input first, worded in Step 1.7 (The questions, worded). A link that is given is read like an attachment; when it too comes back as summaries only, ask once more, in one line, for a pasted passage. Never ask the operator to describe their own voice, and never count typed answers to other questions as customer-facing prose.

### Step 1.5, fill the gaps

Ask only for what the minimum valuable set still lacks after mapping. Never ask for anything the material already answered, and never ask the operator to restate a document. These questions are asked inside the guided snapshot (Step 1.7): item 1 before the mirror when the material lacks it, items 2 to 5 as its questions (step 3).

**Never ask twice.** Keep a running record of every item answered, including an answer given early, out of order, inside an answer to another question, or in a correction. Before any question, check the record: an item already answered is never asked again; it shows in the closing recap like everything else. A skipped item is not asked again either, the first digest offer included (Step 1.7, step 5): its cost was shown under its question, before the choice, and it is not repeated before the recap.

The minimum valuable set (Step 1.7 sets the order in which it is asked):
1. Company name, plus a website or two lines on what it does. This feeds the mirror. Two lines given instead of a website are the answer: the website is not asked again, and the mirror reads from the two lines. A website the operator names later, in any reply, is read like an attachment, and the improvement list after the first digest offers it.
2. The category, and one thing the company is not. Together they let a competitor signal be read as coming toward the company or moving away. A valid answer is a scope boundary: a product, a buyer, a market or a business model the company does not serve. Only an explicit statement of what the company is not or does not do fills this item with no question, such as "we are not an agency" or "we don't sell to banks"; the mirror's **You are not** line then shows it in the operator's words. A "no ..." phrase about the company's own offer, such as "no equity" or "no fees", is a selling point, never a boundary: it is kept with what the company wins on, and the question is asked. Contrast lines about the work ("a system, not a project") and credibility claims ("not a newcomer") do not answer it; they are kept as positioning, and the question is asked once more with an example of a boundary. A date or figure in an answer that conflicts with the material is raised as a conflict question (Step 1.2).
3. At least 8 competitors, with no upper limit, at least 3 of them direct, with a confirmed website for each direct name that is ambiguous. Run as the competitor step below.
4. At least 3 watch topics, each with why it matters. Why it matters is asked inside the topics question itself, in the same reply as the topics, never as a later question. What we look for and what we leave out are proposed by setup and written to the watch list file (the topics step, Step 1.7).
5. At least 3 theme watches, as `analysis-rules.md` §3 defines them. Asked in plain words: "Where could a competitor cost you the most deals? Finish the sentence: if a competitor got better at ..., we would lose deals or ground." One answer per line, worded as in Step 1.7 (The questions, worded). Answers are kept as written: never rewritten, never offered back as proposed wordings. Only an answer that is unclear gets one open question on the spot: "Can you tell us more about this one?" An answer is unclear when it cannot be told what a competitor could cost them, which includes an answer that names only a company, an event or a feature (`analysis-rules.md` §3); the operator's reply to the open question is kept as written, and an answer still not passing §3 is kept and graded Thin, never rewritten. With fewer than 3, no follow-up asks for more: the first digest offer names it when it is the thing that matters most (Step 1.7, step 5), unless the operator skipped the question, since a skip is never asked again. Once 3 are given, ask "Anything else?" one time, skippable, and never again; not at all after a clarification on the same step, or after the operator moved on.

**Bonus, never required.** Buyer roles and their frictions, ICP segments and product direction sharpen scoring but are not part of the minimum set. They never lower a grade and are never shown as a gap. Once the minimum set is met, or when the operator chooses to fill thin spots, one message offers them together as optional ("Want to sharpen it? Tell us who buys and what blocks them."), skippable in one word.

**The competitor step.** A competitor is whatever the operator's buyers weigh against them, and only the operator's evidence or call makes one (`analysis-rules.md` §1.1). Every name on the list comes from the operator; search never adds one, it can only propose. A company found while reading or gathering that is not in the operator's material is offered under "We also found these. Add any?" only when it passes same buyer and same job, each with a source, the operator's own copy included (the radar bar, `analysis-rules.md` §1.2). At most five names are proposed in all, those found in the operator's own copy included and shown first. None joins the list or counts toward the 8 unless the operator picks it. Competitor is the umbrella word: every name the operator gives is a competitor and counts toward the 8, whatever group it ends up in, alternatives buyers already use included. Setup asks one sorting question only, finding which are direct: the real threats. A group the operator gives for a name, in a file or an answer, is kept as given when it matches a group of the method (adjacent, partner or influencer, emerging or niche, an alternative buyers already use, in the operator's words or close to them) and is never asked again. Only a name given with no group, or with a group that matches none, is kept as "to sort after your first digest", which the weekly digest offers after the first digest (`weekly-digest`, Phase 3, Names to sort). A group the operator typed that matches none, such as "Platforms", is never asked about: its names go to sort, and the closing recap names them once, as names to sort after the first digest (Step 1.7, step 4). A name written with a qualifier in brackets, such as "Shopform (owned by Example Group)", is one competitor, Shopform: the bracket is kept as a note on its line in `competitor-list.md`, and never adds a name or a group. The step has two short questions, each skippable, asked only for what the material did not already answer:

1. **Who do your buyers compare you with?** Names are enough: at least 8, and every name beyond is kept. One line under the question, the step's only nudge, worded once, in the table of Step 1.7 (The questions, worded): it points to where the names are, the sales lead and the lost deals, rather than memory. Asked once. When the answer leaves fewer than 8, or fewer than 3 direct, the gap is never asked again: the first digest offer names it when it is the one thing that matters most (Step 1.7, step 5), and never when the operator skipped the question.
2. **Which of these are direct competitors, the real threats?** A pick of the full list, by number. One line under the question, the one line allowed before the list, worded in the table of Step 1.7: it says direct competitors are read in full every week, the others when something happens. That line shows only with this question. When the operator named the direct ones early, this question is not asked (never ask twice), and the line is not shown in any other message. A name is direct on a qualifying loss or an active evaluation (`analysis-rules.md` §1.3: a loss inside the recency window and on the category or a nearby product area listed in `configuration.md` Settings, or a prospect demonstrably weighing them against the operator), or on the operator's own call, recorded as such with no deal asked for. Anything can be direct on the operator's call, including a tool or a default. A tick with no deal or occasion behind it, a single mention, or only a loss outside the recency window is recorded with the operator's call as its route, the loss kept on the entry. A name placed direct in the operator's own file with no deal or occasion behind it is kept direct on the operator's call, read from that file, with no question: it shows in the closing recap's direct line, where a correction moves it. A skip at the pick keeps a name to sort, never direct. The deal or the occasion is never asked for; never a group number either.

Setup never asks which names are tools or defaults buyers use instead. A name the operator volunteers as one is recorded as an alternative buyers already use, still counted toward the 8 and never scored as a threat by the system. A score the operator sets is kept.

**Every count names both numbers.** Wherever the competitor count shows, it names the direct ones too, "9 competitors, 2 of them direct", so a request reads as about directness, not volume. The closing recap's count line gives the same count split by group, with no nested list: "**9 competitors in all:** 2 direct, 3 adjacent, 4 to sort after your first digest (...)" (Step 1.7, step 4).

**Check spellings, only when needed.** After an answer that names companies, a line just above the next-step block of the next message appears only when a name looks misheard or sits close to a name already on the list: "Check the spelling: Acme Analytcs, or Acme Analytics?" Two names that are plainly different companies are never asked about as duplicates, and names that look right are never read back. The flagged name gets a proposed spelling or a "same as X?"; the operator confirms or corrects it in the same reply as the message's own answer. A read-back left unanswered keeps the names as given, and the open spelling or duplicate is asked once more in the open items message before the closing recap (Step 1.7, step 3). A proposed spelling resolves a name the operator gave; it never adds one.

**Websites are found, not asked for.** For each direct name that could be mistaken for another, look up the candidate website for the name the operator gave and ask "Is this the one? Name: domain", as a yes or no per name. Looking up the identifier of an operator-given name is allowed; it never adds a name. When the operator wrote the name with its owner in brackets, such as "Shopform (Example Group)", and no site of the name's own is found, look up the owner's site and propose it on that line, naming the competitor with its owner: "3. Shopform, part of Example Group: examplegroup.example". The same words, "[Name], part of [Owner]", name it in the closing recap and on the first digest's pick sheet, so the operator reads one name for it throughout. When no candidate is found at all, the name's line asks for the website once: "3. Shopform: none found. Type its website, or skip." All the checks go in one message, which counts as one question. A name whose spelling is still open is checked under the spelling the operator confirms, or both spellings are put in its line. Each name is its own numbered line; a single "yes" to several lines is read as yes to every line that proposed a website, and a skip for a line that asked for one. Like every question, it offers a skip, "Skip, keep them without websites", which keeps the names with no website; what that costs sits on the line under the question. A direct name that is not ambiguous needs no website, and neither does a plainly well-known product (a spreadsheet tool, for example); the recap shows a website only where one was checked.

**The four checks run in the background, on every name the operator gave** (`analysis-rules.md` §1.2). They never add a name and never move a direct competitor down. A direct name with a low score keeps its note in `competitor-list.md`, as §1.2 sets it, and the closing recap does not show it. They are never asked in setup (decided 2026-12-08: fewer asks before the first digest). Their result is kept as a short note on the name's To sort line in `competitor-list.md`, and travels with the name to the sorting message after the first digest (`weekly-digest`, Phase 3, Names to sort): a name to sort that passes all four carries "Looks close to you" on its line, and a name §1.2 flags as looking off carries "Looks far from what you do". The operator's placement there is the answer.

**Below 8, or below 3 direct.** What is missing shows only in the first digest offer (Step 1.7, step 5), and only when it is the one thing that matters most and the operator did not skip the question, as its title ("One more direct competitor before your first digest"). It is never asked again inside the questions, and the closing recap shows only the names and the count. Never fill the gap from search. Setup proposes at most five companies found while reading or gathering, under the radar bar (the competitor step above), and none joins the list without the operator's yes; suggesting companies from an open market search is a separate feature, never part of setup. The distance is a quality label, never a gate: the first digest can always run (Step 1.7, step 5).

**One short question at a time.** Each question is one line, and every question can be skipped. What skipping costs is said on the line under the question, before the choice, and the skip option names what it does (Step 1.7, The questions, worded). A skip is recorded against its family and the flow moves on, with no comment. The cost line under the question is where the skip shows with its cost, as `operating-rules.md` §10.4 sets it: a skip is never shown without its cost. It is not named again before the recap, since the operator read its cost seconds earlier, and comes back in the improvement list after the first digest. Nudge, never block.

**Correct, never rewrite.** What was read is played back with its source, in the mirror and the questions, and the operator corrects only a line that is off: a line left alone stands, with no yes asked for it. The voice profile shows in the mirror as its three lines, plus one summary line when anything was caught ("Also caught: 3 things about how you write, kept in your voice file"); About competitors and the caught items themselves stay internal. A skipped item is never listed at the recap: it shows once, with its cost, under its own question, never in the first digest offer (Step 1.7, step 5), and again in the improvement list after the first digest. No verdict is shown. The one confirmation of setup is the snapshot's closing recap (Step 1.7, step 4).

**The closing recap is the one step that cannot be skipped.** Nothing is written to a document before the operator confirms it there. If the operator skips or does not answer, ask once more in one line; if there is still no answer, stop Phase 1 with nothing written, in one message, and say that replying "confirm" picks it up from here.

### Step 1.6, the no-files guided path

Runs when the operator says they have nothing to attach, or replies to the opening with only a name.

**Full guidance lives here, offered once, only when it helps.** When the operator replied with only a name, one short message, headed "**🔑 Where your documents usually live**", lists where each document usually lives: the website's about and product pages; the sales drive for the pitch deck or one-pager; the CRM's closed-lost reasons, or the sales lead, for competitors; the marketing drive for marketing or communication guidelines. It ends on "Or answer a few short questions and we start from there." When the operator chose questions, they already said nothing is to hand: no guidance message is sent, and set item 1 is the first message.

Then ask what is still missing of set item 1 from Step 1.5, the company name and website, one short question at a time, each skippable, worded as in Step 1.7 (The questions, worded): a website that can be fetched is read through Steps 1.2 to 1.4 like an attachment, and every family it answers is not asked again. A website that cannot be opened is said in one plain line, as a fact and not a verdict, followed by the other half of set item 1: two lines on what the company does. The rest of the minimum valuable set, and the voice ask, are asked inside the guided snapshot (Step 1.7), as on every path.

Collect only the minimum valuable set. Everything else is left for the snapshot to name by what it would get the operator.

### Step 1.7, the guided snapshot

*The reward for setting up, delivered as a guided sequence: one focus per message, so nothing the operator has to answer is buried. A single end-of-setup summary was tried first and was too dense: its reply ask was missed. The sequence also carries the gap filling of Step 1.5 and the one confirmation, so the operator meets one flow, not a questionnaire followed by a report.*

**Every message has the same shape.** A header in bold, with its symbol, never dropped, that carries the point: the question, the result or what is needed, with its subject and verb. The symbol comes from the emoji list in `language-guidelines.md`, with its listed meaning: 👋 for the welcome, 🗺️ for what setup plays back (the mirror, the topics as kept, the closing recap and a stop with nothing written), 🔑 for every setup question, the guided path and the open items message included, 💾 for the files handover, ▶️ for the first digest offer, 🏗️ for the line that says the data folder is ready. Then at most one line under the header, a short list when the message has one, and the next-step block when it asks something; the mirror and the closing recap keep the lines their steps give them. Detail stays in the files. Sentences are short, one idea per paragraph, never a long block; a list the operator reads or answers from is a bulleted or numbered list, never options run together in a sentence. Labels are bold everywhere, never italic. A field with nothing in it shows its text in italic, *not in what you gave us*, so an empty line never looks filled.

**A next-step block only when the message asks something.** A message with nothing to decide, such as the mirror, the topics as kept or the files handover, carries no next-step block: it says what was done and the flow goes on. A message that asks something ends on its next-step block when it has a choice to offer, set apart from the content, the choices written out, each with a bold letter on its own bullet line, then one line on what silence does:

> **Next**
> - **A.** I'll send files
> - **B.** Answer questions instead

In this skill, next-step blocks are written on one line for brevity ("A. I'll send files · B. Answer questions instead"); on screen, each choice is its own bullet with its letter in bold.

**No choice is marked.** No choice carries "suggested", "recommended" or any other tag, and no label is set apart in bold. When nobody answers, setup takes a quiet default, never shown as a suggestion: the silence line says what happens, such as *No answer: nothing runs until you reply.*

**Confirm only where it counts.** Setup asks for a yes in two places only: the closing recap (step 4), before anything is written, and a Notion item in Phase 2, Part B, which writes outside the data folder. Everything else is played back, and a line left alone stands: the operator corrects what is wrong, never approves what is right.

**Letters for choices, numbers for items.** Choices in a next-step block carry letters (A, B, C); items in a list the operator picks from or corrects (names, topics, recap lines) carry numbers. A reply of one letter is that choice. At the closing recap, a bare number is read as the line to correct, never as the confirm. A one-letter confirm is never read back: the files handover says it is saved, in one line.

**Never pick an interpretation for the operator.** When a reply could be read more than one way, such as a bare list of names, the question that clarifies it lists the readings side by side, none marked.

**In a setup question, the pick comes first.** The lead sentence is the question, the options follow it, and any reminder of what was given comes after, in at most two lines. Messages with a fixed lead (the closing recap, the first digest offer) keep their lead and carry their pick in the next-step block. A message that asks the operator to choose always offers a skip, except the closing recap's confirm.

**A typed reply is the answer, never an option.** A question that asks for typed text, such as names or a website, offers no "Type ..." option: the line under the question says what to type, and the typed reply is the answer. Its next-step block holds the skip alone, labelled with what skipping does, such as "Skip, sort them later", and the cost of skipping sits on the line under the question, before the choice (`language-guidelines.md` M7). The website check works the same way: each line takes its own answer, and its skip option skips every line at once.

**A panel only to pick from a list.** When a message asks something, its written next-step block is the contract. A clickable option panel is added only when the operator picks items from a list of four or fewer, such as proposed topics, a topic's purpose or a short sorting question: no item is pre-ticked, since the operator's own list is theirs to pick, and typing stays open. A message to read, to type into or to confirm never shows a panel: the welcome, the mirror, the website check, a free-text question, the closing recap and the first digest offer. A list longer than four is written in full and numbered, with no panel, and the operator types the numbers. Where the surface cannot render a panel, the operator types the answer and the flow is the same. A panel never carries an option the written block does not.

**Plain words.** Every message says what the operator gets, then what to do. Method names never reach the screen. Every sentence keeps a subject and a verb. Text written at run time, such as a recap line, uses the words in the table below too: what the system finds is a signal, never a move, even when the operator's own files say move.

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

"Competitors" is the only word for companies on the list; never "players". Group numbers never reach the screen; the group names do. Where a competitor could cost you deals is the question's wording, never a count: the answers show as the operator wrote them, and a screen never reads "3 places".

**The sequence.**

**1. The opening.** Step 1.1. Steps 1.2 to 1.4 run silently on what comes back.

**2. 🗺️ This is how we read you.** The mirror, the operator's first editorial act. It has nothing to decide, so it carries no next-step block and asks for no yes.
- An italic line naming what it was read from, by the names the operator knows: the file names as given, "your website", "your answers". It reads *Read from [source], [source] and [source].*; past three sources, the rest fold into a count, such as *Read from pitch-deck.pdf, your website and 3 more files.* When the operator's answers are the only source, it reads *Read from your answers.* When the page reader returned summaries only, the same line says so: *Read from your website, as a summary only.*
- A bold lead sentence: what the company does, in its own words.
- Up to four lines, one each: **Your market**, **Why now** (what changed in the market that makes the offer needed now), **You win on**, **You are not**. A line the material does not answer is left out, and nothing is inferred to fill it: Why now is never asked in setup, so an empty one would only show a gap the operator cannot act on here, and an empty You are not is asked by the question right after the mirror. **You are not** is filled only from an explicit "we are not" or "we don't" statement (Step 1.5, item 2), never from a selling point such as "no equity".
- **Your voice, as we read it**, three lines: **The way you speak (tone)** (at most two "this, not that" pairs and the position on the tone dimensions), **Words** (up to three they say, up to two they never say), **Close to your words** (the sentence from Step 1.4, without quotation marks, or the line left out). On rich input this is the compression: everything else stays in `voice.md`. When nothing was read, the block is left out: the voice ask comes later in the questions.
- No closing line inviting a correction: the first question (step 3) follows straight after, in its own message, and only one thing is asked at a time. A line that is off is corrected at the closing recap, with Correct a line (step 4).
- A conflict kept in Step 1.2 is not raised here: it waits for the open items message (step 3).
- A line left alone stands. A correction the operator sends anyway, or a reply that adds material, is read through Steps 1.2 to 1.4, and the mirror shows again with only the changed lines.

**3. 🔑 The questions.** Straight after the mirror, one question per message, asking only for what the minimum valuable set still lacks (Step 1.5), at most once each, never an item already answered (Step 1.5, never ask twice). No grade, no table and no distance show while the operator is giving, and none shows later either: the first digest offer names the one thing that matters most, so the operator stays in the mood of handing over.
- **Order**, one fixed sequence, each step only when it is still missing: what you are not, when the mirror left it empty; the voice ask (Step 1.4), here only when the page reader returned summaries and Voice is Thin; the competitor step; where a competitor could cost you deals; the topics step, ending on the topics as kept; the voice ask, here in every other case where Voice is Thin or Missing; the bonus message, only when the minimum set is met or the operator chose to fill thin spots (Step 1.5); the open items message, always last. Nothing else claims the last place.
- Optional rows are never asked here; only the improvement list after the first digest and the bonus message offer them.
- An addition is read through Steps 1.2 to 1.4 and re-graded silently.
- A typed "skip" skips the question being asked; a question skipped once is not asked again.
- A typed "move on", "next", "continue" or "can we move on" closes the current topic: what was given is kept as it stands, its follow-ups and "Anything else?" are dropped, and the next topic starts. It never ends the questions.
- Every name given counts toward the 8, whatever group it ends up in.
- **The open items message**, one only, always last, and only when something is open: every unanswered spelling read-back, possible duplicate and conflict between sources, each a numbered short question the operator answers by its number ("1. Founded in 2019 or 2020?"). Its silence line: *No answer: each stays as you gave it.* An item left unanswered is kept as given; a conflict keeps both readings, marked open in `about-us.md`. When nothing is open, it is not sent, and the closing recap follows the last question.
- Nothing is said again before the recap that the operator already read. A skipped input showed its cost under its own question (`operating-rules.md` §10.4), so it is not listed again here. Names kept to sort after the first digest are named once, in the closing recap's count line (step 4), never in a message of their own, and the group word the operator typed for them, when it matches none of ours, is never named or called wrong.

**The questions, worded.** Each question is one message in the setup shape: its 🔑 header as it is, the question itself, then the one line under it, the list when it has one, the next-step block and its silence line. The line under it says what to type and what skipping costs, before the choice; the next-step block holds the skip alone, labelled with what it does (A typed reply is the answer, never an option, above). [Company] is the name the operator gave. No option is marked, and every label makes sense read alone. With no answer, setup takes its quiet default: it waits, and the silence line says so, as it is: *No answer: setup waits for your reply.*

| Question | Header | Line under it, then the list | Next |
|---|---|---|---|
| Name and website (set item 1) | **🔑 What's your company called, and what's its website?** | Type both, or its name and two lines on what you do. Skipped, your digest starts with nothing about you. | A. Skip, start without company details |
| What you are not | **🔑 What is one thing [Company] is not?** | A product, buyer, market or model you don't serve. Skipped, we can't tell if a competitor is coming toward you. Asked once more after an answer that is not a boundary, with an example added: "such as: not for agencies". | A. Skip, leave your scope open |
| Competitor names (question 1) | **🔑 Who do your buyers compare you with?** | Type the names: your sales lead or your lost deals will have them. Skipped, your digest watches no competitor by name. Then the names already given, when there are any, on one line with the count. | A. Skip, name no competitors |
| Direct pick (question 2) | **🔑 Which of these are direct competitors, the real threats?** | Type their numbers. Direct ones are read in full every week, the others when something happens; skipped, all wait to be sorted after your first digest. Then every name given, numbered. | A. Skip, sort them later |
| Website check | **🔑 Are these the right websites for your direct competitors?** | Answer each line: yes, no, or the website. A name with no website may get mixed up with another company. Then one numbered line per direct name it checks, "1. Claimwise: claimwise.example", "3. Shopform, part of Example Group: examplegroup.example", or "3. Shopform: none found. Type its website, or skip." | A. Skip, keep them without websites |
| Where a competitor could cost you deals | **🔑 Where could a competitor cost you the most deals?** | Finish the sentence, one answer per line: if a competitor got better at ..., we would lose deals or ground. Skipped, your signals are ranked by threat only. | A. Skip, rank by threat only |
| Topics picker | **🔑 Which topics should we follow for you, and why?** | Pick by number, or type your own, each with why it matters to you. Then the proposed topics, numbered. With no topic in the material, no list, and the line reads: Type one per line, with why it matters to you, such as: Price rules, they change what you can charge. Skipped, your digest follows your competitors only. | A. Skip, keep these topics. With nothing proposed, A reads: Skip, follow competitors only |
| Voice ask | **🔑 Send your brand or writing guidelines** | Or published copy: your website, a brochure, posts or a newsletter. Skipped, your digest is written in a standard style, not yours. | A. Skip, use a standard style |
| Bonus | **🔑 Want to sharpen it? Tell us who buys and what blocks them.** | Skipped, nothing changes: this only sharpens the ranking. | A. Skip, keep it as is |
| Open items | **🔑 [n] things to check before we save** | Answer by number. Then the numbered short questions, "1. Founded in 2019 or 2020?". Its silence line is its own: *No answer: each stays as you gave it.* Sent only when something is open (step 3, the open items message). | A. Skip, keep them as given |

Rendered, the website check, which lists only the direct names it checks:

> **🔑 Are these the right websites for your direct competitors?**
> Answer each line: yes, no, or the website. A name with no website may get mixed up with another company.
>
> 1. Claimwise: claimwise.example
> 2. Brandsure: brandsure.example
> 3. Shopform: none found. Type its website, or skip.
>
> **Next**
> - **A.** Skip, keep them without websites
>
> *No answer: setup waits for your reply.*

A reply in words counts the same as a letter: a typed answer is the answer, and "skip" is the skip option.

**The operator sets the length.** There is no question limit. The questions end when each gap has been asked once, or as soon as the operator says the setup feels long ("this is getting long", "enough", "let's run it"). On an early stop, every question not yet asked or still on screen is dropped, and a dropped topics step leaves topics not given (topics are never kept for the operator unpicked), and the next message is the closing recap (step 4), followed by the first digest offer (step 5).

**The competitor step, inside the questions.** Step 1.5's two questions, one message each, worded as above. The names given so far show in both, so the operator never works from memory: on one line with the count in the first, numbered in the direct pick. The website check lists only the direct names it checks, never the whole list, so it stays short. The line on why direct matters shows with the direct pick only: when the operator named the direct ones early, the direct pick is not asked and the line is left out. The spelling check (Step 1.5) appears only when a name needs it, and the website check runs on the direct names right after the direct pick, or right after the names when the operator named the direct ones early: one name per line, each answered on its own (yes, no, or the website typed), so no name is lost inside another's answer.

**The topics step, inside the questions: "What topics we'll follow for you".**
- A picker of at most four proposed topics, drawn only from the operator's material and answers: the regulation and market changes they name, the AI or product changes in their space. Related items are grouped into one topic from the start, with its items listed under it (for example one "Regulation" topic with each rule the operator named listed under it), so the operator rarely needs to merge. Typing adds their own. The question asks why each topic matters in the same message, so one reply gives the topics and their reasons. A reply keeps what it picks and what it types, and drops a proposal it leaves out; a skip keeps the proposals. When the material names no topic, nothing is proposed: the question shows no list, and the operator types the topics.
- A topic about finding customers, such as companies that just reached the size the operator serves, is a topic like any other.
- Then one message, headed "**🗺️ These are the topics we'll follow**", with one line per topic: its name and, in a few words, why it matters, taken from the operator's own words in their material or answers, kept close to them. When no why can be taken from what the operator gave, the topic shows with its name only, with no why line: nothing is inferred (Step 1.2). This message is sent only when it plays back something the operator did not just type: a topic or a why read from their files, or a proposal kept by a skip. When the operator typed every topic and its why in their reply, or when no topic has a why line, it is not sent: it would only repeat their words, and the closing recap's Topics line, where a topic is corrected, shows the names. Setup proposes the rest of each topic itself, what we look for, what we leave out, where it moves and how often, from what it read, and writes it to the watch list file, never to the screen. The message has nothing to decide, so it carries no next-step block, asks for no yes and invites no correction, since the next question follows: a topic that is off is corrected at the closing recap, and a topic left alone is kept as shown.
- A topic too vague to run, with no scope, or so broad that signal cannot be told from volume, gets one sharpening question, as a picker of two to four purposes ("What do you want from industry news: prospects, a shift in how buyers buy, or competitor launches?").
- A reply that adds a topic keeps the others as shown; only the new topic's line is shown next.
- A topic is never kept as typed without its lines: setup proposes what we look for and what we leave out, plus where it moves and how often when it can, and writes them all to the watch list file, with why it matters when the operator's words give it. A source or a pace setup cannot find is left empty in the file and offered in the improvement list after the first digest. When the picker is skipped, the topics the material names are kept with their proposed lines, and shown in the one-line topics message like the others.
- A topic also needs why it matters, asked in the topics question itself. The purpose chosen in a sharpening question is that why; for any other topic, the why comes from the operator's own words, never proposed by setup. A topic the operator gives without a why counts as that part skipped: it is never asked again, the first digest offer never names it, its Why it matters line stays empty in the watch list file, and the improvement list after the first digest offers it.

**4. 🗺️ Here's what we'll watch for you.** The closing recap: the one confirmation of setup, the one place to correct before anything is written, and the one step that cannot be skipped. It has one job, confirm, so it shows short lines and nothing else: no grade, no table and no list of what is missing, which waits for the first digest offer (step 5).
- **You:** who you are, in one line.
- **You are not:** the boundary, in the operator's words, when one was given.
- **You win on:** what the company wins on, as the mirror showed it, when it was read.
- **Direct competitors:** each by name, with its website where one was checked; a name kept with its owner reads "Shopform, part of Example Group (examplegroup.example)".
- **[n] competitors in all:** the count is the line's label, then one count per group, direct first, then the others by the group the operator gave, then how many are left to sort, with their names in brackets (past five names, the rest fold into a count, such as "and 3 more"), in one flat list with no list nested inside it: "**9 competitors in all:** 3 direct, 2 adjacent, 4 to sort after your first digest (Inkhaus, Sorrel, Exemplo, Sample Ltd)" (Step 1.5, every count names both numbers), plus any alternatives buyers already use the operator volunteered, by name. With no group given, it reads "**9 competitors in all:** 3 direct, 6 to sort after your first digest (...)". Group names are the plain words of the plain-words list, shortened to the count's form, such as 1 partner or influencer, 2 emerging or niche.
- **Topics:** the topic names, on one line, separated by " · ", so a comma inside a topic's name never splits it.
- **Next:** A. Confirm and save · B. Correct a line. Each label says what happens read alone.
- Then the silence line, as it is: *No answer: nothing is saved until you confirm.*

Rendered:

> **🗺️ Here's what we'll watch for you**
>
> - **You:** Groundline, claim checks for marketing teams in regulated markets
> - **You are not:** an agency
> - **You win on:** checks a legal team signs off on, before launch
> - **Direct competitors:** Claimwise (claimwise.example), Shopform, Brandsure
> - **9 competitors in all:** 3 direct, 2 adjacent, 4 to sort after your first digest (Inkhaus, Sorrel, Exemplo, Sample Ltd)
> - **Topics:** Advertising rules · AI in compliance review · Agencies reaching 50 staff
>
> **Next**
> - **A.** Confirm and save
> - **B.** Correct a line
>
> *No answer: nothing is saved until you confirm.*

- Every name the operator gave is counted in the count line's total, and in exactly one place: the direct line or one group of the count line; before sending a recap after a correction, check that the counts before and after add up, and that no name was dropped.
- **Correct a line** takes the line by its name or number; the correction is applied, and the recap shows again with only the changed lines and the same two choices.
- A reply that adds material is read through Steps 1.2 to 1.4, and the recap shows again with only the changed lines. A reply that is a bare list of names is read back with the places it could go (direct, to sort), none marked. A name added or made direct here gets its website check (Step 1.5) in that same message when it could be mistaken for another.
- On a stop with nothing written (Step 1.5, the closing recap), the stop message carries the 🗺️ header.
- On confirm, the four documents are written, Phase 2 Part A builds the data folder with no question, and one line says it is saved (Phase 1 output); then the first digest offer follows.

**5. ▶️ The first digest offer.** One ask, at most 60 words, that closes the snapshot with two choices. Its title opens with the one thing still missing, or says the first digest is ready when nothing is. It never explains the system: nothing on what the digest covers, nothing on the 12 months it reads back, nothing on the weekly pick, the sources or the data folder. The first digest shows all of that by itself.
- **What it names.** One thing only, the one that matters most, and never anything the operator skipped in setup: a skip is the operator's answer, it already showed its cost under its own question (step 3), so the offer never asks for it again. First, a direct competitor whose name could be mistaken for another company and has no website yet, since the digest could report another company's news, unless the operator skipped that website at the website check. Otherwise, the condition of the setup test (`operating-rules.md` §10.1) furthest from met among those not skipped, furthest meaning the largest share still missing. On a tie, the gap higher in the table below comes first. When nothing that was not skipped is missing, the offer shows as ready, as a plain offer with no gap in its title. Why a topic matters is asked inside the topics question (the topics step), so a topic left without a why counts as skipped and never leads the offer. One line under the title says what the gap costs, in plain words, never as a verdict, and never claims the digest cannot do something it does: a digest with a gap still ranks its signals.

| Gap | Title | Cost line | A |
|---|---|---|---|
| A website, for a direct name that could be mistaken | **▶️ One website is missing before your first digest** | [Name] has no website yet, so the digest could mix it up with other companies of that name. | Paste its website here |
| Fewer than 3 direct competitors | **▶️ One more direct competitor before your first digest**, or "[n] more direct competitors" | With [n] competitors, [m] of them direct, your first digest watches fewer of the companies you lose deals to closely. | Name one more here, or "Name [n] more here" |
| Fewer than 8 competitors | **▶️ [n] more competitors before your first digest** | With [n] competitors, [m] of them direct, your first digest may miss what the others your buyers weigh are doing. | Name more here |
| Fewer than 3 topics | **▶️ One more topic before your first digest**, or "[n] more topics" | With [n] topics, your first digest follows less of what changes in your market. | Type a topic here |
| Fewer than 3 places a competitor could cost you deals | **▶️ Where a competitor could cost you deals is missing before your first digest** | Without it, your first digest ranks signals without knowing which ones could cost you deals. | Type your answers here |

- **The choices.** A fixes it here, in the reply, with a label that says how ("Paste its website here", "Name one more here"). B runs the first digest as it is: "Run my first digest now", never "anyway". When nothing is missing, A is "Run my first digest" and B is "Not now, run it later". B gets one line back, and nothing runs: "**▶️ Your first digest waits for you.** To run it, say: run competitive digest."
- **The silence line**, as it is: *No answer: nothing runs until you reply.*
- Once A is answered, the offer shows again with the next thing that matters most, or as ready. The first digest can always run: a run with something missing is labelled low quality by the digest itself, which also lists every condition not met (`operating-rules.md` §10.1). The other thin spots, skipped rows and optional rows are offered in the improvement list after the first digest, never here.
- The run choice goes to Phase 2 when the data folder is not built, which builds it without a question, then to the first digest.
- B on a missing website, like a skip of that website at the website check, is the operator's answer for that gap: the first digest runs without that website and never stops to ask about it again (`weekly-digest`, Step 5.2).
- A reply that is neither choice but adds material, such as new names, is read through Steps 1.2 to 1.4, then this offer shows again. Never an apology, never a verdict.

Rendered, a website missing (45 words):

> **▶️ One website is missing before your first digest**
>
> Claimwise has no website yet, so the digest could mix it up with other companies of that name.
>
> **Next**
> - **A.** Paste its website here
> - **B.** Run my first digest now
>
> *No answer: nothing runs until you reply.*

Rendered, nothing missing:

> **▶️ Your first digest is ready to run**
>
> It takes about 10 minutes, then stops for you to pick its three signals.
>
> **Next**
> - **A.** Run my first digest
> - **B.** Not now, run it later
>
> *No answer: nothing runs until you reply.*

### Phase 1 output

Four reference documents, `about-us.md`, `competitor-list.md`, `watch-list.md` and `voice.md`, written in the structure of the existing templates and populated entirely with this company's confirmed material, never with any other company's content as a default or placeholder. The voice profile lands in `voice.md`. On confirm, setup runs Phase 2, Part A, which builds the data folder with no question, writes the four documents into it, then says it in one line, as it is. The line covers both: the data folder line of Part A, step 5, is not sent, and no file, folder or project is named, since the operator needs none of them to go on. The handover has nothing to decide, so it carries no next-step block, and the first digest offer (Step 1.7, step 5) follows straight after:

> **💾 Saved. To change anything, just tell us.**

A one-letter confirm is not read back. When Part A stops (Phase 2, When it cannot proceed), its stop message comes in place of the handover.

`language-guidelines.md` is system craft and is never written by setup; when the voice is thin, output still follows it in full.

The family verdicts from Step 1.3, the skips from Step 1.5, and each line's source are kept for the guided snapshot (Step 1.7).

**Point them at the ownership rule in `docs/design-principles.md`.** Positioning belongs to About Us, company voice to Voice, craft to Language Guidelines. A copy in two files is how the two versions start.

### Sufficiency check at the end of setup

Run the setup check from `operating-rules.md` §10 against the four documents, About Us, Competitor List, Watch List and Voice: the Search setup tests and the input map, inputs only. The result reaches the operator in two places only: the first digest offer names the one input that matters most and always offers the run (Step 1.7, step 5), and the first digest labels itself low quality when the distance is not zero, listing every condition not met. A skip is never silent: it shows once, with its cost, under its own question, and again in the improvement list after the first digest. The Evidence Registry is empty on a fresh setup and is never shown as missing at setup: the first digest discloses it as a known thin input, not a blocker, and it fills run by run as profiles are set up.

### Gotchas, Phase 1

- Extraction reads, it does not guess. A line that no source supports persists in every later run, so it is never written.
- No commentary during intake. A verdict shown early spends the one reward moment and turns an upload into a test.
- The operator never sees the family list or the reference files. Documents are named as the operator knows them, as the opening lists them.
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

**Is:** Part A builds the data folder, `competitive-intelligence/` in the operator's Claude project, blank, in the layout `docs/data-contract.md` defines. Part B, only when Notion is a read layer or a backend for some object, checks for the Notion items and creates whichever are missing, blank: the Notion home page and Competitor Profiles database with no question, since the Notion read layer answer is their confirmation, and each Notion backend item only once the operator confirms it. The data folder needs no question: Part A builds it and records it in `configuration.md`, then says one line.

**Isn't:** content. This phase never adds a competitor, a digest, an evidence source, or any row of real data.

**Safe to re-run.** Every check looks for what already exists before proposing to create anything.

**What `configuration.md` gets.** Part A writes the Data folder and Status lines with no question, since they record what was built (`operating-rules.md` §6). Part B writes the titles of the Notion home page and Competitor Profiles database with no question, the Notion read layer answer being their confirmation, and each Notion backend item's title once the operator confirms it, quoting the changed lines (`operating-rules.md` §6, §11).

### Before this phase

Read `configuration.md`, plus the shape references: `docs/data-contract.md`, `competitor-profile-template.md`, `evidence-registry.md`, `skills-index.md`.

### Part A, the data folder

*The data folder lives in the operator's Claude project, so scheduled runs reach it with the computer off and the operator reads it from any device.*

Part A asks nothing. The data folder is built without a question: it only adds what is missing, blank, never changes what exists, and is undone by deleting what it added, so there is nothing for the operator to decide. One line follows once it is done.

1. **Check you are in a project.** Step 0 already checked it; check again when Phase 2 runs on its own, with the same stop message.
2. **Check before touching.** List what the project already holds under `competitive-intelligence/`. If parts of the layout exist, report them and check every CSV header against the contract; a header that does not match is reported as misshaped, with the missing field names, and left for the operator to fix, never rewritten. On screen, in plain words: "This tracker file is set up differently from what the system expects. Missing columns: ..." If two items share one path, stop and ask which one to keep (`operating-rules.md` §11). Never edit, move or delete anything else in the project; only add what is missing. If nothing is missing, go to step 5.
3. **List what is missing, for the run only.** The full layout: `profiles/`, `stories/`, `outputs/weekly/`, `outputs/flash/`, `outputs/monthly/`, `outputs/missions/`, `outputs/slack/`, and `evidence-registry.csv`, `employee-list.csv`, `digest-impact.csv`, `digest-actions.csv`, `read-layer-addresses.csv`, `topic-log.csv`, each with a header row holding that collection's fields exactly as `docs/data-contract.md` names them, in that order, and `configuration.md` from the template when it is missing, with its System repository line filled from the plugin's `repository` field. The list is never shown and never put to the operator as a plan.
4. **Create, then read back.** Write each missing file with the project's write tool, at its path under `competitive-intelligence/`. A folder exists once a file is in it, so each empty folder gets a one-line `README.md` saying what it holds. Never ask the operator to upload a data file: an uploaded file cannot be replaced, so the system could not keep it up to date. Read every file back and check every CSV header against the contract.
5. **Record, then say one line.** Write the Data folder line and the Status line in `configuration.md` with no question: they record what was built, not a choice. Then say one line, as it is, and ask nothing: "**🏗️ Your data folder is ready.** It's where your competitor history is kept." When Part A runs straight after the closing recap, that line is not sent: the files handover's one line covers it (Phase 1 output). When the weekly digest builds the folder from its build offer (`weekly-digest`, Step 5.2), that offer's yes is the run's own question: write the same lines, quote them with the System repository line, each as inline code, as that run asks, and ask nothing more.

*Run on its own, setup ends on that line, and nothing follows it from setup, Part B included unless Notion is a read layer or backend. Run after Phase 1, the first digest offer follows the files handover. It says nothing at this point about scheduling or updates: each run says what matters when it matters.*

**When it cannot proceed, stop and name the fix.** Not in a project: the step 1 message. A write that fails: say which file, read back what is there, and never retry blind, since a retry can land the same write twice. When Part A stops, Part B does not run.

### Part B, the read layer and any Notion backend

Run only when `configuration.md` declares Notion as a read layer, or as the backend for any object. Otherwise Part B does not run and says nothing: setup ends on the data folder line (Part A, step 5). The read layer is usually still empty at setup: the first digest asks where it lives, right after the pick of three (`operating-rules.md` §11, Choosing a read layer), and Part B runs then if the answer is Notion. Claude Doc and Claude Artifact need nothing built; a file read layer needs only its shared folder to exist, checked at that point.

**Build only what Notion is used for.** As a read layer, Notion needs the home page, where outputs are published, and the Competitor Profiles database, where each profile is rendered as a page. Items 3 to 6 below are built only for an object whose Data table row names `notion` as its backend: a collection kept in files is never duplicated in Notion.

**The read layer's two Notion items are built without a question.** The operator already chose Notion, and both start empty, so the home page and the Competitor Profiles database are built with no question, under the titles `configuration.md` gives, or its example titles on a fresh setup. The result message of the first digest links the home page; the operator can rename either item in Notion at any time.

**On a fresh setup,** `configuration.md` holds example titles only. For a Notion backend item (items 3 to 6), the example title is shown, and the operator confirms it or renames it before it is searched or created.

#### The six Notion items, checked one at a time

For each: search Notion for the title given in `configuration.md`. If found, check it matches the expected type and move on. Do not touch it, do not migrate or merge anything into it, even if an old or oddly-named version exists alongside. If not found, items 1 and 2 are created at once, with no question; a backend item (items 3 to 6) is shown in its shape first, and created on the operator's yes.

**1. Competitive Intelligence home page**
Type: page. Shape if creating: a hub page with a short description and placeholder links to the four items below.

**2. Competitor Profiles**
Type: database, created with these properties:
Name (title) · Category (text) · Website (URL) · LinkedIn (URL) · AI-native (select: Yes, No) · Group (select, labels and colours per `templates/read-layer-adapters.md`, Profile fields) · Group rationale (text) · Talk/Implement (select) · Latest signal on (date) · Latest signal (text) · Latest signal graded (select: 🗣️ Talk, 🔧 Implement) · Threat score (select, labels and colours per the same row) · Last updated (date) · Evidence sources (text) · Tracked Employees (relation to Competitor Employee List)

Then create its two views, Threats as the default and By group, per `templates/read-layer-adapters.md`, Profiles hub.

Zero rows on creation. The tables inside each row, What they claim, What they actually do, Signal history, are page content written per-row by Competitor Profile Setup and the Monthly Reality Check. Do not model them as properties.

**3. Competitor Employee List**
Type: database. Shape: Name (title) · Company (relation to Competitor Profiles) · Role (text) · Seniority score (select: 1-3) · LinkedIn activity score (select: 1-3) · Combined score (formula or number) · LinkedIn URL (URL) · Last reviewed (date). Zero rows.

**4. Digest Impact Tracker**
Type: database. Shape: Digest (title) · Date posted (text, kept as written) · Channel (text) · Link to digest (URL) · Slack message link (URL) · Total reactions (number) · Reactions 24h (number) · Reactions 1 week (number) · Emoji breakdown (text) · Reactors (text) · Thread replies (number) · Total page comments (number) · Page comments 24h (number) · Page comments 1 week (number) · Commenters (text) · Read-layer views 24h (number) · Read-layer views 1 week (number) · Measurement status (select: Awaiting 24h, Awaiting 1 week, Complete, No Slack link, archived) · Actions (relation to Digest Actions), plus the remaining fields `docs/data-contract.md` lists for this collection, as numbers, dates or text. Zero rows.

*Channel is not optional. Channel choice is editorial and varies by edition, so engagement cannot be read without knowing where a post actually went.*

*Measurement status drives the sweep and is not decoration. Awaiting 24h is set when a row is created. No Slack link is a designed failure path, not an error state.*

*Reactors and Commenters hold names as text. They exist so a segment read is possible by eye without the system holding a segment table, which would be one company's org chart living inside a forkable system.*

*Only two fields cannot be filled by API: the two read-layer view counts, which no read layer gives a run, Notion included. Everything else, including page comments and commenters, is machine-readable. Do not describe the whole tracker as manual.*

**5. Digest Actions**
Type: database. Shape: Action (title) · Type (select: Commitment, Request, Question, Correction) · Surface (select: Notion page comment, Slack thread, Slack DM, Meeting) · Section (text) · Person (person) · Raised (date) · Link (URL) · Status (select: Open, In progress, Landed, Dropped, archived) · Outcome (text) · Digest (relation to Digest Impact Tracker). Zero rows.

*This is the database that answers what the digest caused, which engagement counts cannot. It was missing from this skill until September 8, 2026, so a fork would have inherited a measurement layer that could count attention and never record a consequence.*

*Status and Outcome are human entry only, by design. No automation can know whether the work happened, and no future session should infer either from activity elsewhere.*

*Section anchors an action to a block of the digest. It is the field that answers whether the digest is getting better, rather than whether it is being read.*

*Surface includes Slack DM and Meeting deliberately. That is where the response usually happens, and neither is machine-readable, so rows are added by hand. An empty table is a finding about the habit, not about the digest.*

**6. Evidence Registry**
Type: database. Shape: Source (title) · Company (relation to Competitor Profiles) · Source type (select: Help centre, G2, Capterra, TrustRadius, Gartner Peer Insights, Careers/Job board, Press/Newsroom, LinkedIn, Product pages, Pricing page, Positioning descriptor, Review-site category, Public company register, Analyst coverage, Partner-facing surface, System check) · **Source URL** (URL) · Priority (select: Critical, High, Medium) · Check frequency (select: Weekly, Monthly, Quarterly) · Last checked (date) · Notes (text). Zero rows.

*The URL field is named **Source URL**, not URL. Notion treats a property literally named URL as reserved and requires a prefix on every write. This is a known defect; do not recreate it.*

If an old page or database with a similar name already exists: leave it exactly as it is. Create the new one alongside and flag the old item's existence in your output, but do nothing to it.

#### Confirmation flow, Notion backend items only

Items 1 and 2 follow no flow: they are built without a question, as above. Each Notion backend item, items 3 to 6, follows this flow:

1. Show the backend item's proposed type and full field list.
2. Wait for explicit confirmation of each backend item. Never create a backend item on an assumption, even when the shape is copied from a template file.
3. On confirmation, create it blank.
4. Report its title and type in one line, so the human can record it in `configuration.md`.
5. Move to the next item. Do not batch-confirm the backend items unless explicitly asked.

### Phase 2 output

Part A reports by its one line only. When Part B ran from setup, a short status table of the Notion items: each one found or created, its type, any old or stray item flagged for awareness but left untouched. When the weekly digest builds the Notion items, after the operator answers Notion to where the digest lives, the status table is not sent: the result message covers it, with the link and where editions now live (`skills/weekly-digest/SKILL.md`, Phase 2, the result). Then record each Notion item's exact title in `configuration.md`: the Notion home page and Competitor Profiles database at once, and each Notion backend item once the operator confirms the lines shown. The skills find each resource by that title, so an unrecorded or mistyped title makes the resource unfindable at runtime.

### Gotchas, Phase 2

- An existing file, page or database is never touched, read into, merged or archived, even one that looks like an old version of what this phase builds.
- The data folder is always `competitive-intelligence/` in the operator's Claude project. Never write anywhere else in the project.
- The data folder is built without a question, including on a re-run, and so are the Notion home page and Competitor Profiles database in Part B; each Notion backend item in Part B is confirmed before it is created, including on a re-run.
- No content or row is added in this phase. In `configuration.md`, the data folder lines and the titles of the Notion home page and Competitor Profiles database are written with no question, and a Notion backend item's title only after the operator confirms it in Part B.

---

## What this skill never does, either phase

Does not run on a schedule. Does not guess at content to save time. Does not touch existing files or Notion items it was not asked to build. Does not write competitor data, digest content, or any row-level information. That boundary is what keeps this skill safe to re-run.
---

*v33*
