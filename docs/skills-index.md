# Skills Index
 
*The seven skills that run this competitive intelligence system: five workflows, a plugin check and the reply rule. Each has a corresponding skill file (SKILL.md) built for use in Claude, including Cowork. Full rules referenced by each skill live in `analysis-rules.md` (how a signal is judged), `operating-rules.md` (how the system runs: the gate, the workflow, the write plan, sufficiency) and `language-guidelines.md`.*
 
---
 
## Status
 
All seven are built as skills. Two of them, the Weekly Digest and the Monthly Reality Check, also run as scheduled tasks. The scheduled version researches and scores, then stops at the human gate. It writes the edition once you pick, in the same conversation. You post the short message yourself. **The gate behaves identically in both modes and is never skipped**, including in auto permission mode and including when the trigger message says to just run it.
 
**Cadence is not restated here.** It lives in `configuration.md`, which owns where things run and when. A copy in two files is how the two versions start, and this one already went stale once.
 
**Two skills now run as two runs in one conversation**, a research pass that stops at the gate and a later write pass in the same thread. The weekly digest and the monthly reality check both work this way. The split exists because a writing rule read hours before it is applied is a rule that gets dropped, so Phase 2 re-reads the writing layer next to the work it governs and states each file's version before drafting.
 
**No skill hardcodes a page ID, a folder path, a CRM field name, or a Slack channel.** Every object is found through the Data table in `configuration.md`, by path in the data folder or by title in Notion, and confirmed once (`operating-rules.md` §11). This is what makes the skills portable across computers and tools; a hardcoded ID from one workspace is meaningless in another.
 
**A skill changes configuration only on the operator's word.** It proposes the changed lines in `configuration.md` and writes them once the operator confirms in chat, so a configuration change is always visible.
 
**Every skill reads `about-us.md` first.** It is the lens every signal is judged through, and it owns the theme watch list the threat axis scores against, the regulation coverage status, the positioning vocabulary, the reader groups, the Product direction and non-goals the bets pillar measures distance against, and the buyer archetypes whose documented frictions raise that same threat score per §2.9.
 
**Four rules propagated across every skill, September 8, 2026.** The gate protocol, where partial agreement, modification, silence and ambiguity all resolve to still-at-the-gate and never to writing. The version-stamp attestation before drafting, taken from each file's footer, which is now the only stamp a file carries. The restate-before-write step, so a mis-route is visible before an artifact exists. And the bar on carrying method inline: window, absence bar, scoring, bets and frictions live in `analysis-rules.md` and are referenced, never restated.
 
**Section 1 was amended September 4, 2026.** A single mention of a company in passing makes it a profile, not a group placement. Moving a competitor to another group takes a demonstrable active evaluation, a lost deal, or the operator's own call (amended November 2026). Profile setup and the weekly digest both apply this.
 
## Where the skill files live
 
**The seven skills below are installed as a plugin bundle, not as user skills.** They sit
under the plugins path in the skills directory, alongside their plugin manifest. The user
skills path holds a different set entirely.
 
*Recorded September 4, 2026, after a verification pass read a stale copy at the user path
and wrongly reported the skills as un-updated. The exact path is environment-specific and
deliberately not hardcoded. What matters is that the plugin bundle is the live set, and
anything found at the user path for these skills is a snapshot rather than the source of truth.*
 
## The seven skills
 
### 1. Weekly Digest
 
**Trigger:** "run competitive digest", "run this week's digest"
**Mode:** two runs in one conversation, research then write, on the cadence in `configuration.md`, plus ad hoc.
**Human gate:** required, every run, on the top 3 selection: closes on a clear pick of three; a restatement only for a partial, changed or unclear reply.
**Reads:** `about-us.md`, `analysis-rules.md`, `operating-rules.md`, `language-guidelines.md` Parts 1, 2 and 4, `voice.md`, `competitor-list.md`, `watch-list.md`, `configuration.md`, the latest monthly review, the previous digest's follow-up tracker.
**Writes:** the digest page, then up to 3 short post options ready to paste in any chat tool, and one topic log row per watch-list topic through the write plan. Any corporate event or prospect-named company found is written to the profile through the §9 write plan at the end of the research pass, independently of the gate. A listed competitor with no profile gets a starter profile in the same plan, and the write pass builds the full profile of each competitor the edition names, then up to 3 more. Changed profiles are republished to each read layer in the write pass (`operating-rules.md` §11, Publishing profiles); on the first digest, they first reach it when you pick dig deeper on every competitor.
**Also owns:** the choice between a numbered digest and a Flash Report. A Flash Report replaces the digest only when the findings consolidate around one question, that question has a live business consequence, and the research is mission-depth. Named, not numbered, and it does not break the weekly sequence.
 
