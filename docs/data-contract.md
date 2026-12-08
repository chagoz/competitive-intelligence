# Data contract

*What the system stores, in what shape, and the four operations every skill uses on it. The contract depends on no single tool: a backend is anything that can carry these objects and these operations, and the tools it names are options. How a skill applies it lives in `operating-rules.md` §11. Scoring, grouping and every other method rule live in the rules files, not here.*

---

## Two layers

**The data.** The facts the method reads and writes, raw and unstyled. Every object has a data form, it is portable, and it is the source of truth. Only the operator and the system use it. It is what you keep if you leave a tool, and what you hand over if someone else takes over the operator role: export the folder and they start from the same data anywhere.

**The read layer.** Where every other reader reads: a refined, rendered version of the outputs on a touch point the operator chooses, plus the engagement it gathers. Declared in `configuration.md` once the operator first shares an edition, because readers never read the data folder. Four are supported, listed under Read layers below, and an output can be published to several. Switching or adding one never touches the data, but past editions stay where they were published.

## Where the data lives by default

The data folder: `competitive-intelligence/` in the operator's Claude project, plain markdown and CSV files that setup creates.

- **Formats, not location, keep the data yours.** Every file is plain text the operator can export and take anywhere, whatever tool reads it.
- **Scheduling.** Scheduled tasks created in the project run in the cloud and reach the data folder with the computer off.
- **Reads and writes.** A file is read whole, by its path, never through a knowledge search. A file the system wrote is replaced in place. A file uploaded by hand cannot be replaced, so setup creates every data file itself, and two items at one path stop the run with a question.
- **Changes the operator makes.** The content documents and `configuration.md` change only after the operator confirms the change in chat, with the changed lines shown.
- **Size.** A project holds about 10 MB of text: on 27 November 2026, 826 kB of data in this layout used 8% of a project's capacity. A real workspace grew by about 50 kB a week, estimated from its data after 19 weekly runs, so that is several years of weekly runs.

Notion can still be the backend for any object, and backends can be mixed per object, so moving between them is never forced in one go.

## The data: two kinds

**Document.** A single named body of text in markdown. Operations: find, read, write.

**Collection.** A set of records sharing a shape, each with a stable key. Operations: find, read (optionally filtered), append, update by key.

A key is a stable, human-meaningful handle, never a backend's internal ID.

## Catalog

| Object | Data form | Key | Published to the read layer as |
|---|---|---|---|
| About Us | Document | name | not published, an input |
| Watch List | Document | name | not published |
| Language Guidelines | Document | name | not published |
| Voice | Document | name | not published |
| Configuration | Document | name | not published |
| Competitor List | Document | name | not published |
| Competitor Profiles | Collection | competitor identifier | profile page |
| Evidence Registry | Collection | company + source | not published |
| Competitor Employee List | Collection | company + person | not published |
| Weekly digest | Document, dated | edition date | digest page |
| Flash report | Document, dated | edition date | flash page |
| Monthly review | Document, dated | month | monthly review page |
| Mission report | Document, dated | mission name + date | mission page |
| Slack post | Document, dated | edition date | the Slack message |
| Digest Impact Tracker | Collection | edition | not published |
| Digest Actions | Collection | edition + action | not published |
| Read layer addresses | Collection | output + edition + read layer | not published |
| Topic log | Collection | run date + topic | not published |

Content documents (About Us, Watch List, Voice, Configuration, Competitor List) live in the data folder. The system changes them only after the operator confirms the change in chat, with the changed lines shown. Language Guidelines is method, shipped read-only in the plugin, and the Data table names it with the backend `plugin`. Configuration is found at its fixed path in the data folder, since it is the table and is never looked up through itself. The method writes collections and outputs through the write plan (`operating-rules.md` §9). Reactions, comments and views exist only where people read: the read layer captures them and the Digest Impact Tracker logs them.

## Fields per collection

