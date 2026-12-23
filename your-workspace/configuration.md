# Configuration

*Workspace-specific values every skill reads before running. Confirmed once, then read, never re-searched. No page IDs recorded here on purpose, only folder paths and titles, so the system stays portable across computers and tools.*

*This file lives in your data folder. A skill changes it only after you confirm the change in chat, and shows you the changed lines. There are a few exceptions, per `operating-rules.md` §6, such as the Data folder and Status lines below, which setup fills when it builds your data folder. A skill that searches for a title here and finds no exact match stops and names the field to set and the value it searched for, rather than running thin on a missing resource. That's deliberate: a configuration change is always visible to a person, never silent.*

---

## Setup Progress

| Step | Status | Notes |
|---|---|---|
| 1. Read existing files | Not started | |
| 2. Content (About Us, Competitor List, Watch List, Voice) | Not started | |
| 3. Create the data folder | Not started | |

---

## System

**System repository (full address):** *e.g., https://github.com/your-org/competitive-intelligence*
*Where the method lives. Every Read more link in a setup message or a digest sheet is built from this address, so links work outside the repo. Setup fills it with the public repository address from the plugin's manifest; change it to your fork's address if you want links to your own copy.*

---

## Data

*Where the system keeps its data, the source of truth. Every object below has a backend and a location, and a skill finds each one through this table, never by memory. Only the operator and the system use this folder. Readers never do: they read the read layer declared further down. Handing the system over to someone else is handing over this folder.*

**Data folder:** `competitive-intelligence/` in your Claude project
**Status:** unconfirmed
*A folder of plain files (markdown and CSV) inside your Claude project, created by setup. The skills find it by this name. Every file is plain text you can export and take anywhere, so the data stays yours whatever tool reads it. Scheduled runs reach it with your computer off.*

| Object | Kind | Key | Backend | Location |
|---|---|---|---|---|
| About Us | Document | name | files | `about-us.md` |
| Competitor List | Document | name | files | `competitor-list.md` |
| Watch List | Document | name | files | `watch-list.md` |
| Language Guidelines | Document | name | plugin | `rules/language-guidelines.md` |
| Voice | Document | name | files | `voice.md` |
| Competitor Profiles | Collection | competitor identifier | files | `profiles/`, one markdown file per competitor |
| Evidence Registry | Collection | company + source | files | `evidence-registry.csv` |
| Competitor Employee List | Collection | company + person | files | `employee-list.csv` |
| Weekly digest | Document, dated | edition date | files | `outputs/weekly/` |
| Flash report | Document, dated | edition date | files | `outputs/flash/` |
| Monthly review | Document, dated | month | files | `outputs/monthly/` |
| Mission report | Document, dated | mission name + date | files | `outputs/missions/` |
| Slack post | Document, dated | edition date | files | `outputs/slack/` |
| Digest Impact Tracker | Collection | edition | files | `digest-impact.csv` |
| Digest Actions | Collection | edition + action | files | `digest-actions.csv` |
| Read layer addresses | Collection | output + edition + read layer | files | `read-layer-addresses.csv` |
| Topic log | Collection | run date + topic | files | `topic-log.csv` |
| Run record | Document, dated | run date + kind | files | `runs/` |

*Backend is `files`, `notion` or `plugin`, set per row. With `files`, the location is a path inside the data folder. With `plugin`, it is a method file shipped in the plugin, read-only. With `notion`, the location is the exact title named in the Notion section below, and the skills search it by that title. Both backends can be mixed, so moving from one to the other is never forced in one go.*

*The data contract defines every object, its fields, and the four operations (find, read, append or write, update). See `docs/data-contract.md`.*

**Read layer (one or more):** *e.g., claude doc*
*Where every reader other than the operator reads the outputs: a rendered version published from the data. One of `claude doc`, `claude artifact`, `notion`, `file`, or several separated by commas, or `none` for only here: editions stay in the data folder and are shown in the conversation, and nothing is published. Left empty until the first digest: right after its pick of three, one question asks where the digest lives, and the answer is written here once and never asked again (`operating-rules.md` §11, Choosing a read layer). Changing it later is asked in chat (`operating-rules.md` §11, Changing where editions live), but past editions stay where they were published, so the history splits across places: it is a choice the system relies on staying stable. A single edition can always be produced in another format on request without changing this line. Reactions, comments and view counts exist only where people read: the read layer captures what it can, and the Digest Impact Tracker logs it.*

