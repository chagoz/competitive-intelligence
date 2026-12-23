# Analysis Rules

*The canonical rulebook for how the competitive intelligence system researches, scores, and classifies signals. Read before every digest, every reality check, and every competitive mission.*

*This file owns method. It does not own any content about the company itself: the theme watch list, the regulation coverage status and the reader groups all live in `about-us.md` and are referenced here, never restated. See the ownership rule in `docs/design-principles.md`.*

*It does not own how the system operates. The editorial gate, the workflow, lost-deal data, the always-true rule and sufficiency live in `operating-rules.md`, §6 to §10. Section numbers are unique across the two files, so a section number alone always points to one place.*

---

## 1. Group criteria

### 1.1 What makes a competitor

**A competitor is a company your buyers weigh against you.** Only the operator's evidence makes a company a competitor: deals lost, names prospects bring up, and what the operator and their sales team know. Search never creates a competitor, and the system never adds a name to the competitor list without the operator's confirmation. The list is strict by design: it holds actual competitors only.

A name under Not competitors in `competitor-list.md` is the operator's answer that it is none: it is not on the list, never scanned, never counted, and never shown on the radar again.

Three kinds of company, and only the first two are competitors:

| Kind | What puts a company here | Where it lives | How it is read |
|---|---|---|---|
| **Direct** | A qualifying lost deal, prospects name it in active evaluations, or the operator calls it a direct competitor (the gate-keeper rule below). | Competitor list, group 1 | In full, every week, eventful or not |
| **Watched** | The operator or their sales team names it, with no deal evidence and no call yet. | Competitor list, groups 2 to 5 (adjacent competitors, partners and influencers, emerging and niche, alternatives buyers already use), placed by the operator's description; a name not yet placed is held as to sort, read like groups 2 to 4, and placed at the close of the first digest | Reported when something happens, per the eventfulness bar below |
| **Company in your space** | Found by search, not confirmed by the operator. | Market lens (§2.6), competitor suggestions and the digest's New on your radar only, never the competitor list | Market context, until the operator says buyers compare them with it |

A company in your space moves onto the list only when the operator says buyers compare them with it; it then enters as watched, or as direct with deal evidence or on the operator's call. Competitor is the umbrella word: every name the operator gives is a competitor and counts toward the list's size, whatever group it lands in, group 5 included. Group 5 entries still behave as defined below.

### 1.2 The four checks

*The checks measure how alike a company is to the operator. They do not decide whether it is a competitor: deal evidence or the operator's call decides the group.*

| Check | Passes when | Evidence it accepts |
|---|---|---|
| **Same buyer** | It sells to the same people. | Customer cases, a pricing page, job ads naming the buyer role |
| **Same job** | Its core product does what the operator's product does, with the same business model, not as a side feature, a service or a marketplace. | Product pages read against the operator's category |
| **Same market** | It sells where the operator sells, to companies of that size. Judged by where its customers are, not where it is based. | Named customers, local sales or pricing, the languages it sells in, where it hires sales staff |
| **Bought instead of you** | Buyers or analysts put it side by side with the operator or with the operator's direct competitors. | Comparison or alternatives pages, review-site categories, analyst groupings |

Each pass cites its source. A check with no source fails. The score is the number of checks passed, 0 to 4.

**The bundled rule.** A company that sells the operator's core job as a product line inside a wider suite passes "same job". Bundling is a documented way deals are lost, so a suite seller is not discounted for selling more than the job.

**How the score is used.** The checks run only on names the operator gave, never as a way to find names. One exception, at setup and in the digest's radar: same buyer and same job screen a company found by reading, so it can be proposed to the operator under the radar bar below, never added:
- **Deal evidence present, or the operator's call:** the company is direct, whatever its score. A low score is shown to the operator as a note, never as a move down.
- **No deal evidence and no call, 4 of 4:** the company stays watched, and the operator is asked one question: do buyers weigh this one against you in deals? A yes with a deal or an evaluation, or the operator's call, makes it direct.
- **No deal evidence and no call, 3:** watched, no question.
- **No deal evidence and no call, 2 or less:** flagged as a name that looks off, and the operator is asked to confirm buyers compare them with it, but only when at least two checks fail on evidence against it, not only for lack of a source, and the operator's own material does not already explain the placement. Otherwise the score is kept as a note. The operator's answer stands; the flag never removes a name.

**The evidence rule.** A check score never moves a competitor with deal evidence, or one the operator called direct, down. Internal knowledge, such as a lost deal, an acquisition approach or a scope the operator chose to leave, outranks how alike a company looks from outside.

**Unknown companies that pass all four.** A company the operator did not name that scores 4 of 4, on at least two independent sources, appears only as "worth a look" in a competitor suggestion, never as a suggestion in setup, as a company in your space. At setup an unnamed company is only proposed under the radar bar below. It never reaches the competitor list without the operator's confirmation, and it never counts toward any threshold.

**The radar bar.** The digest's New on your radar asks a lighter question than a suggestion, "do you want to look at this one?", so its bar is lower: a company in your space shows there when the evidence collected ties it to the operator, by a signal on a topic or on a theme watch, or by passing same buyer and same job. Setup uses the same bar for a company it finds while gathering: same buyer and same job, each with a source, at most five proposed, names from the operator's own copy first. It still never reaches the list without the operator's answer and never counts toward any threshold.

### 1.3 Groups

**Gate-keeper rule:** Group 1 is reached by one of three routes: we have lost a qualifying deal to them, they are named by prospects in active evaluations, or the operator calls them a direct competitor. Everything else is secondary. Every group 1 entry records its route.

**The operator's call.** The operator may place a company in group 1 on their own judgment, as a priority or obvious competitor, with no deal evidence. The call is recorded as such, with its date and a one-line reason when one is given, and it counts as direct everywhere direct counts, the first digest included. Anything can be direct on the operator's call, a tool or a default included: a call on a group 5 kind of entry places it in group 1 and it is then scored like any direct competitor. Losing the qualification, below, does not apply to it: a call stands until the operator changes it.

**What counts as a qualifying loss.** Two conditions, both required. Recent: the deal closed lost within the recency window, counted back from the day the group is reviewed. The window defaults to 12 months and is set in the user's settings, which offer other windows. On the product area: the deal was for the category named in `about-us.md`, or for a nearby product area the operator listed in `configuration.md` Settings, under Nearby product areas that count for direct. The default lists none, so only the category counts. A loss that fails either condition stays on the profile with its date and counts in the deals-lost line, but it does not set the group.

