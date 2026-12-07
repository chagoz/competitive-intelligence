# Competitive Intelligence System

Competitive intelligence becomes a rhythm every company runs, not a role only big ones afford.

Market intelligence on every time lens, from weekly signals to long-term trends. A scheduled system does the watching, a human operator does the gating, and every department reads and acts on the same scored truth.

Built for companies with no dedicated competitive intelligence team. One operator, often in product or marketing, runs it with what they already know: their positioning, their competitors, their lost deals.

**Three promises**

- **The system watches.** On schedule, with your computer off.
- **A human gates.** You are the editor in chief: you select and validate, the system carries the analyst's grind.
- **Every department reads and acts.** One scored truth, shared, so teams sharpen their daily decisions and talk to each other.

New to these words? They are defined in [Words we use](#words-we-use).

![A 35-second walkthrough: someone asks what changed in their market this week, picks the three signals that matter, the digest is shared with the team, and the competitor profiles update themselves](docs/media/groundline-teaser.gif)

*Demo with fictional data. Groundline and every company shown are invented; the EU regulation cited is real. [Watch the full walkthrough, 1:53 (MP4)](docs/media/groundline-long.mp4).*

Version history: [`CHANGELOG.md`](CHANGELOG.md).

## What lands every week

Every week, the system scans your competitors and the topics you follow. It scores what it finds and brings you more candidates than there are slots. You pick the three signals that matter most. The system then writes the digest and drafts three short message options, each with a link to it. You post the one you prefer where your team talks. They read it in seconds. The full digest is one click away. [See a sample digest](docs/examples/groundline-weekly-digest.md).

Each scored signal carries two marks. The first says whether it is real yet: 🗣️ Talk or 🔧 Implement. The second says how much it could hurt you: 🔴 High, 🟡 Moderate or ⚪ Low. The strongest signals say what they mean for you, so every department can see what concerns it. An optional line, What's for us, can add one action and the team it suits. It is off by default in `configuration.md`, and it needs a team list that About us does not hold yet. A monthly review adds the long-term view. A flash report replaces the weekly digest when a week's research converges on one question with a live business consequence, researched in depth.

## Who counts as a competitor

Competitor is the umbrella word. It covers every company your buyers weigh against you, by your own evidence. Competitors fall into five groups, from the most critical to your business to the widest view of your market. Setup only asks which names are direct. Every other name waits under "to sort", except the tools or defaults you name as alternatives buyers already use. You place it in its group after your first edition, with what the run found on it.

| Group | Number | Who belongs here | When it appears in a digest |
|---|---|---|---|
| Direct competitors | 1 | You lost a recent deal to them, prospects name them in active evaluations, or you call them direct | In full, every digest, even when nothing happened |
| Adjacent competitors | 2 | They cover part of what you do, sell the same thing to a different buyer, or are heading toward your territory | When a dated change clears the eventfulness bar |
| Partners and influencers | 3 | Not head-to-head, but they shape buyers from outside or compete for the same budget | When a dated change clears the eventfulness bar |
| Emerging and niche | 4 | Specialists in one dimension, worth watching in case they grow | When a dated change clears the eventfulness bar |
| Alternatives buyers already use | 5 | The platforms and defaults your buyers run today, that your category sits on or could be absorbed into | Read as market context. The system never scores it as a threat; a score you set is kept |

Setup and the outputs use the group names. Your files show each group as its number and name, so 1 · Direct always means direct. Name at least 8, at least 3 of them direct. Every name beyond 8 is kept. The full rules are in `rules/analysis-rules.md` §1.

## Words we use

| Word | What it means here |
|---|---|
| Signal | Something a competitor or your market did, found by the system, with its date and its source |
| Edition | One issue of an output: a weekly digest, a monthly review or a flash report |
| Monthly review | The monthly edition. The `monthly-reality-check` skill writes it, after checking every competitor's claims against what users and support pages show |
| Gate | The moment the system stops and waits for you. You pick the signals that lead the edition. No edition and no message goes out before that |
| Sufficiency | The system's check of its own search before every edition: it looked in the right places, it found enough to choose from, and it can rank what it found against what matters to you |
| Scored truth | The shared picture every department reads: each signal with its two marks, so everyone reads the same facts with the same weight |
| Read layer | The place where an edition is published as a document for your readers |
| Eventfulness bar | The line a change must clear before an adjacent, partner or emerging competitor (groups 2 to 4) is reported. Restated claims and cosmetic rebrands never clear it. You can set it in `configuration.md` |
| Research pass | The first half of a run: the system researches and scores, then stops at the gate. The write pass, after your pick, produces the edition |
| Candidate sheet | The list of signals the system brings you before the gate, more than there are slots |
| Theme watch | A place where a competitor could hurt you: a dimension where a competitor getting better would cost you deals. Not the same as a topic you follow |
| Topic | A subject you follow in your watch list, such as a regulation or AI in your field |
| Corporate event | Funding, an acquisition, a partnership, a senior hire. Recorded with its date, never scored |
| Evidence registry | The sources the system checks for each competitor, how often, and when each was last checked |
| Fork | Your own copy of this repository on GitHub, which you then fill with your company |
| Group | How close a competitor is to your business, from 1 · Direct to 5 · Alternatives |

## Getting started

New to competitive intelligence? Start with [`docs/how-it-works.md`](docs/how-it-works.md): one page on the weekly rhythm, what you decide, and what the system does for you.

The full step-by-step install is in [`docs/setup-guide.md`](docs/setup-guide.md). In brief: fork this repository, add your fork as a plugin in Claude (**Customize**, **Plugins**, **Add marketplace**), create a Claude project, and run setup in it. The `ci-system-setup` skill runs two phases. **Phase 1** captures who your company is, your competitors, your topics and your voice. It runs once. **Phase 2** builds your data folder in the project. Once you pick Notion as your read layer, Phase 2 builds the Notion pages it needs. You can re-run Phase 2 at any time.

Setup takes about 10 minutes if you drop files, and about 25 if you answer questions. It shows you what it understood and grades each input. It tells you what filling each gap unlocks.

![Setup in fast-forward: fork the template, answer the setup questions, and see the Notion pages it can build](docs/media/groundline-setup.gif)

Each competitor gets a full profile when you run the competitor profile skill for it. Every run then enriches it. In the Notion demo below, profiles sit in one database you can sort two ways: by threat, how much a competitor's signals could hurt you, and by group, how close it is to your business.

![The Competitor Profiles database sorted by threat and by group, then one full competitor profile. Recorded before version 0.7.0, so it still shows the old Tier labels and colours](docs/media/groundline-explore.gif)

Want a quick look first? [`starter-prompt.md`](starter-prompt.md) runs one research pass in a single conversation, with no install.

### What you need

| Requirement | Why |
|---|---|
| A paid Claude plan (Pro is enough, see [What does it cost to run?](#what-does-it-cost-to-run)) | The plugin, the project and scheduled tasks run there, on the desktop app, the web or your phone |
| A GitHub account | You add the system from your fork of this repository |
| A Claude project | Your data lives there, in a folder setup creates. Scheduled runs reach it with your computer off |
| Optional: your CRM (customer relationship management tool) | Lost deals sharpen the system. Drop a closed-lost export or a list of lost deals at setup, or connect a CRM that has a Claude connector for the monthly pull |
| Optional: Notion | Supported as a place to publish editions, never required |
| Optional: Slack or another chat tool | Where you post the short message that links to each edition |

## Repo structure

| Folder | What it answers | Do you edit it? |
|---|---|---|
| `your-workspace/` | Templates for who you are, who you watch, how you sound, where things live | No, setup fills your own copies in your project |
| `rules/` | How the system judges a signal and how it runs | No, the method |
| `templates/` | What shape each output takes | Only to change an output's shape or add one |
| `skills/` | The five Claude Skills that do the work | No |
| `docs/` | How it works, how to set it up, what each skill and setting does, why it is built this way | No |
| `scripts/` | The data check every run uses, and checks before you publish a fork | No |

At the root: [`starter-prompt.md`](starter-prompt.md) to try one research pass with no install, [`CONTRIBUTING.md`](CONTRIBUTING.md) for the publishing rules, [`CHANGELOG.md`](CHANGELOG.md), [`LICENSE`](LICENSE).

### `your-workspace/`
| File | What it holds |
|---|---|
| `about-us.md` | Your category, value drivers (what buyers choose you for), theme watches, ideal customer profiles (ICPs), buyer archetypes (the roles inside a deal), product direction, loss patterns, positioning vocabulary, regulation coverage status, optionally who reads your outputs and what each reader needs, the lens every competitor signal gets judged through |
| `competitor-list.md` | Your competitor list, in its five groups, plus a corrections log |
| `watch-list.md` | The topic areas you actively monitor |
| `voice.md` | How your company sounds, read from your own material: register, words, one sentence close to your words. A layer on top of `language-guidelines.md`, never a replacement; empty means a neutral voice at full quality |
| `configuration.md` | Workspace-specific values (the data folder and where each object lives, the read layer, Slack channel, CRM lost-deal fields, scheduled tasks), filled in during setup |

These are templates. Setup writes your own copies into the data folder in your Claude project; you never edit the ones in the repository.

### `rules/`
| File | What it holds |
|---|---|
| `analysis-rules.md` | Who counts as a competitor and in which group, how research is done, how signals are scored, and how the market is read as a whole |
| `operating-rules.md` | The gate, how the five skills work together, lost-deal data, how findings are saved to your profiles, sufficiency |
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

### `docs/`
| File | What it holds |
|---|---|
| [`how-it-works.md`](docs/how-it-works.md) | One page: the weekly rhythm, what you decide, what the system does |
| [`setup-guide.md`](docs/setup-guide.md) | Step-by-step install, first run and troubleshooting |
| [`skills-index.md`](docs/skills-index.md) | What each skill does, reads and writes |
| [`settings.md`](docs/settings.md) | Every operator setting, its default, and the file that owns it |
| [`data-contract.md`](docs/data-contract.md) | What the system stores, in what shape, and how skills read and write it |
| [`design-principles.md`](docs/design-principles.md) | Why the system is built this way, and the rules for changing it |
| [`history.md`](docs/history.md) | The change history of every rule, skill and template file and of the data contract, kept out of the files a run reads |

### `scripts/`
| File | What it checks |
|---|---|
| `check-data.py` | Every store in your data folder has the fields the data contract names. Each run uses it instead of opening every profile and tracker |
| `check-release.sh` | No term from your private denylist appears in a file in the repo. Run it before you publish |
| `check-refs.py` | Every section reference resolves in the two rulebooks. For anyone changing the method |
| `check-templates.py` | No content block is duplicated across templates. For anyone changing the method |

### `skills/`
Five Claude Skills, one folder per skill, each containing a `SKILL.md`. What each one reads and writes is in [`docs/skills-index.md`](docs/skills-index.md).

| Skill | What it does |
|---|---|
| `ci-system-setup` | Sets up the system once: who you are, your competitors, your topics, your voice, then your data folder |
| `weekly-digest` | Researches and scores the week, stops for your pick of three signals, then writes the digest and three short message options |
| `monthly-reality-check` | Checks every competitor's claims against what users and support pages show, and writes the monthly review |
| `competitor-profile-setup` | Builds a full profile for a new competitor, with its sources and a proposed group |
| `competitive-mission` | Answers one specific question on demand, such as research for a customer request |
All five install together as one plugin (see [Getting started](#getting-started)). The plugin also carries the rules and templates, so every skill reads them from the same version.

The weekly and monthly skills ship a small shape-check script beside their `SKILL.md` (`weekly-digest/digest_check.py`, `monthly-reality-check/monthly_check.py`). Each checks that an output has the required sections and teams before it is posted; it checks shape, not whether the content is right.

## The system in layers

Each layer solves a different failure mode, and each lives in its own files.

| Layer | Without it | Where it lives |
|---|---|---|
| Data inputs | Generic market noise | `your-workspace/`: `about-us.md`, `competitor-list.md`, `watch-list.md`, plus your lost deals |
| Analysis | The system guesses where to look and invents | `rules/analysis-rules.md`, `templates/evidence-registry.md` |
| Scoring | No way to tell talk from a real threat | `rules/analysis-rules.md`, the scoring model |
| Sufficiency | A failed search reads as a quiet market | `rules/operating-rules.md`, the sufficiency section |
| Memory | Every week starts blank | Your data folder: competitor profiles and the evidence registry, per `docs/data-contract.md` |
| Expression | Accurate but unread | `rules/language-guidelines.md`, `your-workspace/voice.md`, `templates/` |

About us is ordered from the most load-bearing to the most detailed, the same way the system reads it. It starts with what you are and what you are not, because every score reads against that line. Next come what you promise and where a competitor could hurt you. Together they form the lens. Then the file describes who buys, and the people inside the deal. Then it states where you are going and what you aim for this cycle, so a competitor's bet can be read as heading toward you or away. Then it lists where you lose, from real deals, not assumption, the weaknesses you defend, and your regulation coverage. It ends with the words that carry your position. Fill it in that order: an honest first section with a thin rest is worth more than a full document with a vague category.

`about-us.md` is read first: it's the lens every competitor signal gets judged through. `analysis-rules.md` and `operating-rules.md` are the rulebooks everything else follows, the first for how a signal is judged, the second for how the system runs. `language-guidelines.md` governs how output gets written once the rules have been applied. The template files are the concrete shapes output takes. `skills-index.md` ties the whole thing to the five skill files that do the work.

## Your data, in files you own

The source of truth is a plain data folder in your Claude project, `competitive-intelligence/`: markdown for documents and profiles, CSV for the registries and trackers. Every skill finds each object through the Data table in `configuration.md`, which lists where each kind of record lives, and the contract in `docs/data-contract.md`, never through a tool. The formats are what keep the data yours: every file is plain text you can export and take anywhere.

Only you and the system use that folder. Handing the system over means handing over the folder.

Everyone else reads a read layer: the place where each edition is published as a document, such as a Claude Doc, Notion or a Claude Artifact. Competitor profiles are published there too, reached from a profiles hub. On a Claude Artifact, the hub and every profile live on one page, shared once; elsewhere each profile has a page of its own. Each output works the same way on a Claude Artifact: one page, shared once, with a link for each edition. You choose it the first time you share an edition, so it never blocks setup. You can change it later. Switching never touches the data. Past editions stay where they were published. Pick the place your team will keep reading.

The read layer is not where you share. You share the link to each edition where your team talks, such as Slack or Microsoft Teams.

## Design principles

The system believes intelligence belongs to every department, that the operator is an editor in chief, not an analyst, that evidence outweighs claims, and that value compounds through rhythm. It is built so that every piece of content has exactly one home, no tool is load-bearing, and a gap in the search shows as a gap, never as a quiet market. Read [`docs/design-principles.md`](docs/design-principles.md) before you change a rule, a template or a skill.

## Keeping it current

Your intelligence updates itself. Every run writes what it learned into your data folder, dated and sourced, so the next run starts from there.

The method updates when you update the plugin in Claude, see [How do I get updates?](#how-do-i-get-updates). Your company content and your data live in your data folder, in your project, so an update never touches them. When an update adds a setting, the changelog names it, and the system proposes the line for your `configuration.md`. When an update renames a field or a value, your files keep working. Your next digest offers once to rename them for you, and changes nothing unless you say yes. Changes are listed in [`CHANGELOG.md`](CHANGELOG.md).

## Known risks

Three failure modes to watch for when you run this, each a case where the output looks better than the evidence behind it.

**Short text loses the rationale.** Compressing a finding to a single line can drop the reasoning behind a score or a recommendation, leaving the verdict without its basis. Keep the "why" visible rather than trimming to the shortest possible line.

**Time estimates are rough.** Any run-time figure in this repo rests on thin measurement, so treat it as an estimate per environment, not a guarantee, until you have timed your own runs.

**Drafts can inflate completion.** A well-formatted draft reads as more finished than it is: the shape can look complete while the data is thin or a step was skipped. Judge completeness by the data and the sufficiency check, not by how polished the draft looks.

## FAQ

### Before you fork

#### What if my data is thin?

Setup guides you. It grades each input and names what is missing. It tells you what filling each gap unlocks.

#### What can't it do?

It reads what is public. It cannot see paywalled sources or private information. It also does not know the day-to-day changes in your business and strategy. Keeping the system fed is your job as the operator. So is choosing what is worth sharing with others.

#### Where does my data go?

Your data folder lives in your Claude project, within your Claude account. Claude reads it to run the analysis. Your plan's data terms say how Claude handles what it reads.

The system reaches outside your project in these ways:

- **Web search.** It sends research queries to the web, such as competitor names and topics.
- **Public web pages.** It reads competitor websites, news and review pages, and the sources in your Evidence Registry.
- **Your read layer.** It publishes each edition where you chose. A Claude Doc or a Claude Artifact stays in your Claude account. Notion receives an edition only if you connect it.
- **Slack, only if you connect it.** It searches your channel for the post and reads its reactions and replies. It never posts. You share each post yourself.
- **Your CRM, only if you connect it.** It reads your lost deals.

Your team reads only what you publish, where you choose. This repo has no tracking: nothing comes back to us.

#### What does it cost to run?

The system runs inside your Claude plan, with no separate bill. What it uses is counted against your plan's limits, like any conversation. Here is one weekly digest, research and write together, by the size of your setup:

| Your setup | Tokens per weekly digest | Share of one 5-hour window on Pro | Share of the weekly limit on Pro | How we know |
|---|---|---|---|---|
| Small: 3 direct competitors, 2 topics | about 6 million | about 8% | about 2% | test runs, scaled to the app |
| Medium: 3 direct competitors, 15 in all, 5 topics | about 9 million | about 12% | about 3% | test runs, scaled to the app |
| Large: 8 direct competitors, 25 in all, 4 topics, months of history | about 13 to 15 million | about 15 to 20% | under 5% | measured in the app, two runs, November 2026 |

On a Max plan, divide the shares by five or by twenty, depending on your tier. A weekly digest takes about 15 minutes of run time.

Other runs, compared with one weekly digest: setup takes about a quarter of one, and the monthly review a little more than one. A month on a large setup, with four weekly digests and one monthly review, stays under 7% of the Pro weekly limit each week.

**Which plan.** Pro runs the system at every size above. Its real constraint is the 5-hour window: a large weekly digest takes up to a fifth of it. Schedule the digest at an hour when you do not work in Claude, such as early morning. Choose Max if you track many direct competitors, run the system for more than one company, or already use most of your Pro week for other work. When you reach a limit, Claude pauses until the limit resets, unless you turn on usage credits.

**What drives the cost.** Direct competitors first: the system reads each of them every week, quiet or not, while other competitors are read only when something changes. Then web searches, whose results are long. Then the length of the conversation, since each step re-reads what came before.

*Shares measured on 26 November 2026, with Opus 5.5. Plan limits change, so check your own Settings, Usage page.*

#### Do I need Notion?

No. Notion is supported as a place to publish editions, but the system does not depend on it. Your data lives in your own folder either way.

#### How do I get updates?

Updates do not reach you on their own. To get one:

1. On GitHub, open your fork and click **Sync fork**.
2. In Claude, open **Customize**, then **Plugins**, then **Competitive intelligence**.
3. Click **...**, then **Check for updates**, and wait for "Update available".
4. Click **Update**.

To see which copy you run, open the **Files** tab: its top line says when it was synced. Read that date, not the version number. Your data folder sits in your project, outside the plugin, so an update never touches it. Then check [`CHANGELOG.md`](CHANGELOG.md): when an update adds a setting, the system proposes the line for your `configuration.md`.

#### Can I change the templates or add an output?

Yes. Templates, voice, topics and cadence are all yours to shape. If you build something new, [open an issue](../../issues) and tell us what it is. It may become part of the repo or a new use case.

#### Is it proven?

It is proven on a long run: eighteen weekly editions in one company. It is proven on setup: it was deployed in two other organisations, in different fields. Its impact on teams and engagement is the subject of an article coming soon.

#### What's the license?

MIT. You can use it, fork it, change it and sell work built on it. Keep the license notice in your copy. See [`LICENSE`](LICENSE).

### Setting it up

#### Is a competitor only a direct rival?

No. Competitor is the umbrella word for every company your buyers weigh against you. Direct means a real threat. Partners, adjacent products and the alternatives buyers already use belong on the list too. Together they give the clearest picture of your market. The five groups are defined in [Who counts as a competitor](#who-counts-as-a-competitor).

#### Will the system find my competitors for me?

You know who your buyers compare you with. Your lost deals and your sales team are the evidence. So setup asks you for the list. It can propose up to five companies it found while reading what you gave it. It adds none without your yes. Once editions run, a block called New on your radar can show companies the run found while reading. It shows at most three, each tied to your topics, to a place where a competitor could hurt you, or to your buyers and your job. After you pick the three signals, the system asks about each one: direct, to watch, or not a competitor. To watch adds it to the competitors reported when something changes. It never adds a company to your list on its own.

#### I can't name 8 competitors from memory. What do I do?

That's normal: the operators we tested ran out of names too. Ask your sales team who comes up in calls. Open your lost-deal list. Look at the evaluations you won or lost. You can also start below 8. The first edition runs anyway, labelled low quality, and says what to add.

#### Is a longer list better?

More names help, as long as each one is qualified. What matters most is how critical each company is to your business. That is why the groups matter. Your direct competitors are read in full in every digest. Adjacent, partner and emerging competitors are reported only when a dated change clears the eventfulness bar. Restated claims and cosmetic rebrands never clear it. Alternatives buyers already use are read as market context. The monthly review then rereads every competitor, whatever its group. A direct competitor needs a recent lost deal, prospects naming it in active evaluations, or your own call. Name at least 8, at least 3 of them direct.

#### What does "to sort after your first digest" mean?

Setup only asks which of your competitors are direct. Every other name waits under "to sort", except the tools or defaults you name as alternatives buyers already use. After your first edition, the system shows what it found on each one. You then place each name in its group.

#### What is a "place where a competitor could hurt you"?

It is a dimension where a competitor getting better would cost you deals or ground. It completes the sentence "If a competitor got better at ___, we would lose deals." It is not a topic to follow. Topics live in your watch list.

#### Do I have to maintain the system every week?

No. Setup is done once, and the system enriches itself with every run. Your job is to tell it when something critical changes in your company. A new positioning, a new product or a new pattern in lost deals are examples. The system cannot see those on its own.

#### Does it run in the cloud?

Yes. Scheduled runs happen in your Claude account, so your computer can be off. Your data folder lives in your Claude project, and searches go to the web.

#### Why does the voice file matter?

Readers engage more with what sounds like their own company. The voice file makes every output speak your company's language: the words your teams use, and the way you name your product and your market. Readers feel it was made for them, by their company. They skip the friction of unfamiliar lingo. You usually find this material close to marketing or HR: a brand book, a tone guide, an internal glossary. Without it, the system writes clearly in a neutral voice. Don't settle for neutral: the closer it is to how your people speak, the more they read.

#### Can I run my first edition before setup is complete?

Yes. It runs at low quality and says so at the top. It also says what to add to reach full quality. Your first edition looks back 12 months, since there is no earlier one to start from. After that, each edition covers the time since the last one.

### Reading the outputs

#### How is a signal scored?

Every signal gets two marks. The first says whether it is real yet. 🗣️ Talk means announced or claimed, with nothing verified as shipped. 🔧 Implement means verified as shipped. The second mark says how much it could hurt you: 🔴 High (4 to 5), 🟡 Moderate (3) or ⚪ Low (1 to 2). The full method is in `rules/analysis-rules.md` §3.

#### Does a high score mean big news?

No. A high score means a high potential danger for your company. It does not mean a loud announcement. The score measures how close a signal lands to what you stand on. A loud announcement far from you stays low. A quiet change close to your position climbs.

#### Is Talk harmless?

No. Talk means a competitor announced something that is not yet verified as shipped. It can still hurt you. It carries reputational risk, and it shapes what buyers expect before anything exists. A buyer who heard the announcement may already compare you against it. That is why a pure announcement can score High when it strikes a place where a competitor could hurt you.

#### What do the source tags mean?

Each source says who is speaking. Self-declared means the company's own words: its site, its press release, its post. Independent, verified means a third party with no reason to favour them. Don't ignore self-declared sources. A signal told only by the company itself still counts. It stays talk until evidence shows it running, such as a help centre article or customer reviews. Details are in `rules/analysis-rules.md` §2.2.

#### Why are there companies on my candidate sheet that I never listed?

Your topics bring in market signals, whoever is behind them. So a company outside your list can show up because of what it did on a topic you follow. Up to three companies the evidence ties to you are also listed under New on your radar. None of them joins your list unless you say so.

#### One of my direct competitors changed its business. What happens?

The run notices. After you pick the three signals, it asks you to keep the company direct or to watch it instead. Until you answer, your choice stands. The system never changes a group on its own.

#### Does a quiet edition mean a quiet market?

Not necessarily. Before every weekly digest and monthly review, the system checks its own search. It checks that it searched the right places and found enough to choose from. When the search fell short, the candidate sheet says so and names the fix, and a monthly review also notes it in the edition. A quiet market is reported only after that check passes.

### Sharing it with your team

#### Who acts on the insights?

The system delivers intelligence. It does not manage projects or dispatch tasks, because it does not know who does what in your company. The strongest signals say what they mean for you. The optional What's for us line can name one action with the team it suits, such as sales, product or marketing. That area takes it further. Mapping your objectives and key results (OKRs) to the teams that own them is planned, so a signal can reach the right team more precisely. Assigning work or pinging colleagues is not part of the system yet. If you need it, [open an issue](../../issues) and tell us.

#### Where should I share it?

Sharing is not the same as publishing. The edition is published on your read layer. You then share its link where your team already talks: Slack, Microsoft Teams, Google Chat, an email digest or your intranet. Prefer a shared channel, where the people who care can find it and talk about it. Avoid a channel so busy that a weekly post gets buried. Timing matters as much as the place. Share on a day your teams have room to read. The message drafts are written for Slack, and engagement tracking reads Slack, but you can paste a draft anywhere your team talks. In many product teams, Monday and Friday are heavy with rituals and attention is low. Mid-week often works better. A post shared at the wrong moment gets pushed aside.

#### Nobody reacts to the post. Is it working?

Reactions are a weak measure. Readers often act on what they read without a click: in a sales call, a content plan or an answer to a buyer. Silence can mean different things. Each has a fix:

- **Not read.** Check the timing and the channel first.
- **Read but not acted on.** Say in your post which team each signal concerns.
- **Not seen as important.** Ask a manager to repost it. Their voice gives it authority.
- **No one carries it.** Find one or two ambassadors who share it in their own teams.

Ask a few readers what they did with the last edition. Their answers tell you which fix you need.

#### How much time does it take each week?

In one company's use, it takes about 20 to 25 minutes. Picking the three signals takes a few minutes. The rest goes to reading the edition closely before sharing it. Keep the cadence steady. Readers build a picture of the market edition after edition, and a regular rhythm is what makes that work.

### Your data and memory

#### If I edit the published page, does the data change?

No. Your data folder is the source of truth. Published pages are copies for your readers. The next run reads the folder, not the page.

#### Is this the same as Claude's memory?

No, it works alongside it. Claude has its own memory across conversations. The system also builds its own. Every run writes what it learned into your competitor profiles. Your evidence registry grows as profiles are set up. Each signal is kept with its date, its source and how sure the system is of it. That memory lives in your data folder ([Your data, in files you own](#your-data-in-files-you-own)). It survives any conversation, and it travels with the folder when you hand the system over. Each new run starts from it. It can tell a new signal from an old one, follow up on what it flagged before, and spot a competitor going quiet.

## For a fork

Five files are specific to whoever's running this and need to be replaced with your own. Four hold your company content: `about-us.md`, `competitor-list.md`, `watch-list.md` and `voice.md`. The fifth, `configuration.md`, holds your settings. Each of these files explains inside what to fill in, and `watch-list.md` ends with how to choose your topics. Everything else defines a methodology rather than any one company's content, and travels as-is. The `ci-system-setup` skill exists specifically to walk you through that replacement.

If you find company-specific content in any other file, that's a defect in this system, not something to work around.

**Publishing your fork.** Before you publish, run `scripts/check-release.sh`. It fails the release if any term in your private `.release-denylist` appears in a tracked file: your company, your people, your customers and deals, and the competitors you actually track. The denylist is gitignored on purpose, since committing it would publish exactly what it protects. Start from `.release-denylist.example`. The full rule is in [`CONTRIBUTING.md`](CONTRIBUTING.md).

---

Built by [@chagoz](https://github.com/chagoz). Questions or issues? [Open an issue](../../issues).