**Where readers get pinged:** *e.g., slack*
*One of: `slack`, `other`, `none`, or left empty. Never asked: the short version is ready to paste in any chat tool. `slack` names the drafts after Slack, `none` leaves the short version out, and any other value, or none, drafts it for any chat tool. The short message always links the read layer, never the data folder.*

**Shared folder (file read layer only):** *e.g., /Users/you/Dropbox/Team/Competitive intelligence*
*The folder your team already opens, where each edition is exported as a file. Never the data folder itself.*

---

## Notion

*Fill this section when Notion is a read layer, or the backend for any object above. Fill each title below with the exact name of the page or database you created in Phase 2. The skills find each one by searching this title, so it must match what is in Notion, character for character. An example value follows each field.*

**Competitive Intelligence home page (title to search):** *e.g., Competitive Intelligence*
**Type:** Markdown page
**Status:** unconfirmed

**Competitor Profiles database (title to search):** *e.g., Competitor Profiles*
**Type:** Database
**Status:** unconfirmed

**Competitor Employee List database (title to search):** *e.g., Competitor Employee List*
**Type:** Database
**Status:** unconfirmed

**Digest Impact Tracker database (title to search):** *e.g., Digest Impact Tracker*
**Type:** Database
**Status:** unconfirmed
*If you want to track what a digest caused, not just whether it was read, you'll also want a Digest Actions database, a relation between the two. See the setup skill for the full shape of both, it's worth building even though it's more schema than the minimum.*

**Digest Actions database (title to search, optional but recommended):** *e.g., Digest Actions*
**Type:** Database
**Status:** unconfirmed

**Evidence Registry database (title to search):** *e.g., Evidence Registry*
**Type:** Database
**Status:** unconfirmed
*Live-maintained by the skills, not a static file. `templates/evidence-registry.md` defines the source types, this database holds the actual addresses.*

**Monthly review:** one page per month, titled `Monthly Competitor Review, [month] [year]`

---

## Slack

**Default channel for digest posts:**
**Status:** not configured
*Channel choice can be editorial and vary by edition if you want that flexibility, in which case track which channel each post actually went to rather than assuming the default every time.*

---

## Your CRM (lost-deal data)

**Status:** not configured

**Lost-deal reason field (structured):**
**Lost-deal reason field (free text):**
**Activity objects to query:**
**Activity type values that count:**

*If activity-type data is inconsistently entered in your CRM, expect a large "unassigned" bucket. Report it as a floor, not a count, and decide whether the section is worth including until data discipline improves, rather than presenting an unreliable number as precise.*

*If not configured, or if a field mismatch is found, the reality check skill runs without the lost-deal pull and says so explicitly, rather than failing the whole run.*

---

## External sources

*Anything your category needs watched that isn't a competitor-by-competitor scan, a regulatory tracker, an industry index, a standards body's own feed. One saved search or feed per tracked item beats relying on a person to notice manually.*

---

## Settings

*Method knobs with sensible defaults. Change a value here, never in a skill. The eventfulness bar is defined in `analysis-rules.md` §1.*

**Eventfulness bar (groups 2 to 4 inclusion):** material
*What pulls a non-direct competitor into an output, and what counts as a reportable movement for one. One of:*
- *any: any dated, observable change. Highest volume, most noise.*
- *material (default): a dated, sourced corporate event per §2.5 (funding, acquisition, partnership, integration, senior hire, ownership change, a substantive positioning change), a shipped or announced product feature, a pricing or packaging change, a named customer win or loss, or a regulatory action.*
- *threat: a strict subset of material that targets our buyers or raises the competitor's standing profile threat score to High (4 or 5); a single high run score does not by itself qualify. Lowest volume.*
*A claim with no observable change behind it never qualifies, at any setting. Group 1 is never gated, always included. The bar gates competitor-attributed sections (Competitor pulse, Three things, profile changelog); the topic passes (This week in AI, Regulation watch) and the Follow-up tracker are not gated by it.*