**Losing the qualification.** A group 1 company whose most recent qualifying loss passes the recency window, and that is not named in an active evaluation, is proposed for a move down at the next monthly reality check. Evaluations recorded on the profile before the Archive window are read from `archive/` (`docs/data-contract.md`, Archive). Proposed, never moved automatically: group changes belong to the human. When the operator keeps it, it is recorded as the operator's call, dated the day of the answer, with its last loss kept on the entry, and is rechecked as a call from then on.

**Rechecking the operator's call.** A call does not expire, and the system never moves it. The monthly reality check flags a call when a full recency window has passed since the call's date, and no qualifying loss to the company and no active evaluation naming it fall inside the recency window counted back from the day of the check, evaluations in `archive/` included. The flag shows the call's date, its reason when one was given, and what the window found. It asks the operator once to keep the call or move the company. A keep restamps the call's date, so the next flag comes only after another full window. No answer leaves the call as it is, and the flag shows again at the next check. With no lost-deal source connected (`operating-rules.md` §8), neither a flag nor a move down is raised: a missing record is not evidence against a direct competitor.

**Every other route is out.** A group 1 placement inferred from category or likeness, carried over from a file, or stated with no deal, evaluation or call behind it is not a route. Setup confirms such a name once as the operator's call. A no or a skip leaves it under To sort.

**What counts as named in an active evaluation.** A company the prospect is demonstrably weighing against us: named on a shortlist, quoted alongside us, named in a comparison the buyer is running, or recorded in a deal as an alternative under consideration. A single mention in passing is not that.

A company named once is a profile, not a group placement. It triggers a profile setup under the prospect-named unknowns rule below, and it lands in the market lens, and it stops there. A second independent mention, by a different buyer or in a different deal, is sufficient evidence of active evaluation, though not the only way to establish it.

**Why the two limbs are asymmetric.** One lost deal is enough on the first limb because a loss is already evidence that a buyer made a decision. A mention is not a decision. Without this distinction, one sentence in one transcript places a company in group 1 alongside our most-cited competitor, and the group stops carrying meaning. The operator's call is a third route outside this asymmetry: it rests on the operator's own judgment, recorded as such, not on evidence.

**This is deliberately not a counting rule.** Section 2.6 states that a market theme does not become one of ours by appearing often enough, because counting appearances would let the market edit our self-knowledge. The same logic applies here: the test is evidence of active evaluation, and a second independent mention is one way to satisfy it rather than the definition of it.

*In setup messages the groups are only ever called by their business names. Files show each group as its number and name, such as 1 · Direct; rules write group and its number. Forms: `language-guidelines.md`, Writing a group.*

**1 · Direct competitors.** Always include in every digest, even if nothing happened.
**2 · Adjacent competitors.** They cover part of what we do, one brick of the service, or sell the same thing to a different buyer, or are expanding toward our territory. Include only if genuinely eventful.
**3 · Partners and influencers.** Not a head-to-head threat. Influences buyers from outside, is a potential data or integration partner, or sells a service, such as an audit or consultancy, that competes for the same budget.
**4 · Emerging and niche.** Specialist in one dimension. Watch for escalation.

**5 · Alternatives buyers already use.** The platforms and defaults buyers already run that our category either sits on top of or gets absorbed into. Not a dedicated tool, but on the competitor list like every name the operator gives, and counted toward its size. The question per entry is where their offer intersects ours, and whether the intersection is growing. Recorded as a market signal and read into the market lens (§2.6). The system does not score it on the threat axis, because a platform rarely acts against us. A threat score the operator sets on a group 5 entry is kept and shown like any other.

**Genuinely eventful, the groups 2 to 4 inclusion bar.** Group 1 is always included, eventful or not. An adjacent, partner or emerging competitor enters an output for the window only on a dated, observable change that clears the eventfulness bar. A restated claim, a cosmetic rebrand with no strategic shift, or mere presence in search with no observable change behind it never clears it, at any setting. The bar is one operator setting, the eventfulness bar in `configuration.md`, default material:
- **any:** any dated, observable change. Highest volume, most noise.
- **material (default):** a dated, sourced instance of any corporate event in §2.5 (funding, acquisition, partnership, integration, senior hire, ownership change, a substantive positioning change), a shipped or announced product feature, a pricing or packaging change, a named customer win or loss, or a regulatory action.
- **threat:** a strict subset of material, a material event that directly targets our buyers or raises the competitor's standing profile threat score to High (4 or 5). A single run scoring one event high does not by itself make it threat-level. Lowest volume. The levels nest: any contains material contains threat.

This one bar governs competitor-attributed inclusion and movement: the weekly scan, Competitor pulse and Three things, the monthly review, the profile changelog, and a flash edition. It does not gate the topic passes (This week in AI, Regulation watch) or the Follow-up tracker, which keep their own noise floors, so a cross-cutting topic finding or a tracked signal is never silently dropped by the bar. A skill reads the level from `configuration.md` and names the level it used.

**AI-native flag (cross-cutting).** A company can be AI-native and any group. Criteria: AI is the primary differentiator (not a feature), the pitch is doing the job with less human effort than the incumbents, and no established track record comparable to group 1.

**Escalation rule:** Any adjacent, emerging or AI-native company named in a prospect conversation triggers a human gate review before group change.

**Prospect-named unknowns trigger a profile.** Any company named in a prospect conversation that we do not already track gets a profile setup run, before and regardless of the group review. Previously a negative group review made the signal vanish. The profile is the record that it was named at all, and the name also lands in the market lens.

---

## 2. Research schema, two layers

**Layer 1, What they say.** LinkedIn company page, press releases, product pages, website. Scanned weekly, feeds the digest.
**Layer 2, What they actually do.** G2, Capterra, TrustRadius, Gartner Peer Insights, help center, job postings, employee LinkedIn posts, public company registers. Scanned monthly, feeds the reality check. Source types and their cadences live in `evidence-registry.md`; the addresses themselves live in the Evidence Registry database named in `configuration.md`.

### 2.1 Recency filter, mandatory

**Only review/comment evidence dated within the current reality-check window counts as a new signal.**

