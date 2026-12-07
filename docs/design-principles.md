# Design principles

*Why the system is built the way it is. Read this before you change a rule, a template or a skill, so your change keeps what makes the system forkable and trustworthy. Most of these rules were learned the hard way in real use, not designed in the abstract.*

---

## What the system believes

- **Intelligence belongs to every department**, not to one desk or a boardroom.
- **The operator is an editor in chief, not an analyst.** The system carries the research; the human operator selects and validates.
- **Evidence over claims.** A build outweighs an announcement, however loud the announcement is.
- **Rhythm over reports.** Value compounds through cadence: a short weekly read beats a long quarterly study nobody opens.
- **One shared read, not one per team.** Every department reads the same intelligence, because a shared read is what lets teams talk to each other. Relevance per team comes from naming who it matters to, not from separate versions.

## Remove effort, keep judgment

The system does the work that costs time: reading, searching, dating, drafting, remembering. The human operator does the work that needs judgment: deciding what matters and to whom.

- **The operator is the editor in chief.** They decide who is a competitor and which are direct threats, where a competitor could hurt them, which signals lead each edition, and who it is shared with. They bring the insider knowledge the system cannot find: sales conversations, lost deals, what teammates need.
- **The system is the researcher and the memory.** It reads, searches, drafts, keeps every competitor's history and learns from each run. It proposes, flags and explains. It never decides for the operator.
- **The gate is never skipped.** Scheduled runs research and score, then stop at the human gate. No edition and no message goes out without the operator's choice.

## A gap shows as a gap

An empty result means nothing if the system never looked in the right place. Before anything reaches the gate, the system checks that it searched the right places, found enough candidates to choose from, and can rank them against what matters to you. When a check fails, the diagnosis follows a fixed order: the setup first, then the search, and only then the market. A thin week is never reported as a quiet market without that check.

The full rules are in `rules/operating-rules.md`, the sufficiency section.

## Every piece of content has one home

No file restates content another file owns; files reference each other instead. This is what makes the system forkable in the first place. The rule broke more than once in real use before it was written down: a theme watch list drifted between two files holding different counts of the same list, brand voice rules got duplicated across two more, and a database schedule got restated in three separate files and went stale in two of them.

| Content | Owner | Everything else |
|---|---|---|
| Who the company is, category, value drivers, ICPs, buyer archetypes, product direction, loss patterns | `about-us.md` | References |
| The theme watch list | `about-us.md` | References by name, never restates |
| Your regulation or standards coverage status | `about-us.md` | References |
| Positioning vocabulary, the terms that carry your position: category name, how you describe your AI | `about-us.md` | References |
| Company voice, how you sound: register, every say and never-say word rule, tone toward competitors | `voice.md` | References |
| Who reads your outputs, and what each reader needs, when you add it (an optional item in its last section) | `about-us.md` | References |
| Who you compete with, and in which group | `competitor-list.md` | References |
| What topics you watch, and how they're scored | `watch-list.md` | References |
| How research is done, scored and classified | `analysis-rules.md` | References |
| How the system operates: the gate, the workflow, the write plan, sufficiency | `operating-rules.md` | References |
| Writing craft, formatting, the symbol system | `language-guidelines.md` | References |
| The shape of each output | The matching template file | References |
| Where things live in your workspace, and your schedule | `configuration.md` | References, never hardcodes |

**Positioning belongs to About Us, craft belongs to Language Guidelines.** "Groundline's AI checks every claim before it goes live" is a position. "Describe what the AI does rather than echoing hype" is craft. When a rule could sit in either, ask whether a different company forking this system would keep it. If yes, it's craft.

**Where a file needs content it doesn't own, it names the owner and stops.** A reader who needs the detail opens the owner. A copy is how two versions of the truth start.

## Your data, in files you own

The source of truth is a plain data folder in the operator's Claude project, in open formats: markdown and CSV, which the operator can export at any time. No tool is load-bearing. A Claude Doc, a Claude Artifact, Notion or a shared file are read layers on top of the data, chosen by the operator, and switching between them never touches the data. The contract every skill follows is in `docs/data-contract.md`.

## No hardcoded IDs, anywhere

Every skill and every document refers to objects by folder path or by title, never by a tool's internal ID. The first time any skill runs, it resolves what it needs and shows what it found. When a path or title does not resolve, it stops and names the fix.

**The human owns the configuration.** A skill changes `configuration.md` only on your word: it shows the changed lines, and writes them once you confirm in chat. So a configuration change is always visible, and always yours.

## Keeping the layers in step

Five rules for anyone changing the method.

**Skill files are reconciled last, never first.** A skill describes the rules; rewriting it before the rules have settled guarantees a second pass. In one real rework, all five skills were rewritten in a single sitting and three of them were wrong within a day, because the rulebook kept changing underneath them mid-rewrite. One line was actively harmful: a skill telling a run to block on an input that had already arrived.

**A document change that names a database field isn't done until the database has the field.** In the same rework, a reference file declared several new source types and a new check cadence one morning, and the live database knew nothing about it until someone checked that afternoon. The document is not the system. Changing the method and changing the store are two pieces of work, and only doing the first leaves a rule nothing can execute.

**A rule carried inline in a skill is a rule in the wrong place.** If a skill needs method the rulebook doesn't have yet, that's a sign to write it into the rulebook, not to hold it locally and mark it pending. Pending migration is exactly how a theme watch list can end up existing in two files with two different contents, each one edited without the other in view.

**One version stamp per file, in the footer, never a second one in the header.** In the same rework, most reference files had drifted between a header stamp and a footer stamp, one of them by several versions, because footers got bumped on every edit and headers never did. The footer is the stamp because two other rules already point at it: the one-authority-date rule in the profile template, and the version attestation the weekly digest requires before drafting. The change notes do not sit with it. They live in `docs/history.md`, because a run reads the rules, the templates, the data contract and its own skill each week. It has no use for their past.

**A status fact restated outside its owner will drift, and it doesn't matter which file does the restating.** `configuration.md` owns database detail and scheduled task cadence. In real use, three separate files each independently restated a piece of that, a skills reference file, a running-status file, and the README's own status section, and each went stale at a different time over the same underlying fact. Found three times, independently, because each fix addressed the instance rather than the pattern. Written down so the next occurrence is recognised on sight.

## Nothing that identifies a real organisation

Every example uses Groundline, the invented demo company. Before publishing, the release check fails if any term from your private denylist appears in a tracked file: your company, people, customers and competitors. It catches only what the denylist names. Two exceptions concern the author: the copyright line in `LICENSE` names the author in full, and the README footer shows the GitHub handle. The full rule is in `CONTRIBUTING.md`.

---

*v1.3*