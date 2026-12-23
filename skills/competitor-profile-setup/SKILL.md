---
name: competitor-profile-setup
description: "Sets up a full initial competitor profile for a new competitor: scans both research layers, fetches the help centre, populates the Evidence Registry, proposes the name, website and group for the operator's confirmation, and follows the competitor's confirmed leaders as enrichment, shown on request. Trigger phrases: 'set up competitor profile for [name]', 'update the profile of [name]'. Also triggered automatically by any company a prospect names that we do not already track. Ad hoc, once per new competitor; the weekly digest also runs it for listed competitors that have only a starter profile."
---

# Competitor Profile Setup

*Where files are: the method files (`rules/`, `templates/`, `docs/`) ship with the plugin, two folders above this skill's folder. The operator's files (`configuration.md`, the content documents, profiles, trackers and outputs) are in the data folder, `competitive-intelligence/` in the Claude project (`operating-rules.md` §11).*

## Route first

- A competitor already on the competitor list, built by a weekly run (`weekly-digest` Phase 2, Step 7) or a starter profile the operator asks to fill in ("update the profile of [name]"): no gate. Name and group come from the competitor list, and the website from the list or the starter profile. Run the research, then Output items 1 to 4 and 6, replacing the starter at its address. A website the list does not give is found and tied to the company per §2.2.2, never asked. Nothing on this route waits for the operator: Group placement keeps the list's group, and the profile publishes once written.
- A confirmed name, website and group in this conversation: this is the write step. Go to Output, items 1 to 4, and write the people held for item 4.
- An unconfirmed or partly confirmed set: gate resume. Do not re-research.
- Anything else, including any case not clearly one of the above: still at the gate, and ask. Ambiguity never resolves toward writing.
- Neither state exists: research run.

If the earlier conversation is gone, run a fresh research pass and say so in the first line.

## Status and cadence

**Mode:** ad hoc, once per new competitor. A weekly digest also runs it for each competitor its edition names that has only a starter profile, and for up to 3 more starters (`weekly-digest` Phase 2, Step 7).
**Also triggered by:** any company named in a prospect conversation that we do not already track, per `analysis-rules.md` §1. This runs **before and regardless of the group review**. Previously a negative group review made the signal vanish; the profile is the record that the company was named at all.
**Human gate:** required for a company not on the competitor list. The operator confirms the name, website and group before anything is saved. A competitor already on the list has its name and group confirmed there, so its profile is built without the gate (Route first). The people to follow are chosen by the system, per §5 and Output item 4, and shown on request: the operator can change them at any time, never as a second question at the gate.

## Before anything else

Read from the data folder, and the method files the plugin ships:

- `about-us.md`, the lens every competitor gets judged through: the theme watch list, the Product direction the bets pillar measures against, and the buyer archetypes whose documented frictions are standing research questions
- `analysis-rules.md`: §1 group criteria and the gate-keeper rule, §2 research schema, §2.1 the recency filter, §2.2.1 the absence bar, §2.2.2 name collisions, §2.5 corporate events, §2.8 the bets pillar, §2.9 archetype frictions, §5 employee list rules
- `operating-rules.md`: §10 sufficiency, the profile conditions; §9 Old names after an update, old names renamed at the start of every run
- `competitor-profile-template.md`, the shape the profile takes
- `voice.md`, at writing time, the company's register and word rules
- `evidence-registry.md` for the source types to look for and their priorities
- `configuration.md` for the Data table: Competitor Profiles, Evidence Registry and Competitor Employee List

**If a configuration value is missing, unconfirmed, or does not match the workspace:** find the object through the Data table in `configuration.md`, per `operating-rules.md` §11, show what you found, and ask the operator to confirm before writing. If the data folder is missing or not built yet, stop before research with the message in `operating-rules.md` §11, A skill run before the data folder is built: it tells the person to write `run competitive digest`, which builds the folder, or to finish setup first when a setup document is missing. Only the weekly digest builds it, never this skill. If a path or the Notion title does not resolve in a folder that is built, stop and name the field in `configuration.md` and the exact value you tried, rather than running thin on a missing resource. **Resolve every store before research**, per `operating-rules.md` §11. It says how to check each store's shape, and what a missing, misshaped or empty store stops.