- A G2, Capterra, or employee post must carry a visible date. If the date falls inside the current cycle (the period since the last reality check), it is a new finding.
- If a review or post is undated, or dated outside the current window, it does not get presented as new. It either (a) already belongs in the standing profile as established baseline evidence, or (b) is discarded as too old to be a signal.
- Never present old evidence with fresh-sounding language ("users report...") without the date attached. Every Layer 2 citation includes its date.

Why this matters: without a recency filter, an old review can read as if it happened this week, inflating the sense of new activity and eroding trust in the reality check over time.

*One exemption, corporate events, see §2.5.*

**Defining the window.** The recency filter needs a window, and the window is defined here rather than in whichever skill happens to need it.

**Every watch-list item carries its own time window.** The window applies to any item on the watch list, not only regulation dates. It is written as timestamps with a time zone, and an item outside its window is not scored, however it is worded. Regulation dates need the official source, or two independent ones; a single secondary source is recorded as 🟠 Reported.

**The window runs from where the previous window ended to the moment this research run starts.** Anchoring it to the previous end rather than to the run date is deliberate: contiguity then holds by construction, and it survives a run that slips by a day or two. In the normal weekly rhythm this produces a Tuesday to Monday window, but that is the usual result, not the rule.

**The first run has no previous window to anchor to.** It uses the recency window, an operator setting defaulting to 12 months. Every run after anchors to the previous window's end as above, so the steady-state window is simply the run's own cadence: a weekly digest reads the last week, a monthly check the last month.

**An explicit window in the run's prompt overrides the computed one.** If the operator asks for a different reach for a given run, that request wins, and the output states the window it actually used.

- No gap and no overlap with the previous window, ever. If a run slips, the window stretches; it does not shift.
- The window applies to the **event date**, never to when someone wrote about it, covered it or promoted it. Third-party coverage, analyst commentary and vendor promotion of an earlier event are all out of window if the event is.
- **One carve-out, first public disclosure.** Where a source reveals something that was not previously public, the disclosure is the event. An analyst report published this week that benchmarks work done months ago is in window for what it discloses, and out of window for the work it describes. Worked example: an analyst benchmark published this week, built on evaluations done months earlier. The evaluations are old; who the benchmark includes and leaves out is new on the day it appears.
- **Undated is out of window.** It cannot be a candidate for a headline finding. It becomes standing evidence on the profile, or it is discarded.
- Corporate events keep their §2.5 exemption as standing evidence, but an out-of-window corporate event cannot be a headline candidate.
- Where a run covers more than one window's worth of time, the output says so in its opening line.

**Any process that splits research from publication carries a blind spot** between the two, and should say so rather than let a reader assume the window runs to the publication date.

### 2.2 Source honesty, mandatory

**Every claim is tagged with who said it, not just how certain we are.**

Two tags, always both present:

**Origin tag:**
`[Self-declared]`, the competitor's own words: press release, website, product page, sponsored/incentivized review
`[Independent, verified]`, a third party with no incentive to make the competitor look good: organic G2/Capterra review, analyst report, journalist coverage, named customer quote outside the competitor's own site, public company register

**Relayed announcements.** A trade outlet or a wire that reports a company's own announcement, release or quotes is `[Self-declared]`, cited under the outlet's name. It is `[Independent, verified]` only when the outlet adds its own reporting: a named source outside the company, figures the company did not give, or a check it ran. A page that relays an official body's own release, such as a regulator or a legislator, is `[Independent, verified]`: the body has no stake in how a competitor looks. A news agency or newspaper story is journalist coverage, so it is Independent, unless it only reproduces the release. The quotes inside it stay the company's words. Example, fictional: a trade site reposts a software company's launch release with its quotes and nothing else, so the finding is `[Self-declared]`, cited under the trade site's name.

**Link:** whenever the source is public and linkable, the citation includes the URL. If no link is available, say so explicitly rather than omitting it silently.

**Format:**
`[Independent, verified], source name, dated (URL). Claim/finding text.`
`[Self-declared], source name (dated if known). Claim/finding text.`

Why this matters: an old certainty-only scale answered "how sure are we this is true" but silently conflated a press release with a G2 review, both could land as high-confidence. Origin and certainty are different questions. A self-declared claim can still be well-sourced; an independent claim can still be thin. Both dimensions need to be visible, not merged into one number.

**Check the incentivized flag before citing any review count.** A vendor-solicited review base is Self-declared, not Independent, regardless of how many reviews it holds.

**Certainty grades still apply, as a second, separate signal:**
Confirmed, high confidence this is accurate, regardless of origin
Reported, credible but not fully verified
Inferred, our own read, explicitly stated as opinion

**Certainty covers the date too.** Confirmed needs the event date read on the item itself, or two independent sources. A date worked out from a bracket (absent at an earlier scan, present now), from a page address, or from a page's last-updated stamp is Reported. When the content and the date differ, the finding carries the lower of the two. A company's own dated announcement of its own launch is Confirmed as an announcement: whether it shipped is Axis 1, not certainty. Two pages that relay the same release, such as a trade outlet and a site that renders an official press release, count as one source. A date the profile or the Evidence Registry already marks as unreliable for that source is Reported. That note counts only when it is written there in words, names this source, and is quoted on the finding; a source's own printed date is never doubted from memory or habit. The note's home is the Notes field of the source's Evidence Registry row, which every run reads before tagging a date from that source. A note found only in the profile still counts, and the run's write plan copies it to that Notes field, so the next run cannot miss it. Such a note covers every date that source shows, the one printed on the page included, unless the note names an exception in words. The date becomes Confirmed again only when a second, independent source gives the same date. A licence decision is a regulation date, so §2.1 applies: one secondary source makes it `🟠 Reported`. Example, fictional: a help-centre article whose only date is its last-updated stamp is `🟠 Reported` for that date, even though what it says is clear.

### 2.2.1 The absence bar

**Absence is a finding, and it has to meet a standard before it is written as confirmed.** A single failed retrieval is evidence of a failed retrieval, not of absence.

**A guessed URL returning 404 proves the guess was wrong.** It proves nothing about the company. This has produced false absences more than once and it is the most common way the bar gets missed.

**The standard scales to what is being claimed**, because a flat number is wrong in both directions.

