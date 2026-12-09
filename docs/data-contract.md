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
- **Size.** A project holds about 10 MB of text: on 27 November 2026, 826 kB of data in this layout used 8% of a project's capacity. A real workspace grew by about 50 kB a week, estimated from its data after 19 weekly runs, so that is several years of weekly runs. Every run reads the live data, so the archive below keeps it about six months long.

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
| Run record | Document, dated | run date + kind | not published |

Content documents (About Us, Watch List, Voice, Configuration, Competitor List) live in the data folder. The system changes them only after the operator confirms the change in chat, with the changed lines shown. Language Guidelines is method, shipped read-only in the plugin, and the Data table names it with the backend `plugin`. Configuration is found at its fixed path in the data folder, since it is the table and is never looked up through itself. The method writes collections and outputs through the write plan (`operating-rules.md` §9). Reactions, comments and views exist only where people read: the read layer captures them and the Digest Impact Tracker logs them.

## Fields per collection

- **Competitor Profiles:** Name, AI-native, Category, Evidence sources, Last updated, LinkedIn, Talk/Implement, Threat score, Group, Group rationale, Tracked Employees, Website. Derived fields, written by every run that changes the profile and never required for a profile to be well shaped: Latest signal on, Latest signal, Latest signal graded (`templates/competitor-profile-template.md`, The profiles hub). A profile's frontmatter keys are these names, or the same names in snake_case (`talk_implement`); the checks read both. Body sections, not fields: At a glance, Changelog since last scan, Bets reading, Stories, What they claim, What they actually do, Signal history, Working record. Signal history columns: Date, Type, What happened, Grade, Source, Story (`templates/competitor-profile-template.md`).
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
runs/                                   one run record per run, file name starts with its date (Run memory, below)
archive/                                what left the live files, at the same paths and in the same format (Archive, below)
```

## Run memory

*A run picks up where the last one stopped: it never asks an answered question again, and its counts over time are right. Nothing new holds this. Each fact has one home, chosen by what it is.*

| What | Home | Shape |
|---|---|---|
| An operator decision | `configuration.md`, Your answers, or the setting it changes | One line per answer, dated |
| A name the operator answered "not a competitor" | `competitor-list.md`, Not competitors | One line per name, dated |
| Something the system learned about a company | Evidence Registry, a row of Source type `System check` | One row per company and check |
| A count the method needs | Counted from what runs already read, never stored twice | |
| What a run did | The run record in `runs/` | One file per run |

**Operator decisions.** An answer that changes a list or a setting is written there, as today, and nowhere else. An answer that changes nothing else is one dated line under Your answers in `configuration.md`, in one of four shapes: `- Keep as is: [company], [the sign], [date]`; `- Quiet market: [keep | slower rhythm | wider watch], [date]`; `- Old names: keep, [date]`; `- Not a story: [company], [story], [date]` (`analysis-rules.md` §2.10). A name answered not a competitor is one line under Not competitors in `competitor-list.md`: `- [name], [date]`. The date is the day of the answer. The answer itself is the operator's confirmation of that line. The run confirms it in one line, at the level We decide, you can change it (`language-guidelines.md` M14): what is kept, and where to change it, such as `Noted: Sorrel stays as it is, and I won't ask again. To change it, edit Your answers in configuration.md.` The line itself is not quoted, unlike other changes to a content document. A later run reads the line and does not ask again. The operator may edit or delete a line: the next run follows the file. A file set up before this version lacks the section: the run adds it, with the template's heading and italic line (`your-workspace/configuration.md`, `## Your answers` after Settings; `your-workspace/competitor-list.md`, `## Not competitors` after Your groups), or above the file's closing signature line when that place is missing, the first time it writes a line there.

**System checks.** A fact the system learned and must not relearn is an Evidence Registry row with Source type `System check`. Three exist:
- Source `Identity look-back`: Company, Last checked (the date of the one-time 12-month look-back, `analysis-rules.md` §2.2.3), Notes (what it found, or nothing found).
- Source `Radar`: Company (the radar name), Last checked (the date of the last run that showed it), Notes (`Seen N times`, this run included). Updated by each run that shows the name on New on your radar. A name later placed in a group or under Not competitors keeps its row as history.

A `System check` row's key is Company plus Source, as for every registry row. An Identity look-back row is a line of the end-of-research write plan (`operating-rules.md` §9). A Radar row is written when the run lists the name to the operator, once per window: a rescan of the same window does not add to Seen again, and a name never listed, such as on a run whose gate never closes, is not counted. On Notion, where Company is a relation to Competitor Profiles, a Radar row's Source reads `Radar: [name]` and Company stays empty, since a radar name has no profile.