**Data in the Claude project.** When the data folder lives in the Claude project, its files are not on disk, so a script cannot open them there. Before each script this skill runs, copy the files it reads to a local working folder with the project's read tool. Run the script there. Write each data file it changes back through the project, then read it back. A page it draws is published from that local copy. A script, a page rebuild or a publish is never skipped because the files are not on disk (`operating-rules.md` §11, Data in the Claude project).

**Check for updates once the stores resolve**, per `operating-rules.md` §12. When an update line is due, it opens the run's first message, above everything else. Otherwise nothing about updates shows. This skill shows no update note and keeps no version. The check never stops the run, asks nothing, and changes no file.

**Change `configuration.md` only after the operator confirms in chat**, per `operating-rules.md` §11.

## Research, both layers

**Layer 1, what they say.** LinkedIn company page, press releases, product pages, website.

**Layer 2, what they actually do.** Help centre (mandatory: if it is documented there, it shipped), G2, Capterra, TrustRadius, Gartner Peer Insights, job postings, public company register.

**Positioning descriptor, both fields.** The one-line self-category in the lede of a press release, and the standing boilerplate at the foot of it. Capture both verbatim, never paraphrased, since the comparison between them is the finding. The descriptor changes first; the boilerplate changes late and only on a decision.

**Corporate events.** Funding, acquisition, partnership, integration, senior hire, ownership change. These are exempt from the recency filter on the event date, so capture the last twelve months at setup and write them to the Signal history table, typed, each with Talk or Implement judged per §2.5 (Implement when it is in effect, Talk when it is announced for later, Positioning as Talk), and with its Read date and Title in the last two columns.

**Older rows with no grade.** When the run rewrites a profile that already has Signal history, each row not graded yet is graded once, in the same write: `scripts/check-data.py` names older ones as a `TO GRADE` line and newer ones as a `TO FIX` line that asks for Talk or Implement, or the run finds them by reading. The run judges each by §2.5 from the row's own text and source, writes Talk or Implement in the cell, changes no other cell, and lists it in what it wrote with a one-line reason the operator can check, such as "Talk: the acquisition is announced, not closed". A row whose text cannot tell is Talk, with that reason.

**Stories, §2.10.** Link the setup's Signal history rows into stories, using the Story column, and type each webinar, summit, demo day, launch event or talk at a conference as Event. A story with two steps or more gets its `Story: [name]` row in the Evidence Registry; from three steps it shows in the Stories section from the start. A new profile names stories from its own rows only.

**Absence is a finding, and it meets the bar in §2.2.1 before it is written as Confirmed.** Check whether the claim is bounded or unbounded first. One authoritative path is enough for a bounded claim, no G2 listing checked on G2. An unbounded claim needs two independent paths, both named, with the scope written in: not found on their site or in search, never does not exist. A guessed URL returning 404 proves the guess was wrong, not that the thing is absent.

A company with no help centre, no reviews and no pressroom is telling you something. Record each absent source type with its search trail rather than leaving it blank.

**Public user voice can have a low ceiling.** In some categories buyers do not post publicly. When the Evidence Registry records that absence as a category-level finding, do not treat an empty review base as a research failure. Recheck that finding quarterly, as for any category-level absence in `evidence-registry.md`: a category can start posting.

**Which archetype do they design for.** Answer it at setup from what the scan already surfaced: does onboarding present defaults or settings, does the pricing page address a decider or a champion, and who appears in reviews where reviews exist. When the market has more than one side, also ask whether there is a partner-facing surface and whether it is free. This separates competitors better than group does, and it is cheapest to answer while the sources are open.

Apply source honesty tags and the recency filter to everything. Check the incentivized flag before citing any review count.