**Bounded absence**, a named artifact in a place that is authoritative for it. No G2 listing, checked on G2. No filing, checked at the register. **One authoritative path is sufficient**, and the path is named in the finding. A second path adds cost and no confidence.

**Unbounded absence**, a claim about everywhere. No documentation anywhere, no AI claim on their site, no pressroom. **Two independent access paths minimum**, both named, and the claim is written with its scope attached: *not found on their site or in search*, never *does not exist*.

**Where only one path was tried on an unbounded claim**, record it as `🟠 Reported` and name the path. Do not upgrade it to `✅ Confirmed` later without trying the second.

**Category-level absence beats company-level absence.** Where a source type turns out not to cover the category at all, record that once with its evidence rather than as an absence row per company. The alternative generates work forever and implies a listing we have no reason to expect.

### 2.2.2 Name collisions, the wrong company

**A perfectly sourced finding about the wrong company is still wrong.** Source honesty asks who said it. This asks who it is about, and nothing downstream catches the mistake: the citation is real, the quote is real, the company is not ours.

**Some tracked names collide with a louder namesake**, a near-identical spelling belonging to a larger company in another market, or a common word that returns unrelated businesses. An unqualified search returns the namesake, and the finding arrives clean, cited and about the wrong entity.

**The identifier goes in the query, not only in the record.** Where a name is ambiguous, every query for that company carries its unique identifier, a domain or a registration number, per the Search condition in `operating-rules.md` §10. `competitor-list.md` owns which names collide and what each one's identifier is. This rule owns what the run does about it.

**Verify before scoring, not after.** A finding on a colliding name is tied to the identifier before it reaches a sheet: the domain on the page, or the registration number on the record. A result that cannot be tied to the identifier is recorded as `🟠 Reported` with the ambiguity named, never `✅ Confirmed`.

**A name variant is the same company.** Where a company appears under more than one spelling, the variants resolve to the existing profile rather than opening a second one. The competitor list records the variant so a later run does not re-open it.

### 2.2.3 Reference changed, a company that changed identity

**A tracked company can change identity.** It is renamed, bought by another company, or its website now belongs to someone else. A run that treats the old name or website as permanent reports silence, or reports the wrong company.

**Signs of a change.** The registered website redirects to another company's site, or now shows another business. The company announces a new name, or is bought or merged into another company (a corporate event, §2.5), even when it still sells under its own name. Search finds the name only as a former name of another company. The new owner counts only when it sells to the same customers we do, or in the same category. Any other new owner, such as a private equity fund, a holding company or a company in another category, changes the owner, not the company we track: it is a corporate event (§2.5), recorded on the profile, and asks nothing. Every run that opens a company's website checks it for these signs. A sold company's own website often says nothing about its new owner, so the monthly check also searches every company's name, every group, with "acquired", "merged" and "renamed" over the review period, and over the gap since the last monthly check when one was missed. The weekly digest scans groups 1 to 4 every week, and reports a group 2 to 4 company only on a change that clears the eventfulness bar, which an acquisition does; the monthly check opens every profile.

**Look back once per company.** A sale or a rename can happen before a company is tracked, or before this check existed, and no later website visit shows it. So the first weekly digest or monthly check that finds a company with no Identity look-back row in the Evidence Registry (`docs/data-contract.md`, Run memory) searches its name with "acquired", "merged", "renamed" and "formerly" over the past 12 months, whichever group it is in. That row keeps the look-back, done or found, dated, so it runs once per company. A look-back whose search could not be read writes no row, so the next run tries again. It runs on the first run after setup, after this check is added, and for each company added later. A change it finds is handled like any other sign, below, even when it falls outside the window, and when it is dated before the window, the decision line says it was found late. Its date stays the date of the change.

**Re-check in the same run, before scoring.** On any sign, open the registered website, then search the name with "acquired", "renamed" or "formerly". Record what was found, with its source and date: the new name, the buyer, or the website's new owner. When no date can be found, use the date of the earliest source that shows the change, as "by [date]". A finding that cannot be tied to the company's current identity is `🟠 Reported`, per §2.2.2. A company whose identity changed is never reported as quiet. A website that now belongs to another business leaves every query at once, before any answer: the run searches the name with its qualifier from the competitor list.

**One decision per company.** When several changes meet, one decision covers them, in this order: bought, then renamed, then website lost. A sale to an owner that does not count is not a decision, so a rename or a lost website at the same time is still asked. A company renamed and bought gets the bought decision, and its new name is kept as a former name. A company renamed with a new website gets the rename decision, and using the new name also replaces the website. The operator decides; the run never applies a change silently. Content documents change only on the operator's yes, with the changed lines shown. The website's checked date in `competitor-list.md` is written whenever the operator confirms that line, at setup or with a reference changed answer.
- **Renamed.** The new name becomes the name, and the old one is kept as a former name, so a later run resolves to the same company. The profile is renamed in place, and its Evidence Registry rows and read layer addresses follow the new name.
- **Website lost.** The old website is kept as a former website. The operator gives the new website, or removes the company: it leaves `competitor-list.md`, and its profile and registry rows are kept as history and no longer scanned.
- **Bought.** Two ways, the operator's choice, set in `configuration.md` (Absorbed competitors). Neither is applied without an answer: the question marks no option, and no answer keeps the company as it is. When it is not yet chosen, the first bought company asks, and the answer is written there as the setting, with the changed line shown. A buyer not yet on the list is added to the bought company's group, on either path, with a new profile created from the bought company's fields.
  - **Merge into the buyer.** The bought company's signal history rows move to the buyer's profile, each kept with its date and labelled with the former name. Its name and website are kept as former names of the buyer. Its registry rows move to the buyer; a row whose source the buyer already has is kept once, as the buyer's row, with the other row's notes added. Rows of Source type `System check` stay as they are (`docs/data-contract.md`, Run memory). One profile and one group from the merge date: of the two companies' groups, the one with the lower number, since the bought company's threat carries over to the buyer.
  - **Keep both, linked.** Both profiles stay. The bought one is marked absorbed into the buyer in `competitor-list.md` and on both profiles, each naming the other. It keeps its registry rows and its group until the operator moves it, and the buyer's sources may carry its live path.

**Asked once per sign.** An answer of keep as is is one dated line under Your answers in `configuration.md`, naming the company and the sign. The same sign is not asked again; a new kind of sign, or a change that differs from the one in that line, asks again. The date a sign is seen never counts as new.