- **Competitor Profiles:** Name, AI-native, Category, Evidence sources, Last updated, LinkedIn, Talk/Implement, Threat score, Group, Group rationale, Tracked Employees, Website. Derived fields, written by every run that changes the profile and never required for a profile to be well shaped: Latest signal on, Latest signal, Latest signal graded (`templates/competitor-profile-template.md`, The profiles hub). A profile's frontmatter keys are these names, or the same names in snake_case (`talk_implement`); the checks read both. Body sections, not fields: At a glance, Changelog since last scan, Bets reading, What they claim, What they actually do, Signal history, Working record.
- **Competitor Employee List:** Name, Company, Role, Seniority score, LinkedIn activity score, Combined score, LinkedIn URL, Last reviewed.
- **Evidence Registry:** Source, Check frequency, Company, Last checked, Notes, Priority, Source URL, Source type. Source is the record's name; the key is Company plus Source.
- **Digest Impact Tracker:** Digest, Actions, Actions logged, Age at read (days), All-time comment reactions (read layer), All-time commenters, All-time distinct reactors, All-time page comments (read layer), All-time page views (read layer), All-time reactions (Slack), All-time reactors, All-time read on, All-time replies (Slack), All-time viewers (read layer), Channel, Commenters, Date posted, Emoji breakdown, Link to digest, Measurement status, Read-layer views 1 week, Read-layer views 24h, Page comments 1 week, Page comments 24h, Reactions 1 week, Reactions 24h, Reactors, Slack message link, Thread replies, Total page comments, Total reactions. Date posted is free text, kept as written.
- **Digest Actions:** Action, Type, Surface, Section, Person, Raised, Link, Status, Outcome, Digest.
- **Read layer addresses:** Output, Edition, Read layer, Address, Published on. One row per publication; the key is Output plus Edition plus Read layer. The row with Edition `index` holds the address of the page that lists every edition of that output. On a Claude Artifact, an edition row's Address is that page's address plus `#` and the edition's view key (`templates/read-layer-adapters.md`, Claude Artifact, output page); on a Claude Doc, it is the doc's address. Competitor profiles are the exception: Output `competitor profile`, Edition the competitor identifier, and on a Claude Artifact each profile row's Address is the link that opens that profile's view (`templates/read-layer-adapters.md`, Claude Artifact, profile view).

- **Topic log:** Run date, Topic, Results, Found, Signals, Picked, Sources, Cause, Operator choice. One row per watch-list topic per weekly run; the key is Run date plus Topic. Results counts search results about the topic, Found the findings on it that passed the recency gate, Signals those that also passed the noise floor, and Picked the signals the operator picked, empty when the run had no pick. Sources names where each signal came from: the topic's named source, the Evidence Registry source, or the page address. Cause is `no source`, `too broad`, `quiet` or `never picked` on the run that flags the topic, empty otherwise. Operator choice is `add source`, `narrow`, `refine`, `retire`, `replace` or `keep` on a flagged row, empty otherwise. Kept in files on every backend.

A relation in Notion is a key reference in files: Company holds the competitor identifier, Digest holds the edition.

**Field names are the contract.** A store is well shaped when it carries every field above under that exact name; extra fields are allowed and kept. Databases built before this version may label the read-layer fields after the tool, for example "Notion views 24h" or "All-time page views (Notion)". Rename them to the names above when moving to this version: the values do not change, only the label.

**Renamed fields.** A field, value or heading renamed in a later version keeps working under its old name until it is renamed. The checks and the skills read the old name as the new one, and `scripts/check-data.py` names each old name with its fix. The first run with a gate that finds one offers to rename it in place, with the new tag colours, and renames nothing without the operator's yes (`operating-rules.md` §9, Old names after an update). Until the rename runs, every skill writes each field, value and list heading in the form the store already uses, so a group never splits into an old and a new tag. The records themselves do not change: only labels, the values in this table, headings and view names do.