## Group placement

Apply the gate-keeper rule in `analysis-rules.md` §1: group 1, direct, only on a qualifying loss, which is recent within the user's recency window (default 12 months, set in settings) and on the category in `about-us.md` or a nearby product area listed in `configuration.md` Settings, or on a named appearance in an active evaluation, or on the operator's own call that it is a direct competitor, recorded as such with its date (`analysis-rules.md` §1.3). A loss that fails either condition is recorded on the profile and does not set the group.

**What counts as named in an active evaluation, per the amended section 1.** A company the prospect is demonstrably weighing against us: on a shortlist, quoted alongside us, named in a comparison the buyer is running, or recorded in a deal as an alternative. **A single mention in passing is not that.** A company named once is a profile, not a group placement. It lands in the market lens and it stops there until a second independent mention, a loss, or the operator's call. Otherwise place by the group 2 to 5 criteria in §1. Group 5 is the alternatives buyers already use, the platforms and defaults the category sits on or gets absorbed into, recorded as a market signal, never scored on the threat axis by the system, and keeping a score the operator sets.

Check the AI-native flag independently; it is cross-cutting, not a group.

**Propose the group and the reasoning, then wait for the operator to confirm before saving.** A competitor already on the competitor list keeps the group the list gives it (Route first).

### Sufficiency check before the gate

Apply the profile conditions in `operating-rules.md` §10 before the gate: Search (name plus a unique identifier), Fill the gate (both research layers searched), and Weight (a group placed on an evidence limb, or marked provisional on a stand-in). State any failed condition with its cost. A thin profile is disclosed, never padded into a confident group.

### The gate protocol

**The gate closes on one condition only: the skill has shown the proposed name, website and group, and the operator has agreed to them.** Nothing else counts as confirmation. A wrong group persists in the profiles with a rationale attached, which is worse than a wrong document. The people to follow are not part of the gate: the operator is told how many, and asks to see or change them when they want.

- **Partial agreement** ("the group is fine, not sure about the website"): still at the gate on the open part. Show the message again with the settled parts fixed, then ask the single question that resolves the rest.
- **Modification** ("make it emerging and niche instead"): apply it, restate the result, and treat a plain yes as confirmation. Do not return to research.
- **Silence or an unrelated reply**: still at the gate.
- **Anything unclear**: still at the gate. Ask. Never read ambiguity as confirmation, and never resolve it in the direction that lets the run continue.

**Ask at most one question per turn, the one that actually blocks progress.**

### Messages to the operator

Every message follows the message rules M1 to M18 (`language-guidelines.md` Part 4) and the blocks in `templates/operator-message-blocks.md`. Five messages, worded as below. Nothing else reaches the chat: files read, registry rows written, read-backs and the write plan go to the run log (M4).

**The gate.** One message, one question. It says a company was found, shows what the run pre-filled for correction, and tells the operator about the people followed as enrichment:

```
**🏢 New competitor found: [Company]. Save it?**
[One line: the evidence that places it, such as "We lost a deal to them in October 2026."]

Company: [Company], [domain] [(not [namesake], [what the namesake is]) when §2.2.2 found a collision]
Group: [group], [the reason in a few words, such as "on an October loss" or "as no lost deal or evaluation names them yet"]

We'll also follow [n] of their leaders, so the weekly search catches what they do earlier. Ask to see who.
[One line per reason a source was not read, naming every source that failed for it, and one line per failed profile condition, each with its cost, per §10 and M3. None when all pass. These lines may take the block past five lines: M3 wins over M16.]

- **A.** Save it
- **B.** Correct something

*No answer: nothing is saved.*
```

Sources that failed for the same reason share one line, as in "Not read, the site blocks automated reading: Sorrel newsroom, Sorrel blog." A source with a reason of its own keeps its own line: "Not read: Sorrel careers page, the page no longer exists." The leaders line reads "No leader could be confirmed on a public source, so none is followed yet. Ask to see the names we found." when n is 0. The group is never called provisional on screen: the reason after the comma says why it sits there. A reply in words counts the same as a letter.