### 2.3 Talk vs implement verdict

Talk, positioning, visibility, advisory, announcement with nothing shipped
Implement, a real product or process change, evidenced

### 2.4 The reality check gap format

[Their claim], origin tag, source (linked), certainty
[What evidence shows], origin tag, source (linked), certainty
Verdict: Talk or Implement

**The five founding rules:**
1. Separate the claim from the evidence, never blend into one sentence
2. Tag origin and certainty for each side independently
3. Apply the talk-vs-implement verdict once both sides are gathered
4. Find the gap, that divergence is the actual insight
5. State what the gap means for us specifically, not just that it's unverified

### 2.5 Corporate events

A corporate event is a change to the company itself rather than to its product or its claims: **funding, acquisition, partnership, integration, senior hire, ownership change.**

**Why they are captured separately.** These are the hardest evidence of where a company is actually committed, because each one costs money or people. A press release states an intention; an acquisition is an intention already paid for. Captured as prose in a changelog they become unreadable within a cycle, which is why they carry a type.

**Where they live.** The Signal history table on the competitor profile, all groups, typed in the Type column. Same table as every other signal, so there is one shape per section. Full format: `competitor-profile-template.md`.

**Recency filter.** §2.1 applies to the reporting of an event, not to the event itself. A funding round from eleven months ago is not a new signal, but it is legitimate standing evidence and belongs in the table with its own date. This is the one place the system looks back further than a cycle, and it does so because commitment compounds where a claim does not.

**Source honesty.** §2.2 applies unchanged. A company announcing its own acquisition is Self-declared. A company register or a filing is Independent.

**Every row carries Talk or Implement, corporate events included.** The run judges each corporate event when it writes the row. It is Implement when it is in effect: live, closed, signed and running, or the person already in the role. It is Talk when it is announced for later: planned, pending, signed but not started, or a letter of intent. A partnership or an integration is Implement only when a source shows it working, such as a live connector, a joint product on sale or customers using it. A partnership only announced or signed is Talk. A row is judged on what is known when it is written or graded. A deal announced as pending and since closed is Implement. When the source does not say, it is Talk. A corporate event is still never scored on threat (§3): its Threat cell stays empty.

**Positioning is the seventh type.** A change to how the company categorises itself, sourced from the press descriptor or the standing boilerplate, is typed Positioning. It is Talk: it is how the company describes itself. Full method: `competitor-profile-template.md`.

**Event is a kind of signal, not a corporate event.** A moment the company stages or takes part in to show or explain something, such as a webinar, a summit, a demo day, a launch event or a talk at a conference, is typed Event. The row is the moment itself. It carries a grade like a Signal: Implement when the moment shows the thing working, such as a live product demo, and Talk otherwise. A feature released at the event is its own Signal row, on the same day, and counts as the same step (§2.10). An Event is scored and gated like a Signal (§3). It is captured so a story can tell its steps apart.

**Who captures them.** The monthly reality check, on every profile, per the all-group rule in `operating-rules.md` §7. `operating-rules.md` §9 still applies: any skill that discovers one writes it to the profile in the same session.

### 2.6 The market lens

Every research object in this system is company-indexed. That makes category-level questions unanswerable: what is converging on us, what is becoming commoditised, what buyers are starting to want. The market lens is the reading pass that answers them.

**It is a reading pass, not a scan.** It runs monthly, over evidence the reality check has already collected. It never triggers its own research.

**Five inputs, all already collected.**

*5 · Alternatives, per §1.* The platforms the category sits on top of or gets absorbed into. The question per entry is where their offer intersects ours.

*Regulatory movement itself*, not competitor signals on it. Adopted, delayed, amended, consultation opened or closed, enforcement date reached. Sourcing and scope: `watch-list.md` Topic 2.

*Unattributed losses, read as buyer behaviour.* A loss that names no vendor still names a want. The CRM is already the permanent store; what was missing was the reading.

*Who owns whom.* The sales, mergers and renames of tracked companies found this month (§2.2.3), every new owner included, investors too, and the companies tracked companies bought (§2.5). Read together, they show where the category is consolidating.

*Prospect-named companies we do not track.* Per §1 these now trigger a profile, and they also stand as a market observation regardless of the group outcome.

*Companies in your space are not an input.* A company found by search and not confirmed by the operator (§1.1) is read here as a market observation when the evidence already collected mentions it. It never becomes a group candidate through this pass.

**Two blocks, never merged.** Our theme watches, owned by `about-us.md`, are the company's strategy anchors. Anything observed that does not fit one of them goes in a separate block labelled *observed in the market, not ours*.

**No promotion rule.** A market theme does not become one of ours by appearing often enough. Counting appearances would let the market edit our self-knowledge. A recurring market theme becomes a Product conversation. Adoption is a strategy decision, made by a human, recorded in `about-us.md`.

**Trajectory without storage.** Each cycle's matrix carries a since-last-cycle column, read off the previous edition: Heating, Cooling or Unchanged, or New signal when no earlier edition holds the theme. Nothing new is stored to produce it.

**Where it is written.** The market lens section of the monthly review, drawn from the Theme Watch activity matrix in the working record. Both defined in `monthly-review-template.md`.

### 2.8 The bets pillar

**A bet is where a competitor is going, inferred from what they have already paid for.** The two scoring axes answer whether a signal is real and whether it matters. Neither answers direction, which is the question a product strategy needs.

**Three tags, all mandatory.**

*Evidence class*, what the bet is inferred from, ranked by how hard it is to reverse:

1. Acquisition or capital allocation, an intention already paid for
2. Shipped product, verifiable and in general availability
3. Hiring pattern, a standing function rather than one role
4. Partnership or integration, a commitment with someone else's name on it
5. Positioning change on the standing boilerplate, which changes only on a decision
6. Announcement with none of the above

*Conviction*, what they have actually spent to make it true. Money, headcount, an acquisition, a descriptor they now have to maintain everywhere. This is the tag that stops a press release counting as a bet.

*Distance from us*, measured against the directions and non-goals in `about-us.md`. Three values only:

- **On our path**, they are betting on something we are also betting on
- **Adjacent**, neither our direction nor a stated non-goal
- **Divergent**, they are betting on something we have explicitly chosen not to chase