### 2. Monthly Reality Check
 
**Trigger:** "run monthly reality check", "run reality check for [month]"
**Mode:** two runs in one conversation, research then write, on the cadence in `configuration.md`, covering the previous calendar month, or the 30 days that end the day before the research pass if you set the monthly review window to rolling, plus ad hoc.
**Human gate:** required, on the selection of the key learnings that lead the review, three or fewer in a thin month, closing only on a restatement the user agrees to.
**Reads:** `about-us.md`, including the Product direction the bets pillar measures against, `analysis-rules.md`, `operating-rules.md`, `evidence-registry.md` for source types, `monthly-review-template.md`, `language-guidelines.md` Parts 1 and 3, `voice.md`, `configuration.md`, the Evidence Registry, Competitor Profiles, the Competitor Employee List, CRM lost-deal data.
**Writes:** every affected Competitor Profiles entry, all groups, through the §9 write plan at the end of the research pass, per the all-group rule in §7 and the always-true rule in §9, republished to each read layer in the write pass. Then, once the learnings are selected, **one monthly review** holding the things to remember, headed by their count, and the key learnings, the market lens and the working record in a toggle. Then 3 post options for the review and a tracker row.
 
*One page per month, not a pair of sibling pages. The Theme Watch activity matrix and the lost-deal table are sections inside the working record toggle, not separate documents.*
 
### 3. Competitor Profile Setup
 
**Trigger:** "set up competitor profile for [name]", or "update the profile of [name]" for a starter profile. Also run by the weekly digest for each competitor its edition names that has only a starter profile. Also triggered automatically by any company a prospect names that we do not already track, per §1, before and regardless of the group review.
**Mode:** ad hoc, once per new competitor, and run by the weekly digest for the competitors its edition names that have only a starter profile, then up to 3 more.
**Human gate:** required, on the name, website and group, closing only on a restatement the user agrees to. A competitor already on the competitor list needs no gate: the list holds its name and group. The leaders to follow are chosen by the system, confirmed on a public source only, and shown on request. A wrong group persists in a database with a rationale attached, which is why this gate carries the same protocol as the two cadence skills.
**Reads:** `about-us.md`, `analysis-rules.md`, `operating-rules.md`, `competitor-profile-template.md`, `evidence-registry.md`, `voice.md`, `configuration.md`.
**Writes:** a new Competitor Profiles entry, published to each read layer once validated, new Evidence Registry records including absent source types recorded with their search trail, the leaders it follows, confirmed on a public source.
 
### 4. Competitive Mission
 
**Trigger:** open-scope, e.g. "research Competitor X for the upcoming RFI"
**Mode:** always ad hoc, on demand, never scheduled by definition.
**Human gate:** scope clarification required if the request is vague, including depth per company and a stopping rule. Never fabricate your own side of a comparison; flag the gap instead.
**Reads:** `about-us.md`, `analysis-rules.md`, `operating-rules.md`, `evidence-registry.md`, `voice.md`, `configuration.md`, relevant Competitor Profiles entries.
**Writes:** a standalone page opening with a scope block, structure determined by the mission's own needs, or the Flash Report shape where the mission consolidates around one question. Anything new learned is written back to the profile in the same session.
**Also owns:** scoping before research. The question in one sentence, depth per company stated as a source count, a stopping rule agreed upfront, and the intended reader. A mission asking about direction uses the bets pillar in §2.8 rather than inventing a framing.
 
### 5. CI System Setup
 
**Trigger:** "set up competitive intelligence system"
**Mode:** Phase 1 once per company, first-time only. Phase 2 safe to re-run any time. Never scheduled.
**Human gate:** the entire skill is a human gate. Phase 1 reads before it asks, and nothing it read is written until the operator confirms it. Every Phase 2 item is shown and confirmed before creation.
**Reads:** for Phase 1, the files the operator attaches, then their answers to whatever is still missing. For Phase 2, `configuration.md`, `data-contract.md` and the shape references.
**Writes:** a new user's own About Us, Competitor List, Watch List and Voice, from their files and answers. Then the data folder, `competitive-intelligence/` in the operator's Claude project, in the layout from the Data table, created blank, `configuration.md` included. Then, only when Notion is a read layer or a backend, the blank Notion items it is used for. Writes `configuration.md` only after the operator confirms the lines shown.
 