| Old name | New name |
|---|---|
| Latest move on | Latest signal on |
| Latest move | Latest signal |
| Latest move graded | Latest signal graded |
| Tier | Group |
| Tier rationale | Group rationale |
| Tier 1 to Tier 5, with or without a name after them, or a bare 1 to 5 under the old Tier field, as values | 1 · Direct, 2 · Adjacent, 3 · Partners and influencers, 4 · Emerging and niche, 5 · Alternatives |
| Tier 1 to Tier 5 as headings and bold group titles in `competitor-list.md`, and the headings Your tiers and What each tier means | 1 · Direct competitors, 2 · Adjacent competitors, 3 · Partners and influencers, 4 · Emerging and niche, 5 · Alternatives buyers already use; Your groups; What each group means |

## Files layout

Inside the data folder:

```
profiles/<competitor-identifier>.md     one file per competitor, fields as frontmatter, sections as body
evidence-registry.csv                   one row per record, header row names the fields; UTF-8, comma-separated, quoted when a value holds a comma
employee-list.csv
digest-impact.csv
digest-actions.csv
read-layer-addresses.csv
topic-log.csv
outputs/weekly/   outputs/flash/   outputs/monthly/   outputs/missions/   outputs/slack/
                                        one markdown file per output, file name starts with its date
```

## The four operations

- **find(name).** Locate an object by its handle: a path in the data folder, or an exact title in Notion. Fails loud when the handle does not resolve.
- **read(resource, filter?).** A document's body, or a collection's records, optionally filtered.
- **append(collection, record) / write(document, body).** Add a record, or write a document. An output is always a new dated file, never an overwrite.
- **update(collection, key, changes).** Change one record by its key, leaving every other record and field as it was.

## Adapter conformance

A backend is conformant when, for every object in the catalog, it implements the operations that object's data form lists, honoring the key for find and update. Files is the default backend; Notion is a second one. A read layer is a separate surface, judged on its own: a backend's conformance does not depend on it.

## Read layers

**One source, one adapter per surface.** Each template exists once, in `templates/`. A read layer's adapter changes formatting only: how a heading, a table, a callout, a chip or a link is drawn on that surface. It never adds, drops, reorders or rewords content. An output is at parity across read layers when its sections, their order, its scores and its legends are identical; only formatting differs.

| Read layer | Value in `configuration.md` | What readers need | Adapter notes |
|---|---|---|---|
| Claude Doc | `claude doc` | A Claude account. On Team and Enterprise plans, readers inside the organization only. The operator shares the output's doc once; every later edition is republished into it | Callouts as one-cell tinted tables, grey lines as italic, markers and chips as text (`templates/read-layer-adapters.md`) |
| Claude Artifact | `claude artifact` | Nothing with "anyone with the link", where the plan allows it; on Team and Enterprise plans an owner must allow sharing outside the organization. The operator shares the output's page once; every later edition is republished into it | One self-contained page per output: a hub listing every edition, each edition a view of its own; styles carried in the page, no external fetch |
| Notion | `notion` | A Notion account with access to the home page | Toggles, callouts and chips native; read back after every write (`operating-rules.md` §11) |
| File | `file` | Access to the shared folder | Markdown exported to the shared folder, never the data folder; legends kept as text |

*Reader requirements checked against Claude's help centre on 2026-11-23 (Get started with Claude Docs; Share artifacts). They change with the product: recheck before relying on them.*

**Continuity.** Every publication appends a Read layer addresses row. Before publishing, a run reads that collection: an output that already has an `index` row is listed on that page, so readers keep one place to come back to. A run never creates a second index for the same output and read layer.

**A one-off format is not a read layer.** On request, a single edition can be produced in another format, such as a Word file or a deck, from the same source. It is handed to the operator, it appends no Read layer addresses row, and the read layer line does not change.

---

*v1.9*