Name the stretch in one clause. "Divergent" on its own tells a reader nothing.

**The exclusion rule.** A bet missing any of the three tags is excluded, not shown partial. A bet we cannot evidence, cannot show conviction for, and cannot place against our own direction is a guess, and publishing it as a finding launders the guess into a fact.

**Where distance cannot be answered because our own direction is silent, the silence is the output.** Log it as a gap for Product rather than inventing a position. The model never guesses our own strategy.

**One exemption, the open questions.** `about-us.md` records the questions Product has not settled. A competitor bet landing on one of those is **flagged, not scored**. Scoring it would grade a competitor against a position we do not hold. Raise it as evidence bearing on an open decision and stop there.

**Corporate events feed this pillar rather than being scored by it.** §2.5 captures them because each one costs money or people, which is exactly what the conviction tag reads.

### 2.9 Persona schema

**Schema only. The roles themselves are self-knowledge and live in `about-us.md`.** A fork inherits these seven fields with no company content inside them.

A persona is defined by seven fields:

1. **Role name**, the job title as spoken by customers, not a category we invent
2. **Side of the market**, only when your market has more than one side (for example buyers and sellers); left empty otherwise
3. **Product surface touched**, which parts of the product they actually open
4. **Job to be done**, what they are trying to accomplish, in their words
5. **What they are measured on**, how success is judged for them internally
6. **Chose or received**, did this person select the tool, or was it handed to them? This separates a buyer from a user and predicts whether ease of use or coverage wins an argument
7. **Where their voice appears publicly**, review sites, professional networks, forums, or nowhere at all

Field 7 is the hinge. It turns a definition into a collection instruction, which is why the persona layer must exist before any evidence is collected against it.

**Three evidence states, not two.** A field is *evidenced*, with a speaker count where it is thin; *empty by design*, where filling it would mean inventing it; or **tested and confirmed absent**, where the search was run and the thing genuinely is not there. The third is a finding, not a gap, and it must be distinguishable from the first two. A field marked absent carries what was searched.

**Evidence rules.** A role seen once is a hypothesis, not a persona. Contradictions between customers describing the same title are reported, not averaged. Any evidence base drawn from our own conversations carries a stated bias: it only contains people we already talk to.

**Archetype frictions are research questions.** Each archetype in `about-us.md` carries a key friction, evidenced from real users. For every documented friction, the standing question about a competitor is **has that competitor solved it**, and the answer is looked for in the Layer 2 sources that would show it: onboarding articles in a help centre, a permission model and, when your market has more than one side, a partner-facing surface or an invitation flow.

**A friction raises the threat score. It does not create a second one.** The theme watches score a signal against our strategy. A friction scores it against evidence that a real person is blocked. Both feed **the same Axis 2 number**, and a signal that a competitor removed a documented friction scores 4-5 whether or not it touches a theme watch.

This matters for a practical reason. Any output that ranks candidates mechanically by threat needs exactly one number to sort on. A parallel friction score would leave two numbers and no defined order, and the ranking would quietly become editorial. State the friction as the reason for the score, in the same line that carries the score.

A competitor removing a documented blocker is a threat whether or not it touches one of our anchors, and that is usually the sharper read of the two.

**This creates no new research layer and no new source type.** The frictions change what is asked of Layer 2, not where Layer 2 lives. When a friction changes in `about-us.md`, nothing here needs editing, which is the point of holding the rule here and the frictions there.

**Frictions do not become theme watches.** A friction is evidence about behaviour; a theme watch is a statement of strategy. Promoting one to the other would let audience research edit our strategic anchors, which is the same error §2.6 has a no-promotion rule to prevent. Adoption is a human decision, recorded in `about-us.md`.

**Until archetypes are defined in `about-us.md` for a given side of the product, no competitor evidence is collected against them for that side.**

### 2.10 Stories over time

**A story is what a company builds towards, told by its signals over weeks or months.** One signal says little about direction. Three linked signals show a company putting time and money behind one thing. A story is how the system reads a trend from what it already collects.

**A step is a Signal history row.** Three kinds of row make a story move:
- A claim, a Signal graded Talk. Often the problem the company says buyers have, or a feature it announces.
- An event, a row typed Event (§2.5). A moment the company stages to show or explain something: a webinar, a summit, a demo day, a launch event.
- A delivery, a Signal graded Implement. What shipped, even as a pilot or a beta.

**A problem the company writes about can open a story, once it is answered.** An article where the company describes a problem buyers have, such as suppliers who cannot answer a questionnaire, is not a step on its own. It becomes the story's first step when an answering step from the same company (below) answers that same problem. The run that records the answering step links the problem row back and gives it the story name. A problem row that nothing answers keeps an empty Story cell, and stays general thought leadership.

**What can answer a claim.** An answering step is any row that shows the company putting the claim to work: an event, a delivery, a partnership or an acquisition that brings or carries the thing, or the first customer the company names as using it. A partnership, an acquisition or a first named customer is a step in its own right, when it serves the same thing. Steps come in any order: a claim made after the delivery is answered too. A company that ships first and explains later is telling the same kind of story.

**A step moves the story forward.** It says, shows or ships something new about the thing. A claim counts when it names the problem or the promise that an answering step answers, so a claim is linked back once that step is known.

**What is not a step.** A row that moves nothing forward: a culture post, general thought leadership (a problem article counts only once answered, see above), an award that names no product, an update to existing documentation, a re-publication, a customer story after the first named one, our own scan or verification of them, and a deal they won or we lost, which is our own data. A Positioning row is read by the bets reading (§2.8), not by stories. An old row marked Undated is not a step. Such rows keep an empty Story cell.

**One row, one story.** A row that touches two things takes the story of the thing it is mainly about.

**One happening is one step.** Two rows about the same happening count once: a release and the trade press that relays it, a filing and the list that shows it, a funding round and the feature announced in the same release. Rows from one source on one day are one step. The rows keep the same story name, and the count takes one step for them.

**A story opens at its second step.** A row on its own is not a story yet, so its Story cell stays empty. When a later row is a step towards the same thing, both rows get the name, the earlier one included. Only then does the story get its Evidence Registry row. This keeps one-off signals out of the count.

**How wide a story is.** One story is one thing a buyer could buy or use: a feature, a service, an offer, or a way of working with suppliers or customers. Not a whole market, not a regulation in general, and not the company's strategy as a whole, which is the bets reading's job (§2.8). When in doubt, split: two narrow stories are easier to follow than one wide one.