A third check, Source `Story: [name]`: Company, Last checked (the date of the story's newest step), Notes (`Steps N, first [date]`, the date of its oldest step as written on its row: a day, a month, a quarter or a year). One row per story per company, written once the story has two steps (`analysis-rules.md` §2.10). Written through the write plan by the run that adds a step, and kept when the archive moves the Signal history rows behind it, so the count survives.

Research never reads a `System check` row as a source to scan, and no cleanup moves, merges or drops one as a broken source. Check frequency and Priority stay empty. A note on how a real source is read, such as an official body read one item at a time, goes in that source's own row, under Notes.

**Counts.** Quiet digests in a row are counted from the Quiet market line of the newest weekly run records (`weekly-[N]`), newest first: yes counts, not counted is skipped, and no, a record with no such line, or a record dated on or before the newest Quiet market line under Your answers ends the count. The update check reads the Installed version line of the newest weekly, flash or monthly run record that has one. Neither reads more than a few small files, and neither is stored anywhere else.

**The run record.** One file per run: `runs/[date]-[kind].md`, where kind is `weekly-[N]`, `flash`, `monthly` or `mission`, and a second run of the same kind on the same day adds `-2`. The run creates it with its first line when research starts, adds Progress as research goes, the Quiet market line when the sheet is shown, and Asked, Log and the Installed version line as the run reaches them (on the weekly digest, the improvements message comes after the write, so its answers and the Installed version line land below the Log), and never changes what is already written. An earlier run record is never changed, except by its archive stub (Archive, below). It is the run log: the operator reads it from the Details line or by asking (Asked about memory, `operating-rules.md` §11), and no run reads it beyond the two counts above and, after an interruption, its own Progress. Its parts, each added below the last as the run reaches it:
- `Run: [kind], [date]. Window: [window].`
- `Progress`: while research runs, what is done so far (the topics, companies and sources already read), so an interrupted run resumes from there instead of starting again.
- `Quiet market: yes`, `no` or `not counted`, weekly digests only, once the sheet is shown (`operating-rules.md` §10.2): yes when Fill the gate failed on market grounds, not counted when the digest fell short on setup or on its own search. A rescan of the same window adds a new Quiet market line below the last part, and the last one counts.
- `Installed version: [version]`, weekly digests, flash reports and monthly checks only: added once a due update note has been shown, or with the Log when none was due (`operating-rules.md` §12).
- `Asked`: each question shown, its suggested option (`none` when the question marks none), the answer, and whether the suggested option was taken as is.
- `Log`: each file read with its version stamp; the full write plan (§9); each source not read and each group skipped, with the reason; the registry and record corrections made; when each phase started and ended.

A sentence in a skill or a rule that keeps something "in the run record" names one of these parts. `scripts/check-refs.py` fails on the retired wording "the run's record", which named no home.

**A data folder with no run records yet** runs as before: the run creates `runs/` and its record. With no Your answers line and no `System check` row, every question may be asked once and every radar name counts as seen once.

## Archive

*Every run reads the live data, so a run costs more as the data ages. The archive keeps the live data to a fixed length. Nothing is ever deleted.*

**The window.** Six months by default: the Archive window in `configuration.md` Settings, six months when the line is missing. Anything older moves to `archive/`.

| Object | What archives | What never does |
|---|---|---|
| Competitor Profiles | Signal history rows older than the window, except the newest row. Dated notes of the Working record (a `####` block whose title carries a date) older than the window | The fields, every other section, undated rows, the newest note that holds open questions |
| Digest Impact Tracker | Rows posted before the window | |
| Digest Actions | Landed and Dropped rows raised before the window | Open and In progress rows |
| Weekly digest, Flash report, Monthly review, Mission report, Slack post | Outputs dated before the window, except the newest of each | |
| Run records | Records dated before the window, except the newest | |
| Evidence Registry, Competitor Employee List, Read layer addresses, Topic log, the content documents | | All of it |

**Where it goes.** To `archive/`, at the same path, in the same plain format: `profiles/acme.md` moves to `archive/profiles/acme.md`. A later move adds to the archive file. Nothing is deleted.

**What stays behind.** Each live file keeps one summary line for what left it:
- A profile, under its Signal history table: `*Before [date]: N signals and N working record notes in archive/profiles/[file]. Corporate events: ...*`, naming its three newest corporate events.
- A tracker, as one row with Status, or Measurement status, `archived`. That row is a pointer: no run counts it or reads it as a record.
- An output or a run record, as a one-line stub that replaces its file, the one exception to never overwriting an output or a record. The stub keeps the numbering: `*Moved to archive/[path] on [date].*` Later runs need nothing more from it: what they remember lives in `configuration.md`, `competitor-list.md` and the Evidence Registry, which never archive.

**Who reads it.** A weekly digest and a flash report never read `archive/`. The monthly review reads it for any check that looks back further than the Archive window: Direct competitors to recheck and the trend condition. Any run the operator asks to may read it too.

**When it moves.** At the end of the monthly review's write pass, shown in one message with what would move, and only after the operator's yes (`skills/monthly-reality-check/SKILL.md`, Phase 2, Step 7). Unlike the §9 write plan, it never runs before an answer. When the data folder is on disk, `scripts/archive-data.py` makes the move; in a Claude project the run makes it by reading. Run twice, the second run moves nothing. On Notion, the same parts move to a page titled Archive under the home page, and a select that lacks the value `archived` gets it.

## The four operations

- **find(name).** Locate an object by its handle: a path in the data folder, or an exact title in Notion. Fails loud when the handle does not resolve.
- **read(resource, filter?).** A document's body, or a collection's records, optionally filtered.
- **append(collection, record) / write(document, body).** Add a record, or write a document. An output or a run record is always a new dated file, never an overwrite, except its archive stub (Archive, above). A run record also takes its parts one after another, each added below the last.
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

*v1.11*