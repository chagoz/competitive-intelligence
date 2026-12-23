# FAQ

*The questions people ask most, before and after setup. Questions about your competitors, reading the outputs and sharing with your team are answered in [Using the system](using-the-system.md). Cost is in the [README](../README.md#what-it-costs), updates in the [setup guide](setup-guide.md). When something breaks, see [Something broke](#something-broke). Words are defined in the [glossary](glossary.md).*

## About the system

### How is this different from asking an AI to search the news?

A search returns everything it finds. This system works from a brief: your About us file tells it who you are, what you are not and where a competitor could hurt you. Every signal is scored against that brief, so a threat stands out from noise. Three things a one-off search cannot give you:

- **A check of its own search.** Before every edition, the system checks that it searched the right places and found enough to choose from. When it fell short, it says so, so a gap never reads as a quiet market.
- **Visibility of the whole market.** It reads your direct competitors every week, quiet or not, the other groups when something changes, and the topics you follow, from sources it keeps track of.
- **Trends over time.** Every run writes what it learned into your competitor profiles. Each new run starts from there, follows up on what it flagged before, and spots a competitor going quiet. The monthly review then reads the long-term shift.

### Why keep a human gate if the system is good?

Because the decision at the gate needs what only you know. Your company changes fast: a new priority, a lost deal, what a team needs this month. That insider knowledge lets you pick the three signals that matter in a few minutes. Building the same judgment into the system would take a lot of effort, and even more to keep up to date. So the system carries the grind, and you stay the editor in chief. Nothing is published or posted before you pick.

### How long before I can trust the output?

From your first edition, and more with every run. The first edition says up front how good its inputs are and what is missing, so you know how far to trust it. Each run then adds to your competitor profiles and to the sources it checks, so the picture gets sharper week after week. What you add matters too: the more the system knows about your company, the better it judges what matters.

### What can't it do?

It reads what is public. It cannot see paywalled sources or private information. It also does not know the day-to-day changes in your business and strategy. Keeping the system fed is your job as the operator. So is choosing what is worth sharing with others.

### Is it proven?

It is proven on a long run: eighteen weekly editions in one company. It is proven on setup: it was deployed in two other organisations, in different fields. How it was built is told in [Competitive intelligence is a design problem](https://medium.com/design-bootcamp/competitive-intelligence-is-a-design-problem-d2265be3fd36). Its impact on teams and engagement is the subject of a second article, coming soon.

## Before you start

### What if my data is thin?

You can still start with what you have. Setup asks only for what is still missing. Before your first digest, it names the one thing still missing that matters most, if there is one. You can add it, or run the digest now, at low quality.

### Do I need Notion?

No. Notion is supported as a place to publish editions, but the system does not depend on it. Your data lives in your own folder either way.

### Which CRMs can the system read?

Any CRM with a Claude connector, or any CRM that can export a file. Lost deals are optional. Without them, the system runs and says so in the monthly review.

These CRMs had a connector in the [Claude connector directory](https://claude.com/connectors) on 8 December 2026. The directory changes, so check it before setup.

| CRM | Where a lost deal shows | Where the reason sits | What to set in `configuration.md` |
|---|---|---|---|
| Attio | A deal at a lost stage | No standard field. Add one | The field you added |
| Close | An opportunity with a lost status | The lost status itself. Teams often make one lost status per reason | The lost status, and a notes field if you have one |
| HubSpot | A deal at a closed lost stage | A built-in lost reason field | Your lost reason field, and a notes field if you have one |
| Pipedrive | A deal marked lost | Lost reason, typed freely or picked from a list | Lost reason |
| Salesforce (beta) | An opportunity at a closed lost stage | No standard field. Most teams add a custom loss reason field | Your loss reason field, and a notes field if you have one |
| Zoho CRM | A deal at a closed lost stage | Reason for loss, picked from a list | Reason for loss, and a notes field if you have one |
| Nutshell, Bigin by Zoho CRM, monday.com and others | Check the connector's description | Check your own fields | Your reason fields |

The system reads the lost deals closed in the month the review covers. From each deal it reads two fields:

- **The reason, from a fixed list.** For example, lost to a competitor on price.
- **The reason, in free text.** A note or comment.

It finds competitor names in both fields. A deal that names no competitor is still read. It shows what buyers wanted. It also counts meetings and calls for the month, when your CRM holds them.

With a connector, set Status to connected in the Your CRM section of `configuration.md`. Write your two reason fields there. Name your meeting and call objects there too. The system never guesses them.

**No connector.** Export your lost deals as a CSV file and drop it in at setup. Setup reads it to learn who costs you deals. Take the last 12 months. Give it these three columns. Each row is one lost deal. Fill at least one of the two reason columns.

| Column | Value needed | What it holds |
|---|---|---|
| `close_date` | No | The day the deal was lost, as YYYY-MM-DD |
| `lost_reason` | One of the two | The reason from your fixed list |
| `lost_reason_note` | One of the two | The free-text reason. Write the competitor's name here if you know it |

The monthly lost-deal count needs a connector. Without one, the monthly review leaves the count out. It says so in the review.

### Does it run in the cloud?

Yes. Scheduled runs happen in your Claude account, so your computer can be off. Your data folder lives in your Claude project, and searches go to the web.

### My scheduled run stops to ask for approval. What do I do?

A scheduled task can stop and wait for your approval on a website it reads when its permission mode is not auto. When Claude creates the weekly task for you, it sets auto when its scheduling tool lets it. Open the task in **Scheduled** in your project and set the permission mode to auto. If Claude could not create the task at all, it gives you the steps to create it yourself: **Scheduled**, then **Add**, write `run competitive digest`, pick the day and time, and set the permission mode to auto.

### Why does the voice file matter?

Readers engage more with what sounds like their own company. The voice file makes every output speak your company's language: the words your teams use, and the way you name your product and your market. Readers feel it was made for them, by their company. They skip the friction of unfamiliar lingo. You usually find this material close to marketing or HR: a brand book, a tone guide, an internal glossary. Without it, the system writes clearly in a neutral voice. Don't settle for neutral: the closer it is to how your people speak, the more they read.

### Can I run my first edition before setup is complete?

Yes. It runs at low quality and its status says so. After the digest, it says what to add to reach full quality. Your first edition looks back 12 months, since there is no earlier one to start from. After that, each edition covers the time since the last one.

### Do I have to maintain the system every week?

No. Setup is done once, and the system enriches itself with every run. Your job is to tell it when something critical changes in your company. A new positioning, a new product or a new pattern in lost deals are examples. The system cannot see those on its own.

### Can I change the templates or add an output?

Yes. Templates, voice, topics and cadence are all yours to shape. If you build something new, [open an issue](../../../issues) and tell us what it is. It may become part of the repo or a new use case.

## Measuring success

### How do I know what readers do with it, and how do I measure success?

On two levels.

- **Count.** You can log reactions, replies and views for each edition in your digest impact tracker. The system does not log them for you yet: that waits until posts go out on their own, rather than pasted by you.
- **Talk to people.** Numbers miss most of the value: readers act without clicking, in a sales call, a content plan or an answer to a buyer. Ask a few readers what they did with the last edition. Find the early readers who share it in their teams. Ask management to support it, for example by reposting an edition. That gives it authority.

What to do when nobody reacts: [Nobody reacts to the post](using-the-system.md#nobody-reacts-to-the-post-is-it-working). The story of how this played out in one company: [the article](https://medium.com/design-bootcamp/competitive-intelligence-is-a-design-problem-d2265be3fd36).

## Your data and privacy

### Where does my data live?

The source of truth is a plain data folder in your Claude project, competitive-intelligence/: markdown for documents and profiles, CSV for the registries and trackers. Every skill finds each object through the Data table in configuration.md, which lists where each kind of record lives, and the contract in docs/data-contract.md, never through a tool. The formats are what keep the data yours: every file is plain text you can export and take anywhere.

Only you and the system use that folder. Handing the system over means handing over the folder. History older than six months moves to an archive inside it ([What happens when history is archived?](#what-happens-when-history-is-archived)).

Everyone else reads a read layer: the place where each edition is published as a document, such as a Claude Doc, Notion or a Claude Artifact. Competitor profiles are published there too, reached from a profiles hub. On a Claude Artifact, the hub and every profile live on one page, shared once; elsewhere each profile has a page of its own. Editions work the same way on a Claude Artifact: weekly digests, flash reports and monthly reviews share one page, shared once, with a link for each edition. You choose it once, right after your first pick of three signals, so it never blocks setup; you can also keep editions only here, in the conversation. You can change it later. Switching never touches the data. Past editions stay where they were published. Pick the place your team will keep reading.

The read layer is not where you share. You share the link to each edition where your team talks, such as Slack or any other chat tool.

### Where does my data go?

Your data folder lives in your Claude project, within your Claude account. Claude reads it to run the analysis. Your plan's data terms say how Claude handles what it reads.

The system reaches outside your project in these ways:

- **Web search.** It sends research queries to the web, such as competitor names and topics.
- **Public web pages.** It reads competitor websites, news and review pages, and the sources in your Evidence Registry.
- **Your read layer.** It publishes each edition where you chose. A Claude Doc or a Claude Artifact stays in your Claude account. Notion receives an edition only if you connect it.
- **Slack, only if you connect it.** It never posts: you share each post yourself. Reading reactions and replies waits until posting is automated.
- **Your CRM, only if you connect it.** It reads your lost deals.

Your team reads only what you publish, where you choose. This repo has no tracking: nothing comes back to us.

### If I edit the published page, does the data change?

No. Your data folder is the source of truth. Published pages are copies for your readers. The next run reads the folder, not the page.

### What happens when history is archived?

Every run reads your data folder, so a folder that only grows makes every run slower and more expensive. Once a month, at the end of your monthly review, the system asks one question: move history older than six months to the archive?

- **Where it goes.** To the folder archive/ inside your data folder, competitive-intelligence/archive/. Each file keeps its name and its format, so you can open it like any other file.
- **What moves.** Once older than six months: profile signals, the dated notes at the bottom of each profile, closed actions, old rows of the digest impact tracker, past editions and old run logs.
- **What never moves.** Your competitors' fields, your evidence registry, your employee list, your topic log, open actions and the newest edition of each output.
- **What stays behind.** Each file keeps a one-line summary of what left it. A profile names its three newest archived corporate events, such as funding or an acquisition. An old edition or run log keeps one line, so numbering stays right.
- **Who still reads it.** Your monthly review, whenever it looks back further than six months, such as when it checks whether a direct competitor is still direct. Weekly digests never read it. You can also ask what was archived, and where.
- **Nothing is deleted.** You can open the archive at any time.
- **Your choice.** Say no, or nothing, and nothing moves. You can change the six months in configuration.md, under Archive window.

### Is this the same as Claude's memory?

No, it works alongside it. Claude has its own memory across conversations. The system also builds its own. Every run writes what it learned into your competitor profiles. Your evidence registry grows as profiles are set up. Each signal is kept with its date, its source and how sure the system is of it. That memory lives in your data folder ([Where does my data live?](#where-does-my-data-live)). It survives any conversation, and it travels with the folder when you hand the system over. Each new run starts from it. It can tell a new signal from an old one, follow up on what it flagged before, and spot a competitor going quiet.

It also remembers what you answered, so it never asks the same thing twice. Each fact has one home:
- **Your decisions.** An answer that changes a list or a setting goes there. An answer that changes nothing else, such as keep as is, is one dated line under Your answers in configuration.md. A name you answered "not a competitor" goes under Not competitors in competitor-list.md.
- **What the system learned.** Rows of the type System check, kept in your evidence registry but never checked as sources: each company's one-time check for a sale or rename, and how many times a new name showed on your radar.
- **What each run did.** One small file per run in runs/: the files it read, what it changed, the sources it could not open. Its run log.

None of this shows in a run's messages. Ask when you want it, in your own words: "what do you remember from last week?", "why didn't you ask me about this again?", "what did the last run skip?". The answer names the file it comes from, says so when nothing is kept, and offers to change an old answer.

## Something broke

| Problem | Most likely cause |
|---|---|
| Setup closed after you confirmed what it read | Write `run competitive digest` in the project. The run builds the data folder once you say yes, then runs your first digest |
| Setup closed before you confirmed what it read | Start setup in a new conversation of the project. It asks its questions from the start |
| Setup says it needs a project | The conversation isn't inside a Claude project. Open Projects, create one, start a conversation in it, then write `continue setup` |
| A monthly review, a mission (research on one question) or a new competitor profile stops because the data folder (where your competitor history is kept) is not built yet | Your first digest builds it. Write `run competitive digest` in the project. Once that digest is done, ask again |
| A monthly review, a mission or a new competitor profile asks you to start with setup | Write `set up competitive intelligence system` in the project. Setup ends by offering your first digest. Once that digest is done, ask for it once more. Already set up? You are in another project: open the project that has the competitive-intelligence folder |
| A skill can't find a data folder that worked before | The conversation or scheduled task isn't in the project that holds competitive-intelligence/ |
| A run stops and asks which of two files to keep | A file was uploaded with the same name as one the system wrote. Keep the system's, and remove the upload |
| The plugin shows a warning after sync | Open **Manage marketplaces** to read it, then sync again after the fix lands in the repository |
| Claude can't find a Notion page | The title in configuration.md doesn't match the actual page title, or Claude doesn't have Notion access turned on |
| Slack post doesn't send | You post it yourself. The system hands you the chosen post, ready to paste into your channel |
| CRM data comes back empty | Your CRM isn't connected, or the field names in configuration.md don't match your workspace. See rules/operating-rules.md §8 for what it expects |
| The data folder exists but everything is empty | Normal until your first digest, since setup builds the folder empty. Write `run competitive digest` in a chat in your competitive intelligence project. Your first digest gives every competitor on your list a profile with the basics, and fills in the ones it names. To fill in one competitor now, write `update the profile of [name]`. |