**One name per story.** The name says what the company builds towards, in plain words and in our words, never in their marketing words. For example: *Label checks without asking suppliers*. Before naming a new story, read the company's existing story names, on its Signal history and in its Story rows in the Evidence Registry. A step that fits an existing story takes that name, exactly. Two names for one story is an error.

**A story becomes visible at its third step.** Before that, it lives only in the Story cell of Signal history, in the working record. From the third step, it shows on the profile's Stories section, it gets its record in the story list, and each new step shows in the digest. Below three steps, no reader sees it, so a run never reports a story that has not built.

**The operator can say a story is not one.** A story that becomes visible in a run is named once in the improvements message, at the level You decide when ready (`language-guidelines.md` M14): it already shows, and no answer keeps it showing. An answer of not a story is one dated line under Your answers in `configuration.md`: `- Not a story: [company], [story], [date]`. That story is not shown again, and its Story cells stay as they are.

**The story keeps its count.** Each story is an Evidence Registry row of Source type `System check`, Source `Story: [name]` (`docs/data-contract.md`, Run memory). The archive moves old Signal history rows, so the row, not the table, keeps how many steps a story has.

**An undated step takes the day a run first saw it.** A new row with no date holds that day in its Date cell, and What happened ends with *(undated, first seen)*. The clock of a story never waits for a date the company did not publish. An older row dated by month, quarter or year can still be a step: it keeps its date as written, and counts as the last day of that period (`scripts/archive-data.py` reads it the same way).

**A story across competitors.** The same story on two or more companies is a market story, when it is visible on at least one of them and has two steps or more on each. It keeps one name on every company: the name of the company whose first step is oldest. Every run that links a row to a story looks across companies first: before naming a new story, it reads the story names in the story list as well as the company's own. A row that is a step towards a story another company already tells takes that story's name, exactly. The monthly review still compares every company's story names, joins two names for one story under the oldest one, and names market stories in the market lens (§2.6).

**The story list.** Each visible story has one record in Stories (`docs/data-contract.md`; shape in `templates/story-template.md`): its name, one line, its status, its competitors, its step count and dates, and three short readings, a lede, an open question and what it means for us. The run that makes a story visible creates its record. Each run that adds a step to it, on any company, rewrites the record's derived fields and its readings, through the write plan. A company joins the record's competitors once it has two steps towards the story, when its `Story:` row is written. The signals themselves stay on the profiles, never copied. The `Story:` rows stay the source of the step count and dates: the record carries them as derived fields, which `scripts/check-data.py` compares with the rows. The Stories page is drawn from the list, never from anything written only into the page.

**Stories do not score.** A story moves no threat score and adds no candidate. The scoring rules (§3) read each signal on its own.

---

## 3. Scoring system, two independent axes

**A single relevance score conflates two different questions. They are separate and both must be visible.**

### Axis 1, Talk vs Implement (is it real?)

Talk, announced or claimed, nothing verified as shipped
Implement, verified as actually running, shipped, or live

### Axis 2, Threat level (does it matter to us?)

Independent of Axis 1. Scored against the theme watches. **The list is owned by `about-us.md` and is not restated here.** Read it there. A copy in two files is how the previous version came to hold nine themes while the scoring matrix used eleven.

**What a theme watch is.** A dimension of the company's strategy along which a competitor could cost it deals or ground: something buyers choose the company for, or a direction the company is betting on. It passes when it completes the sentence "If a competitor got better at ___, we would lose deals or ground." Setup asks for it in those words. It is not:
- a company, which belongs on the competitor list;
- a feature, which is one way a dimension is served (the dimension behind "one-click export" is how little work it takes to get data out);
- a topic to follow, which says what to scan for (`watch-list.md`), while a theme watch says what a found signal threatens;
- a value driver, which names the buyer outcome the company sells, while a theme watch names the ground a competitor could take from it, so one driver can carry more than one theme watch, and a driver the operator states as ground a competitor could take passes as it is;
- a buyer friction, which is evidence about behaviour (§2.9).

At least 3 are needed for a first digest (`operating-rules.md` §10.1); setup asks once for more after the third. The operator reads them as where a competitor could cost them deals. They change only when the strategy changes, and adoption of a new one is a human decision (§2.6).

High (4-5), Strikes at a core differentiator or theme watch, active deal, or ICP. Act now.
Moderate (3), Worth monitoring.
Low (1-2), Note and move on.

**The critical rule: a pure announcement (Talk) can still score 4-5 on threat level if it strikes at a core theme watch.**

Example: a competitor announcing a free plan for its entry tier is a high threat the moment it's said, waiting to see if they actually ship it before treating it seriously would mean reacting too late. Conversely, a fully shipped (Implement) feature can stay moderate or low if it's tangential to our segment.

**Display both axes together, always:** e.g. "Talk · High 4/5" or "Implement · Moderate 3/5", never collapse into a single score.

**A group of signals takes Talk or Implement only when its signals agree.** Anything that groups several signals (a Theme Watch row, a story, a summary item) carries Talk when all its signals are Talk, Implement when all are Implement, and none when they are mixed or carry none. When the page shows its threat, the run stores the group's score with it (such as High 4/5), so the page writes "High threat 4" and never a bare level. A page never mixes a scored level with an unscored one (`docs/design-system.md` R4, R5).

**Scoring triggers for Axis 2 (threat level):**
- Competitor signal on a theme watch (for example, price, ease of setup, coverage) → 4-5, regardless of talk/implement status
- Competitor ships something that removes a friction documented in the buyer archetypes → 4-5, per §2.9. Name the friction as the reason for the score
- Competitor publishes on a regulation we cover → 4-5
- Competitor publishes on a regulation we do not cover → 2-3 (gap signal, flag to product)
- Competitor AI signal striking a theme watch → 4-5
- Generic AI automation claims with no evidence → 2-3
- Competitor gets analyst coverage shaping enterprise shortlists → 4-5
- General thought leadership, culture, hiring content → 1-2
- Topic-specific triggers live with their topic in `watch-list.md`

**When more than one rule applies.** Take these steps in order. The first step that settles the finding settles it, so every scorer reaches the same number.