**After B.** One question, then the gate message again with the correction applied:

```
**✏️ What should change?**
- **A.** Name
- **B.** Website
- **C.** Group

*No answer: nothing is saved. Or say it in your own words, such as "group: direct, we lost a deal to them".*
```

No option is suggested here: only the operator knows what is wrong.

**When the operator asks about the people.** Shown only on request, at the gate or any time after:

```
**👥 We follow [n] [Company] leaders.**
1. [Name], [role], confirmed on [source], [month year]
[Waiting, not confirmed on a public source: [names], one line, only when there are any]
Say "follow [name]" or "stop following [name]" to change it.
```

**Before writing.** One bold line, no question, which is the restatement below: "**💾 Saving [Company] ([domain]) as [group].**"

**The result.**

```
**🏢 [Company] profile is saved.**
[Link to the profile on each read layer]
[One line: the one thing still open, such as "2 leaders wait for a confirmation before we follow them." None when nothing is open.]
```

### Before writing, restate

Open the write step by restating the confirmed name, website and group, exactly as agreed, in the one bold line above. This is the mis-route check, and it happens before a profile record exists rather than after.

## Output

1. **New record in Competitor Profiles**, with a full initial scan across both layers, following `competitor-profile-template.md`: every point an item, Deals lost from the lost-deal source when one is connected (`Not met in a deal yet` otherwise) and Real threat in one sentence. Group 1 gets the full shape; groups 2 to 4 get the medium form. Every group gets the Signal history table as a standing section, and the latest-signal fields from its latest signal (`competitor-profile-template.md`, The profiles hub). Write it with `language-guidelines.md` Part 1, then apply `voice.md` on top: its register and its say and never-say rules, when it holds any.
2. **New records in the Evidence Registry**, one per source type located, with the address, priority and check frequency. Absent source types recorded as absent. This is a collection, not a document.
3. **A bets reading**, per section 2.8, where the evidence supports one. Evidence class, conviction, and distance from us against the directions and non-goals in `about-us.md`. All three tags or the bet is excluded and recorded as excluded.
4. **The people to follow**, chosen before the gate and held, then written to the Competitor Employee List in the write step, scored per §5. Group 1: top 10 on seniority plus LinkedIn activity, minimum combined 4. Groups 2 to 5: C-level only. **Only a person confirmed on a public source (the company's own site, press, or a dated post of theirs) is followed.** Anyone else is recorded as waiting for confirmation, never guessed, and not followed until confirmed or until the operator says "follow [name]".
5. **Stop. Wait for the operator to confirm the name, website and group before writing anything.**
6. **Publish the profile** to each configured read layer once the operator has validated it, or once written for a competitor already on the competitor list, per Publishing profiles in `operating-rules.md` §11. A new profile on a Claude Artifact is one more view on the profiles page, linked from the hub. Its view is checked with `python3 scripts/check-pages.py [page file] --view [view key]` before publishing (`docs/design-system.md`, R1 to R4 and R7), and redrawn with the page kit's components when it fails.

**Read every write back before calling it done**, per `operating-rules.md` §11. On the Notion backend, inspect any toggle, callout, table or chip in the returned markdown, since Notion markdown fails silently. After a write that coincided with a connection warning or a timeout, read back before retrying.

## Gotchas

- A single mention in passing makes a company a profile, not a group placement. Do not place it in a group on that alone.
- A wrong group persists with its rationale attached, so restate the group at the gate before anything is written.
- A person not confirmed on a public source waits for confirmation and is not followed, never guessed.
- A company name can read like a method word. The gate always opens on "New competitor found" and shows the website, so the operator sees it is a company.
- A bet missing one of its three tags is excluded, and recorded as excluded.
- A louder namesake can own the search results for a tracked name. Carry the identifier in the query, and tie each finding to the domain or registration number before it is used (§2.2.2).

---

*v26*