*Phase 2 is not the same thing as confirming `configuration.md` on an already-populated workspace. If your content documents already exist with real answers, the first run of any of the other skills will skip straight to resolving the stores named in the Data table (`operating-rules.md` §11), rather than asking you to answer the Phase 1 questions again.*
 
### 6. Plugin check
 
**Trigger:** "run the plugin check"
**Mode:** ad hoc, after an install or an update. Never scheduled.
**Human gate:** none. It only reads.
**Reads:** the plugin's own `rules/` and `templates/` folders, to confirm they shipped with the plugin.
**Writes:** nothing. It reports what it opened, or "could not open".

### 7. Reply rule

**Trigger:** none. Claude reads it in every conversation about this system, during a run or outside one.
**Mode:** always on. Never scheduled.
**Human gate:** none.
**Reads:** nothing.
**Writes:** nothing. It sets how Claude replies to you. When a run has a set message for you, such as your pick list or a finished digest, Claude shows that message as written, with nothing added. Otherwise Claude puts the answer first, in a few short lines. Nothing for you to do.
 
---
 
## Known gaps in this layer
 
**Engagement analytics waits until posting is automated.** While the operator pastes each post by hand, no run reads reactions, replies or views, and the Digest Impact Tracker is filled by hand (`skills/weekly-digest/SKILL.md`, Analytics).
 
**Read-layer view counts are manual.** No read layer gives them to a run; Notion does not expose them through its API. They are never guessed.
 

## The repository, folder by folder

| Folder | What it answers | Do you edit it? |
|---|---|---|
| `your-workspace/` | Templates for who you are, who you watch, how you sound, where things live | No, setup fills your own copies in your project |
| `rules/` | How the system judges a signal and how it runs | No, the method |
| `templates/` | What shape each output takes | Only to change an output's shape or add one |
| `skills/` | The seven Claude Skills that do the work | No |
| `docs/` | How it works, how to set it up, what each skill and setting does, why it is built this way | No |
| `scripts/` | The data check every run uses, and checks for anyone changing the method or publishing a fork | No |

At the root: [`starter-prompt.md`](../starter-prompt.md) to try one research pass with no install, [`CONTRIBUTING.md`](../CONTRIBUTING.md) for the publishing rules, [`CHANGELOG.md`](../CHANGELOG.md), [`LICENSE`](../LICENSE).

### `your-workspace/`
| File | What it holds |
|---|---|
| `about-us.md` | Your category, value drivers (what buyers choose you for), theme watches, ideal customer profiles (ICPs), buyer archetypes (the roles inside a deal), product direction, loss patterns, positioning vocabulary, regulation coverage status, optionally who reads your outputs and what each reader needs, the lens every competitor signal gets judged through |
| `competitor-list.md` | Your competitor list, in its five groups, plus a corrections log |
| `watch-list.md` | The topic areas you actively monitor |
| `voice.md` | How your company sounds, read from your own material: register, words, one sentence close to your words. A layer on top of `language-guidelines.md`, never a replacement; empty means a neutral voice at full quality |
| `configuration.md` | Workspace-specific values (the data folder and where each object lives, the read layer, Slack channel, CRM lost-deal fields, scheduled tasks). Setup fills the data folder lines. The system fills the read layer once, with your answer to where the digest lives, right after the first pick. It fills the weekly scheduled task when Claude creates it, after you pick its day following your first digest |

These are templates. Setup writes your own copies into the data folder in your Claude project; you never edit the ones in the repository.

### `rules/`
| File | What it holds |
|---|---|
| `analysis-rules.md` | Who counts as a competitor and in which group, how research is done, how signals are scored, and how the market is read as a whole |
| `operating-rules.md` | The gate, how the skills work together, lost-deal data, how findings are saved to your profiles, sufficiency, data access, updates |
| `language-guidelines.md` | Voice, structure, formatting, and the symbols every document uses |

