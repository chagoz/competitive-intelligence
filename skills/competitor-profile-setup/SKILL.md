---
name: competitor-profile-setup
description: "Sets up a full initial competitor profile for a new competitor: scans both research layers, fetches the help centre, populates the Evidence Registry, proposes group placement, and proposes employee list candidates for the operator's validation. Trigger phrase: 'set up competitor profile for [name]'. Also triggered automatically by any company a prospect names that we do not already track. Ad hoc only, once per new competitor, never scheduled."
---

# Competitor Profile Setup

*Where files are: the method files (`rules/`, `templates/`, `docs/`) ship with the plugin, two folders above this skill's folder. The operator's files (`configuration.md`, the content documents, profiles, trackers and outputs) are in the data folder, `competitive-intelligence/` in the Claude project (`operating-rules.md` §11).*

## Route first

- A confirmed group and employee list in this conversation: this is the write step. Go to Output, items 1 to 4.
- An unconfirmed or partly confirmed set: gate resume. Do not re-research.
- Anything else, including any case not clearly one of the above: still at the gate, and ask. Ambiguity never resolves toward writing.
- Neither state exists: research run.

If the earlier conversation is gone, run a fresh research pass and say so in the first line.

## Status and cadence

**Mode:** ad hoc only. Runs once per new competitor. Not a candidate for scheduling, there is nothing recurring here.
**Also triggered by:** any company named in a prospect conversation that we do not already track, per `analysis-rules.md` §1. This runs **before and regardless of the group review**. Previously a negative group review made the signal vanish; the profile is the record that the company was named at all.
**Human gate:** required. The operator confirms group placement and validates the proposed employee list before either is saved.

## Before anything else

Read from the data folder, and the method files the plugin ships:

- `about-us.md`, the lens every competitor gets judged through: the theme watch list, the Product direction the bets pillar measures against, and the buyer archetypes whose documented frictions are standing research questions
- `analysis-rules.md`: §1 group criteria and the gate-keeper rule, §2 research schema, §2.1 the recency filter, §2.2.1 the absence bar, §2.2.2 name collisions, §2.5 corporate events, §2.8 the bets pillar, §2.9 archetype frictions, §5 employee list rules
- `operating-rules.md`: §10 sufficiency, the profile conditions; §9 Old names after an update, the form a value is written in while a store still uses old names
- `competitor-profile-template.md`, the shape the profile takes
- `voice.md`, at writing time, the company's register and word rules
- `evidence-registry.md` for the source types to look for and their priorities
- `configuration.md` for the Data table: Competitor Profiles, Evidence Registry and Competitor Employee List

**If a configuration value is missing, unconfirmed, or does not match the workspace:** find the object through the Data table in `configuration.md`, per `operating-rules.md` §11, show what you found, and ask the operator to confirm before writing. If the data folder, the path or the Notion title does not resolve, stop and name the field in `configuration.md` and the exact value you tried, rather than running thin on a missing resource. **Resolve every store before research**, per `operating-rules.md` §11. It says how to check each store's shape, and what a missing, misshaped or empty store stops.

**Check for updates once the stores resolve**, per `operating-rules.md` §12. When an update line is due, it opens the run's first message, above everything else. Otherwise nothing about updates shows. This skill shows no update note and keeps no version. The check never stops the run, asks nothing, and changes no file.

**Change `configuration.md` only after the operator confirms in chat**, per `operating-rules.md` §11.

## Research, both layers

**Layer 1, what they say.** LinkedIn company page, press releases, product pages, website.

**Layer 2, what they actually do.** Help centre (mandatory: if it is documented there, it shipped), G2, Capterra, TrustRadius, Gartner Peer Insights, job postings, public company register.

**Positioning descriptor, both fields.** The one-line self-category in the lede of a press release, and the standing boilerplate at the foot of it. Capture both verbatim, never paraphrased, since the comparison between them is the finding. The descriptor moves first; the boilerplate moves late and only on a decision.

**Corporate events.** Funding, acquisition, partnership, integration, senior hire, ownership change. These are exempt from the recency filter on the event date, so capture the last twelve months at setup and write them to the Signal history table, typed, with an empty Grade.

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

**Propose the group and the reasoning, then wait for the operator to confirm before saving.**

### Sufficiency check before the gate

Apply the profile conditions in `operating-rules.md` §10 before the gate: Search (name plus a unique identifier), Fill the gate (both research layers searched), and Weight (a group placed on an evidence limb, or marked provisional on a stand-in). State any failed condition with its cost. A thin profile is disclosed, never padded into a confident group.

### The gate protocol

**The gate closes on one condition only: the skill has restated the proposed group and the employee list, and the operator has agreed to that restatement.** Nothing else counts as confirmation. A wrong group persists in the profiles with a rationale attached, which is worse than a wrong document.

- **Partial agreement** ("group is fine, not sure about the employees"): still at the gate on the open half. Restate both with the settled one fixed, then ask the single question that resolves the other.
- **Modification** ("make it emerging and niche instead"): apply it, restate the result, and treat a plain yes as confirmation. Do not return to research.
- **Silence or an unrelated reply**: still at the gate.
- **Anything unclear**: still at the gate. Ask. Never read ambiguity as confirmation, and never resolve it in the direction that lets the run continue.

**Ask at most one question per turn, the one that actually blocks progress.**

### Before writing, restate

Open the write step by restating the confirmed group and the confirmed employee list in one line each, exactly as agreed. This is the mis-route check, and it happens before a profile record exists rather than after.

## Output

1. **New record in Competitor Profiles**, with a full initial scan across both layers, following `competitor-profile-template.md`. Group 1 gets the full shape; groups 2 to 4 get the medium form. Every group gets the Signal history table as a standing section, and the latest-signal fields from its latest signal (`competitor-profile-template.md`, The profiles hub). Write it with `language-guidelines.md` Part 1, then apply `voice.md` on top: its register and its say and never-say rules, when it holds any.
2. **New records in the Evidence Registry**, one per source type located, with the address, priority and check frequency. Absent source types recorded as absent. This is a collection, not a document.
3. **A bets reading**, per section 2.8, where the evidence supports one. Evidence class, conviction, and distance from us against the directions and non-goals in `about-us.md`. All three tags or the bet is excluded and recorded as excluded.
4. **Proposed employee list candidates** for the Competitor Employee List, scored per §5. Group 1: top 10 on seniority plus LinkedIn activity, minimum combined 4. Groups 2 to 5: C-level only. **Flag anything that cannot be verified without manually browsing a profile as pending manual validation rather than guessing.**
5. **Stop. Wait for the operator to validate the group and the employee list before adding them.**
6. **Publish the profile** to each configured read layer once the operator has validated it, per Publishing profiles in `operating-rules.md` §11. A new profile on a Claude Artifact is one more view on the profiles page, linked from the hub.

**Read every write back before calling it done**, per `operating-rules.md` §11. On the Notion backend, inspect any toggle, callout, table or chip in the returned markdown, since Notion markdown fails silently. After a write that coincided with a connection warning or a timeout, read back before retrying.

## Gotchas

- A single mention in passing makes a company a profile, not a group placement. Do not place it in a group on that alone.
- A wrong group persists with its rationale attached, so restate the group at the gate before anything is written.
- An employee who cannot be verified without a manual browse is pending manual validation, never guessed.
- A bet missing one of its three tags is excluded, and recorded as excluded.
- A louder namesake can own the search results for a tracked name. Carry the identifier in the query, and tie each finding to the domain or registration number before it is used (§2.2.2).

---

*v13*
