---
name: competitive-mission
description: "Open-scope ad hoc competitive research for a specific question that doesn't fit the weekly or monthly cadence, e.g. 'research Groundline for a customer RFI' or 'what did competitors do with AI in H1'. Produces a standalone mission report, structure determined by the mission's own needs. Always ad hoc, on demand, never scheduled."
---

# Competitive Mission

*Where files are: the method files (`rules/`, `templates/`, `docs/`) ship with the plugin, two folders above this skill's folder. The operator's files (`configuration.md`, the content documents, profiles, trackers and outputs) are in the data folder, `competitive-intelligence/` in the Claude project (`operating-rules.md` §11).*

## Route first

- A report already written in this conversation: answer from it. Research again only when the scope changes.
- A scope agreed in this conversation, and no report written yet: research run.
- A scope proposed but not agreed: still at scoping. Ask the one open question.
- No scope yet: scoping.
- Anything unclear: still at scoping, and ask. Ambiguity never resolves toward research.

If the earlier conversation is gone, propose the scope again and say so in the first line.

## Status and cadence

**Mode:** ad hoc, on demand, always a live conversation. Never a candidate for scheduling; by definition the request is not known in advance.

## The defining rules

**If the request is vague, ask for scope clarification before researching.** Never guess at what good looks like for an undefined ask.

**If comparative analysis against the company is requested and the company-side input is not available, flag the gap explicitly and ask whether to proceed without it or wait. Never fabricate the company side of a comparison.**

*Check what `about-us.md` holds before scoping: Product direction is what the bets pillar measures distance against, and buyer archetypes with their documented frictions are standing research questions per section 2.9. When your market has more than one side and one of them has no documented archetypes, do not collect evidence for it: there are no roles to attach it to.*

*One constraint that can change what a mission can scope: in some categories buyers do not post publicly. When the Evidence Registry records that absence as a category-level finding, any method resting on forums, peer communities or broad public sentiment has a very low ceiling. Reviewer role and company size stay usable where reviews exist. Scope accordingly rather than discovering it mid-run. Recheck that finding quarterly, as for any category-level absence in `evidence-registry.md`: a category can start posting.*

*Check the file rather than trusting this note, since it will go stale.*

---

## Scoping, before any research starts

Four things get agreed in the conversation and written at the top of the output. A mission without them produces research nobody asked for.

**1. The question.** One sentence the output has to answer. Not a topic. "What did competitors do with AI in H1" is a topic; "is anyone shipping AI that a prospect could verify" is a question.

**2. Depth per company, stated as a number.** Where a request names primary and secondary companies, say what each depth actually means before starting:

- **Deep**, roughly 8 to 15 sources per company. Both layers, help centre, careers, reviews with the incentivized flag checked, press descriptor and boilerplate, public register where one exists.
- **Light**, roughly 3 to 5 sources. Layer 1 plus one Layer 2 check, usually reviews or careers.
- Go deeper on a light company only when something surfaces that earns it, and say in the output that you did.

**3. The stopping rule.** An open-scope mission has no natural end. Agree one upfront and honour it: a number of sources, a set of questions answered, or a fixed time box. State which was used, and whether it was reached or the research ran out first. Those are different outcomes and the reader should know which happened.

**4. Who reads it**, which decides voice. Part 2 for a working audience, Part 3 for Product, Sales or C-level.

---

## Messages to the operator

Every message follows the message rules M1 to M18 (`language-guidelines.md` Part 4) and the blocks in `templates/operator-message-blocks.md`. Nothing else reaches the chat: files read, the write plan, read-backs and the pre-flight list go to the run log (M4), with one Details line in the result.

**The scope.** One message proposes all four, filled with a suggested value for anything the request left open, and asks one question. When the request has no question in it at all, ask for the question first, in one line, and propose the rest after.

```
**🧭 Ready to research: [the question, in one sentence]?**

- Companies: [names] (8 to 15 sources each) · [names] (3 to 5 each)
- Stops at: [the stopping rule]
- For: [who reads it]

- **A.** Go
- **B.** Change something

*No answer: the mission waits.*
```

**A missing company side** (the comparison rule above). One message:

```
**🧩 We can't fully compare you with [company] yet: we couldn't find [what is missing on our side, such as your pricing page].**

- **A.** Go ahead without it
- **B.** I'll send the page

If you go ahead, the report says [your pricing page] is missing.
*No answer: the report waits until you reply.*
```

When what is missing is not a page, B names it, such as "I'll send the price list". Only our side is asked for: a competitor's page the run could not find is a gap line in the report, not a question.

**The result.**

```
**🧭 Your mission report on [the question's subject, in a few words] is ready.**
[Link to the report on each read layer]
[One line: the answer in a sentence, and whether the stopping rule was reached or the research ran out first.]
Not reached, [the reason]: [the sources or companies the research could not read for it] | Not reached: [source], [reason]. | Not reached: none
[Only when a pre-flight item failed: "⚠️ [item] failed on the report: [what is wrong]."]

Details: reply "details" for the full readout of this run.
```

Sources or companies not reached for the same reason share one line, and each other reason gets its own (M3). These lines may take the result past three lines: M3 wins over M16.

---

## Before anything else

Read from the data folder and the method files the plugin ships, scoped to what the mission needs rather than all of it by default:

- about-us.md, always. It is the lens, and it owns the theme watch list, the regulation coverage status, the loss patterns, and the Product direction the bets pillar measures against
- analysis-rules.md. A mission is not exempt from the recency filter, the absence bar in 2.2.1, source honesty tags, corporate events, the market lens, the bets pillar or the archetype frictions in 2.9
- operating-rules.md, for the write plan in section 9
- evidence-registry.md for source types and their priorities
- configuration.md for the Data table (Competitor Profiles, the mission report's location) and the read layer
- voice.md, at writing time, for the company's register and word rules

For whatever competitors the mission touches, read their Competitor Profiles entries rather than re-researching from scratch, by part only: the parts the profile reading map names for a mission (`operating-rules.md` §11, Reading profiles), through `scripts/read-profiles.py --run mission --only` with their identifiers. A profile the mission changes is read whole when its write plan line is written (same section). Anything new learned is one line in the write plan, per section 9, run at the end of the research pass. That applies to a mission exactly as it applies to a scheduled run.

**Data in the Claude project.** When the data folder lives in the Claude project, its files are not on disk, so a script cannot open them there. Before each script this skill runs, copy the files it reads to a local working folder with the project's read tool. Run the script there. Write each data file it changes back through the project, then read it back. A page it draws is published from that local copy. A script, a page rebuild or a publish is never skipped because the files are not on disk (`operating-rules.md` §11, Data in the Claude project).

**Find every object through the Data table, per `operating-rules.md` §11. Change configuration.md only after the operator confirms in chat**, per `operating-rules.md` §11. **Resolve every store before research**, per `operating-rules.md` §11. It says how to check each store's shape, and what a missing, misshaped or empty store stops.

If the data folder is missing or not built yet, stop before research with the message in `operating-rules.md` §11, A skill run before the data folder is built: it tells the person to write `run competitive digest`, which builds the folder, or to finish setup first when a setup document is missing. Only the weekly digest builds it, never this skill. If a path or a Notion title does not resolve in a folder that is built, stop and name the field in `configuration.md` and the exact value you tried, rather than running thin on a missing resource.

**Check for updates once the stores resolve**, per `operating-rules.md` §12. When an update line is due, it opens the run's first message, above everything else. Otherwise nothing about updates shows. This skill shows no update note. The check never stops the run, asks nothing, and changes no file.

**Keep the run record**, per `operating-rules.md` §11, Run memory: create `runs/[date]-mission.md` when research starts, with its first line (Window `none` unless the mission sets one), add Asked and Log as the mission goes, and read each addition back. Nothing about it shows in a message.

---

## The bets pillar, where a mission asks about direction

Any mission asking where competitors are going, what they are betting on, or where the market is heading uses analysis-rules.md section 2.8 rather than inventing a framing.

Three tags per company, all mandatory: evidence class, conviction, distance from us. **A bet missing any tag is excluded, not shown partial.** Where our own direction is silent on a dimension, the silence is logged for Product rather than guessed. A bet landing on one of Product's open questions is flagged, not scored.

**Report exclusions rather than omitting them.** A competitor whose bet cannot be evidenced at all is a finding about that company, and a section that silently drops it reads as an oversight.

---

## Synthesis, where the mission covers several companies

A mission across many competitors is not nine profiles stapled together. The output is organised by the question, with companies used as evidence underneath it.

**Working method.** Research company by company, then reorganise by finding before writing. If a section can only be written as "here is what each company did", the synthesis has not happened yet.

**Say how many companies support each finding.** One company is an anecdote, three is a pattern, and the reader cannot tell which unless you say.

**Where coverage is uneven, say so in the section where it appears**, not in a footnote. Absence of evidence is reported as a finding with its search trail, and it meets the bar in section 2.2.1 before it is written as confirmed: one authoritative path for a bounded claim, two named paths for an unbounded one, with the scope written into the claim.

---

## Output

A standalone mission report, written as a new dated file in its configured location and published to each configured read layer (on Notion, a page under the Competitive Intelligence home page), per `operating-rules.md` §11. Structure determined by the mission itself rather than a fixed template.

**Where the mission consolidates around one question with a live business consequence, use the Flash Report shape** rather than inventing one: templates/flash-report-template.md. It carries a data-sufficiency gate: an answer resting on fewer than three independently sourced findings is a digest lead story, not a Flash Report.

Apply language-guidelines.md Part 1 regardless of structure: source honesty, recency, section header emoji and never an inline marker as one, visual legends above tables, no em dashes. Then apply voice.md on top: its register and its say and never-say rules, when it holds any.

**Open the report with the scope block**: the question, depth per company, the stopping rule and whether it was reached, and what could not be reached. That block is what makes the rest of the page trustworthy.

**After any write, read it back per `operating-rules.md` §11** (the file, and on a Notion read layer the page's returned markdown), then run the Part 1 pre-flight against what came back and record which items passed in the run record; the result message shows only a failed item. Rendering correctly and complying are different checks and passing one does not imply the other.

---

## Gotchas

- A request is not scoped just because it sounds specific. Scope the question, the depth and the stopping rule before research starts.
- Never fabricate the company's own side of a comparison. Flag the gap instead.
- Public user voice has a ceiling. Say what that ceiling is.
- A mission that skips the write plan loses what it learned, and the next run starts again from nothing.
- A louder namesake can own the search results for a tracked name. Carry the identifier in the query, and tie each finding to the domain or registration number before it is used (§2.2.2).

---

*v18*