1. **Corporate event first.** A finding of a §2.5 type is a corporate event and is not scored, even where a topic's trigger names it. A topic line such as "consolidation 4-5" says how much weight the event carries in the market lens, not a threat number. Money a company commits to its own plan, such as hiring, a market or a product, is not funding: funding is money raised from outside. When one announcement carries both, split it. The plan or product is the finding that is scored and shown. The corporate event half is a write plan line only: it is the same announcement, so it never shows as a second candidate. A corporate event announced on its own is not split, and shows on the sheet as the weekly and monthly sheets say. Example, fictional: a company opens an office abroad with a local partner. The partnership is a write plan line; the market entry is scored and shown, and it is Implement, since the office is open.
2. **The topic's noise floor.** A finding under the noise floor of its topic is not a signal, whatever theme watch it touches.
3. **One topic per finding.** A finding belongs to the first topic in `watch-list.md` order whose scan line or trigger names it, unless a topic hands that kind of event to another, as in "recorded under Topic 2".
4. **The topic's own trigger.** When a trigger in `watch-list.md` matches and gives a number, it sets the band. A trigger with no number, such as "recorded in the market lens", sets no band: go on to step 5, or step 6 for a regulation. When a numbered trigger matches, the general triggers above do not apply to that finding: the operator wrote it for this exact case. When two triggers of the same topic match, the lower band wins, because a limiting condition such as "outside our markets" is written to hold a score down.
5. **The general triggers above**, only when no numbered topic trigger matches. When two of them match, the trigger about what the finding says wins over the trigger about its form: an article that argues a theme watch takes the theme watch trigger, not the thought leadership one. When no trigger matches at all, the finding scores 1, and its Why it matters says no trigger matched, so the operator sees it was weighed and not missed. Such a finding is left out of the Weight check (`operating-rules.md` §10.1): it neither passes nor fails it.
6. **Regulation that moves on its own**, with no competitor behind it, when its topic has no numbered trigger for it. Read the regulation coverage table in `about-us.md`:
   - Adopted, in force, or an enforcement date reached or moved, on a regulation we cover → 4
   - Any other formal step on a regulation we cover, such as a proposal, a provisional agreement, a consultation, or a listing for withdrawal → 3
   - Any formal step on a regulation we do not cover, or one the table does not list → 2

   Its Axis 1 grade is Implement once adopted or in force, and Talk before. It also goes to the Regulation watch and the market lens (§2.6), as before.

**A trigger matches only when the evidence states its condition.** "Outside our markets" needs the finding to say where the product is sold. Tools or customers named from one country do not say it.

**Within a band, take the lower number.** Take the higher one only for evidence of another kind: a lost deal that names this competitor on this ground, or a documented buyer friction (§2.9) that the finding removes. Name it next to the score. A theme watch or a second trigger never raises the number on its own, because the band already reads them.

Worked examples, all fictional:
- A scheduling software company on the competitor list announces a three-year plan to open offices in two new countries, in the same release as its funding round. Step 1 splits it: the round is a Funding row, and the expansion plan is the finding that is scored.
- A topic says "a direct competitor ships a feature our buyers ask for: 4-5" and "a launch only for a buyer we do not serve: 2-3". A competitor ships that feature, and its release names no buyer. Only the first trigger matches, because the second needs the evidence to name the buyer: 4.
- A national standards body opens a consultation on a labelling standard. The coverage table does not list it, no competitor is behind it, and the topic has no numbered trigger for it, so step 6 applies: Talk · 2.

**Visibility line:** [Company] was [very active / active] this [period]. They mainly talked about [theme]. A quiet or unconfirmed direct competitor gets a row under Other competitors instead (`digest-template-structure.md`, Stored forms).

**Signal classification:**

| Threat score | Classification | Flag | "What's for us" | Editorial gate | Follow-up tracker |
|---|---|---|---|---|---|
| 5 | Existential | Yes | Always (callout) | Always | Yes |
| 4 | Strategic | Yes | Always (callout) | Proposed | Yes |
| 3 | Watch | No | Never | Yes, in order | Yes |
| 2 | Context | No | Never | Weekly: only to reach four | No |
| 1 | Noise | No | Never | Weekly: only to reach four | No |

The gate column describes the weekly candidate sheet. The monthly check keeps its own five-candidate rule. Classification is driven by Axis 2 (threat) alone. Axis 1 (talk/implement) is always displayed alongside but never determines whether something gets flagged.

**Corporate events are not scored on threat (Axis 2).** They still carry Talk or Implement, like every row (§2.5). They are evidence of commitment, not a threat signal. Their weight is read in the market lens and in the profile changelog. They do not count toward the candidate total. On the weekly candidate sheet, the in-window corporate events of group 1 companies are shown after the scored candidates, and the operator can select them into the final three. Positioning rows are the exception: they go to the write plan and the market lens, never to the sheet. Corporate events of other groups go to the write plan and the digest's Competitor pulse.

**Follow-up tracker status:**
Escalating, threat score rose since last cycle, a Talk item became Implement, or a visible story gained a step (§2.10)
Still open, no change
Resolved, signal played out

Readers see two words only: Open (Escalating or Still open) and Closed (Resolved). An escalating row says what rose (`digest-template-structure.md`, Stored forms).

---

## 4. OKR signal tags

Max 3 per document. Only when: (1) connects to an active OKR, (2) implies a concrete action this week/month. Signal relevance only, never assign team ownership. OKRs live in `about-us.md`.

---

## 5. Employee list rules

**Group 1, direct:** top 10 scored on seniority (1-3) + LinkedIn activity (1-3), minimum combined 4. Tie-breaker: product/GTM over culture/HR.
**Every other group:** C-level only.
**Who decides:** the system chooses who to follow and tells the operator how many; the operator sees the list on request and can follow or stop following anyone. Only a person confirmed on a public source is followed; anyone else waits for confirmation.
**Storage:** Competitor Employee List database, related to Competitor Profiles.
**Review cadence:** full rescoring every 6 months.
**Monthly use:** scan tracked employees' recent posts, dated within the current cycle only, for reality-check-relevant signals (early product hints, hiring focus, team stability, sentiment, conference/analyst engagement, credibility checks, internal tooling reveals, tone shifts). Lightweight, no rescoring, just signal scanning feeding into the profile's evidence tables. Same recency filter applies (§2.1).

---

*v1.45*