### `templates/`
| File | What it holds |
|---|---|
| `digest-template-structure.md` | The weekly digest page structure |
| `slack-message-template.md` | How digest and monthly review findings get distributed to Slack |
| `competitor-profile-template.md` | The structure for a full competitor profile, in a full version and a shorter one |
| `flash-report-template.md` | Structure for a single-topic special edition |
| `monthly-review-template.md` | The monthly review: what changed over the month, the market as a whole, and the evidence behind it |
| `evidence-registry.md` | Method only, what each source type reveals and how often to check it. Addresses live in your Evidence Registry, not this file |
| `read-layer-adapters.md` | How one output renders on each read layer, formatting only, same content |
| `page-kit/` | The code of every Claude page: styles, embedded font, icons and one snippet per component. The rules live in the design system page |

### `docs/`
| File | What it holds |
|---|---|
| [`using-the-system.md`](using-the-system.md) | How the week runs, your competitors, reading the outputs, sharing |
| [`setup-guide.md`](setup-guide.md) | Step-by-step install, first run and updates |
| [`faq.md`](faq.md) | The questions people ask most, and your data and privacy |
| [`glossary.md`](glossary.md) | Every word the system uses, in plain words |
| [`skills-index.md`](skills-index.md) | What each skill does, reads and writes |
| [`settings.md`](settings.md) | Every operator setting, its default, and the file that owns it |
| [`data-contract.md`](data-contract.md) | What the system stores, in what shape, and how skills read and write it |
| [`design-principles.md`](design-principles.md) | Why the system is built this way, and the rules for changing it |
| [`design-system.md`](design-system.md) | How every Claude page looks: tokens, the 44 components, the reuse map and which components each page uses |
| [`history.md`](history.md) | The change history of every rule, skill and template file and of the data contract, kept out of the files a run reads |

### `scripts/`
| File | What it checks |
|---|---|
| `check-data.py` | Every store in your data folder has the fields the data contract names, and new-form profiles and new editions hold what the contract asks. Old-form content is never failed. Each run uses it instead of opening every profile and tracker |
| `check-messages.py` | A captured run's messages to the operator follow the message rules M1 to M18, for the checks a count can settle; with `--skills`, so does every message block written in the skills, templates and rules, and with `--changelog`, so does every update headline. For anyone changing what an operator reads |
| `read-profiles.py` | Prints only the parts of each competitor profile a run reads, from the profile reading map. Each run uses it so the same data is read the same way |
| `check-release.sh` | No term from your private denylist appears in a file in the repo. Run it before you publish |
| `check-refs.py` | Every section reference resolves in the two rulebooks. For anyone changing the method |
| `check-templates.py` | No content block is duplicated across templates. For anyone changing the method |
| `page-kit.py` | Builds a self-contained Claude page from the page kit, or a gallery of every component to check a change |
| `page-version.py` | Tells whether a published page was built with the current page kit. Each run uses it before it writes to a page |
| `render-profiles.py` | Rebuilds the competitor profiles page from the stored profiles in the current page kit. Each run uses it when that page is older than the kit |
| `refresh-page.py` | Gives the digest page and the Stories page the current page design, every edition and story kept word for word. Each run uses it when that page is older than the kit |
| `migrate-profiles.py` | Renames old labels in the stored profiles to their current names, without changing what they say. Each run uses it before it reads the profiles |
| `check-words.py` | No method file says "moved" for what a competitor does, and no text puts the threat before Talk or Implement. For anyone changing the method |

### `skills/`

One folder per skill, each containing a `SKILL.md`, described in [The seven skills](#the-seven-skills). All seven install together as one plugin, which also carries the rules and templates, so every skill reads them from the same version.

The weekly and monthly skills ship a small shape-check script beside their `SKILL.md` (`weekly-digest/digest_check.py`, `monthly-reality-check/monthly_check.py`). Each checks that an output has the required sections and teams before it is posted, and the weekly one also that each part of the digest is in its stored form; it checks shape, not whether the content is right.

---
 
*September 8, 2026*
*September 8, 2026: cadence removed from this file and deferred to configuration.md, after the table here went stale against a changed schedule. The weekly digest and the monthly reality check both became two runs in one conversation. The gate protocol, the version attestation, the restate-before-write step and the no-inline-method rule propagated across all five skills. Buyer archetypes added to what About Us owns.*
