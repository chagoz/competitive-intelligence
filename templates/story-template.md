# Story Template

*The structure for one story in the story list, the data behind the Stories page. A story is defined in `analysis-rules.md` §2.10. This template names elements, never a surface's syntax: how each element is drawn on each read layer lives in `read-layer-adapters.md`, Stories page. The fields are listed in `docs/data-contract.md`, Stories.*

---

## What the story list is

**One file per visible story, across every competitor.** A profile tells one company's stories. The story list tells the market's: each story once, with every competitor that takes part in it. The Stories page is drawn from it, on every read layer.

**The file holds what the profiles do not.** The signals stay where they are: each one is a Signal history row on its competitor's profile, named in its Story cell. The step count stays on the `Story: [name]` rows of the Evidence Registry. The story file holds the fields a list needs to read fast, and the three short texts that only a story has. Nothing on the Stories page is written only into the page.

---

## Fields

Written as frontmatter, with these names.

| Field | What it holds | Where it comes from |
|---|---|---|
| Name | The story name, exactly as the Story cells and the `Story:` rows write it | The first run that makes the story visible |
| One line | What the competitors build towards, in one sentence of at most 20 words | Written by the run, rewritten only when the story changes direction |
| Status | `Growing`, `Quiet` or `Hidden` | Derived: below |
| Competitors | The competitor identifiers taking part, oldest first step first, separated by commas | Derived: each company with a `Story: [name]` row |
| Steps | The total step count | Derived: the sum of Steps N on its `Story: [name]` rows |
| First step | The date of the oldest step, as its row writes it | Derived: the oldest `first [date]` on its rows |
| Latest step | The date of the newest step | Derived: the newest Last checked on its rows |
| Last updated | The date of the run that last wrote the file | The run |

**Status.** Growing when the latest step is less than eight weeks before the run date. Quiet when it is eight weeks or older. Hidden when every competitor in it carries a Not a story line under Your answers in `configuration.md`: the file stays as history, and the Stories page does not show it.

**Derived fields are rewritten by every run that changes the story,** from the rows named in the table, so the list reads the same on every read layer. `scripts/check-data.py` compares them with the Evidence Registry.

---

## Body

Three sections, in this order, each one short paragraph. No section repeats a field.

| # | Section | Heading | What it holds |
|---|---|---|---|
| 1 | Lede | `## Lede` | What happened so far, in two or three sentences: who started, what the newest step showed |
| 2 | Open question | `## Open question` | The one thing the next steps will tell, in one sentence |
| 3 | What it means for us | `## What it means for us` | Why it matters to our company, in at most two sentences, read against `about-us.md` |

The three are written by the run that makes the story visible, and rewritten by each run that adds a step. They are readings, so they follow `language-guidelines.md` like any reader text, and they cite no signal that is not on a profile.

---

## What the Stories page draws from it

| Page element | From |
|---|---|
| Story name and one line | Name, One line |
| Competitors | Competitors, each shown by its profile's Name (never the identifier), with its Threat score, each linked to that profile's own address |
| Signal count | The rows the strip and the Signals list draw, plus the moved rows they name, so the count is what the page shows. Several rows about one happening are one step but each one a signal here. A story never has more steps than rows: `scripts/check-data.py` names one as `TO LINK`, and the run's plan fixes the data (`skills/weekly-digest/SKILL.md`, Step 7) |
| Strip | The live Signal history rows whose Story cell carries the name, in the last six months before the run date, one box per month, oldest first, then one Before box for every older row. One dot per row, in the colour of that row's own Threat; a row with no Threat gets a grey dot. Each box names its month and its count by threat, such as "October 2026 · 2 High threat" |
| Status | Status |
| Signals | Those rows, newest first: date, competitor, title (what happened when the row has no title), Talk/Implement, threat, source. Every signal shows its Talk or Implement, company events included (`analysis-rules.md` §2.5). Rows the archive moved are counted, not listed, in one line worded `3 older signals count toward this story but are not listed here.` (`1 older signal counts toward this story but is not listed here.` for one). With no row to list, the part is left out, never explained |
| Competitors in this story | Competitors, each by its profile's Name, linked to that profile's own address, with its Threat score, its signal count and Over time: a small strip holding only that competitor's rows. Over time sits inside this table, never as a separate block (`docs/design-system.md`, L4) |
| Lede, Open question, What it means for us | The body |
| First and latest step dates | First step, Latest step, as stored |
| Scan date | The newest run record, said once in the page's system row |

**Each story has its own address,** so a link to a story opens that story (`read-layer-adapters.md`, Stories page). Section subtitles on the page are fixed by the read layer and never stored in the file. Nothing on the page is written by hand: every signal comes from a Signal history row. The page never names the store's own tables, columns or rows (`language-guidelines.md`, Never on a page; checked as R8).

**Not a story.** A competitor with a Not a story line for this story is left out of the page's Competitors and Signals, and out of the strip. Its rows keep their Story cells.

---

## Example

Fictional, for the shape only.

```
---
Name: Label checks without asking suppliers
One line: Competitors check product labels from public data, so buyers stop sending supplier questionnaires.
Status: Growing
Competitors: inkhaus, sorrel
Steps: 7
First step: 2026-03
Latest step: 2026-11-26
Last updated: 2026-12-01
---

## Lede

Inkhaus wrote about supplier fatigue in March, showed label checks in a webinar, then shipped them in May. Sorrel followed with a partner that reads labels in November.

## Open question

Whether a second competitor ships the checks inside its own product, not through a partner.

## What it means for us

Buyers who tire of questionnaires now hear of a way out. Our supplier answers stay the deeper source, but we no longer own the easy one.
```

---

*v4*