**What's for us line:** off
*One optional action per edition, marked 🌟, with the team it suits, in the shape the Slack template sets. Set to on to add it to the weekly digest. This covers the 🌟 line only: the What's for us callouts under lead signals are always written. It takes its team from a team list in `about-us.md`, which the template does not hold yet, so add one before turning it on; the human confirms the action at the gate.*

**Short message intent:** question, not yet chosen
*The one 💬 line after the three bullets of the short message, which links the market to your company. The same intent applies to all three options. One of:*
- *none: no line. The message stays on the market.*
- *who it touches: names the teams the week reaches, with no instruction. Needs a team list in About us.*
- *question (default): asks your channel what they see, to start a conversation. Needs nothing from About us.*
- *action: one action for one team, the edition's What's for us action. Needs the What's for us line switched on.*
*"not yet chosen" means the system asks in the improvements message after your next digest. It shows this edition's line written in each intent it can use. After you skip it twice, it stops asking, keeps the question and says so once. "not yet chosen" stays until you pick. Every later message names the intent it used and offers the others for that edition only. When the intent cannot be written, because About us or the What's for us setting lacks what it needs, the line is left out and the run says why. Shape and examples: `slack-message-template.md`.*

**Nearby product areas that count for direct:** none
*A lost deal makes a company direct only when it was for your category, as `about-us.md` names it. List nearby product areas here to count their lost deals too, separated by commas. Leave none to count your category only. Rule: `analysis-rules.md` §1.3.*

**Absorbed competitors:** not yet chosen
*What happens when a company you track is bought by another. One of:*
- *merge: its history moves to the buyer's profile, dated and labelled with its former name. One profile from then on.*
- *keep both: both profiles stay, linked to each other. The bought one keeps its group until you move it.*
*"not yet chosen" means the system asks at the first bought company and keeps your answer here.*

**Monthly review window:** calendar
*Which period the monthly review covers. One of:*
- *calendar (default): the previous calendar month, from its first day to its last.*
- *rolling: the 30 days that end the day before the research pass.*
*Every monthly review states its window, with both dates, in its opening context.*

**Quiet digests before a proposal:** 2
*How many quiet weekly digests in a row, counting the current one, before the digest also proposes one change: a slower rhythm, or a wider watch. With 2, the second quiet digest in a row proposes. 2 (default) or 1. A digest that fell short on setup or on its own search does not count: its sheet already names the fix.*

**Archive window:** 6 months
*How much history a weekly digest reads. Older profile signals and working record notes, closed actions, tracker rows and past editions move to `archive/` once a month, after you say yes. Nothing is deleted, and the monthly review can still read them. A number of months. Rule: `docs/data-contract.md`, Archive.*

---

## Your answers

*Answers you gave that change nothing else, kept so you are never asked the same thing twice. One dated line each, written by the run when you answer, in one of three shapes: `- Keep as is: [company], [the sign], [date]`, `- Quiet market: [keep, slower rhythm or wider watch], [date]`, `- Not a story: [company], [story], [date]`. Edit or delete a line and the next run follows it. Empty until you answer. Rule: `docs/data-contract.md`, Run memory.*

---

## Scheduled tasks

| Task | Cadence | Notes |
|---|---|---|
| | | |

*Each cadence skill runs as one scheduled task. It does the research, then waits for your pick in that task's own conversation, and writes the edition there once you reply. Record one row per task. A second task for the writing would start the research again.*

*Each scheduled task lives inside your Claude project, so it reaches the data folder. The weekly digest's task is created by Claude once you pick its day after your first digest, and its row is written here. Create any other task yourself (Scheduled, then Add), and set it to run in auto permission mode. A task runs in the cloud, with your computer off, and the plugin's skills are available to it.*

*Cron schedules are typically evaluated in UTC. If your local timezone observes daylight saving, note here when the actual local time will shift, so a "same time every week" assumption doesn't quietly become an hour off.*

---

*Confirmed by: [pending first run]*
*Last confirmed: [pending]*
