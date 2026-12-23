# Competitive Intelligence System

Competitive intelligence becomes a rhythm every company runs, not a role only big ones afford.

![This walkthrough takes 31 seconds. You confirm what the system will watch. You pick the week's three signals. You share the short version of your digest with your team. Then the system runs by itself every Tuesday.](docs/media/groundline-teaser.gif)

*Demo with fictional data. Groundline and every company shown are invented; the EU regulation cited is real. [Watch the full walkthrough, 2:23 (MP4)](https://github.com/chagoz/competitive-intelligence/releases/download/demo-media/groundline-long.mp4).*

Market intelligence on every time lens, from weekly signals to long-term trends. A scheduled system does the watching, a human editor in chief does the gating, and every department reads and acts on the same scored truth.

Built for companies with no dedicated competitive intelligence team. One operator, often in product or marketing, runs it with what they already know: their positioning, their competitors, their lost deals.

## Why it matters

**Three promises**

- **The system watches.** On schedule, with your computer off, on every time lens, from the weekly signal to the long-term shift.
- **A human gates.** You are the editor in chief: you select and validate, never carrying the analyst's grind.
- **Every department reads and acts.** One scored truth, shared, so teams sharpen their daily decisions and talk to each other.

**Remove effort, keep judgment.** Watching a market well means scanning, qualifying, scoring and writing for every department, every week. A small team cannot put someone on that full time: it would cost far more than it returns. With the system, the cost is marginal: it runs inside your Claude plan, with the equivalent of a few dollars of compute a week, and takes 20 to 25 minutes of your time. Your teams see what competitors do clearly, early enough to anticipate it, at low effort.

**Less noise, more meaning.** A competitor's announcement reaches your readers already qualified, scored against what you stand on, and written in your company's words. Anyone gets the point in one read.

![Before: a competitor's own announcement, hype included. After: the same news as a digest signal, scored Talk and High 5/5, with one line on why it matters to us](docs/media/groundline-before-after.png)

The story behind it, and why competitive intelligence is a design problem: [read the article](https://medium.com/design-bootcamp/competitive-intelligence-is-a-design-problem-d2265be3fd36).

New to these words? They are defined in the [glossary](docs/glossary.md).

## What lands every week

The system runs on a schedule you set, as a scheduled task in your Claude project, with your computer off. After your first digest, you pick the day and Claude creates the task. Each week follows the same steps.

1. **You receive a prioritised list of signals.** The system scans your competitors and the topics you follow, scores each signal as a threat, and ranks them. You get more candidates than there are slots.
2. **You pick what matters most to your company.** The three signals you pick lead the edition. This is your one weekly decision.
3. **You receive two things to share:** the full digest, with its link, then a short message that acts as a hook, ready to paste with that link.

**A short message, the hook.** Three signals in one line each, with a link to the digest. The system drafts three options, each from a different angle. You paste the one you prefer where your team talks: Slack or any other chat tool. Anyone in the company reads it in seconds.

**The full digest, one click away.** Deeper, and still built for a fast read. It always runs in the same order:

- **Three things to remember:** the three signals you picked, each with what it means for you.
- **This week in AI** and **Regulation watch:** the topics that cut across your market.
- **Follow-up tracker:** what happened to the signals flagged in earlier editions.
- **Competitor pulse:** your direct competitors every week, and the others when something changed.
- **Opportunities:** where your company could take a lead.
- **Next week watch list:** what to look out for.

![Side by side: on the left, the short message posted in a team chat, with three signals in one line each, a question to the channel, a Read more link, the team's reactions and replies. On the right, the full digest it links to: the title, a one-line summary of the week, the legend, then the three things to remember, each with its two marks and its source](docs/media/groundline-hook-and-digest.png)

*Left, the short message your team sees in its chat. Right, the full digest behind its Read more link.*

Each signal carries two marks: whether it is real yet, and how much it could hurt you. One look tells a reader if it is only said or already built, and how dangerous it is for you.

![The competitor pulse of a digest: three competitors, each with its two marks and one line on what it means for us, then the legend](docs/media/groundline-scoring.png)

[See a full sample digest](docs/examples/groundline-weekly-digest.md).

### Beyond the week

- **Every month, a monthly review.** It checks every competitor's claims against what users and support pages show, and adds the long-term view.
- **When one question takes over, a flash report.** It replaces the weekly digest when a week's research converges on one question with a live business consequence, researched in depth.
- **On demand, a mission.** It answers one specific question, such as research for a customer request.
- **Always, your competitor profiles.** Every run updates them, so the picture of each competitor stays current. Each profile links a competitor's signals into stories: a problem it writes about, then a webinar, then a feature. A story shows once it has three steps, and your digest follows each new step.

![The weekly digest, the monthly review and a mission side by side, then the competitor profiles list where one competitor rises, then its full profile](docs/media/groundline-system.gif)

How the week runs, what you decide and how to read each output: [Using the system](docs/using-the-system.md).

## What you need

**Required**

| What | Why |
|---|---|
| A paid Claude plan (Pro is enough, see [What it costs](#what-it-costs)) | The plugin, the project and scheduled tasks run there, on the desktop app, the web or your phone |
| A Claude project | Your data lives there, in a folder setup creates. Scheduled runs reach it with your computer off |

**Choose one way to install**

| Way | What it means |
|---|---|
| From GitHub, recommended | Needs a GitHub account. You fork this repository and add your fork as a plugin marketplace in Claude. Updates arrive in a few clicks, and each run tells you when one is out. To get an email too, follow this repository's releases: **Watch**, then **Custom**, then **Releases** |
| From a file | Possible, not recommended. You download the plugin and upload it in Claude, and you lose the updates: you download it again for each new version |

**Optional**

| What | What it adds |
|---|---|
| Notion | A place to publish editions. Without it, your team reads on a Claude Doc or a Claude Artifact |
| Slack or another chat tool | Where you post the short message that links to each edition. Reading reactions and replies waits until posting is automated |
| Your CRM (customer relationship management tool) | Lost deals sharpen the system. Drop a closed-lost export or a list of lost deals at setup, or connect a CRM that has a Claude connector for the monthly pull. Attio, Close, HubSpot, Pipedrive, Salesforce, Zoho CRM and others have one: [which CRMs work](docs/faq.md#which-crms-can-the-system-read) |

## What it costs

The system runs inside your Claude plan, with no separate bill. What it uses is counted against your plan's limits, like any conversation. Here is one weekly digest, research and write together, by the size of your setup:

| Your setup | Tokens per weekly digest | Same work at API prices, Opus 5.5 | Share of one 5-hour window on Pro | Share of the weekly limit on Pro | How we know |
|---|---|---|---|---|---|
| Small: 3 direct competitors, 2 topics | about 6 million | about $2.50 | about 8% | about 2% | test runs, scaled to the app |
| Medium: 3 direct competitors, 15 in all, 5 topics | about 9 million | about $3.50 | about 12% | about 3% | test runs, scaled to the app |
| Large: 8 direct competitors, 25 in all, 4 topics, months of history | about 13 to 15 million | about $5 to $6 | about 15 to 20% | under 5% | measured in the app, two runs, November 2026 |

The token count looks high, but about 97% of it is cached rereading: at each step, Claude reads the instructions and the conversation again. Claude bills that rereading at a twentieth of the normal input price. That is why 13 million tokens cost about $5, not $50.

On a Max plan, divide the shares by five or by twenty, depending on which Max plan you have. The research pass of a weekly digest, up to your pick, takes 9 to 18 minutes of run time. We measured it on seven scheduled runs on a large setup in December 2026. Each run opened about 90 to 125 web pages, and no page was refused by a limit.

Other runs: setup, including building your data folder, takes about 6 million tokens, about $2. The monthly review costs a little more than one weekly digest. A month on a large setup, with four weekly digests and one monthly review, stays under 7% of the Pro weekly limit each week.

**Which plan.** Pro runs the system at every size above. Its real constraint is the 5-hour window: a large weekly digest takes up to a fifth of it. Schedule the digest at an hour when you do not work in Claude, such as early morning. Choose Max if you track many direct competitors, run the system for more than one company, or already use most of your Pro week for other work. When you reach a limit, Claude pauses until the limit resets, unless you turn on usage credits.

**What drives the cost.** Direct competitors first: the system reads each of them every week, quiet or not, while other competitors are read only when something changes. Then web searches, whose results are long. Then the length of the conversation, since each step re-reads what came before. Your history does not add to it over time: once a month, after your yes, anything older than six months moves to an archive the weekly digest never reads.

**Picking late costs more.** The run stops at your pick list and keeps its research ready for about one hour. Pick within that hour and the write run reuses it. Pick later and the write run reads the whole conversation again, without the cached-rereading discount. Any delay past the hour costs about the same. On one large-setup run in December 2026, a pick 12 hours late added about $4.75 at API prices. If your digest runs while you are away, as suggested above, expect this extra cost. A late pick still works. It only costs more.

*Shares measured on 26 November 2026, with Opus 5.5. API prices from platform.claude.com, checked on 7 December 2026. Plan limits and prices change, so check your own Settings, Usage page.*

## Get started

1. **Add the plugin.** Fork this repository to your GitHub account first, then add your fork in Claude under **Customize**, **Plugins**. A downloaded file works too, without updates.
2. **Create a Claude project.** Your data folder will live there.
3. **Run setup.** In the project, type `/ci-system-setup`. It captures who your company is, your competitors, your topics and your voice, then builds your data folder.

Setup takes about 10 minutes if you drop files, and about 25 if you answer questions. It shows you what it understood. It asks only for what is still missing. Before your first digest, it names the one thing still missing that matters most, if there is one.

![This shows setup in fast-forward. You drop your files. You see what the system understood. You answer the questions about what is missing. You confirm the summary once. Then your first digest is ready to run.](docs/media/groundline-setup.gif)

Both ways to install, every step and the first run: [Setup guide](docs/setup-guide.md).

Want a quick look first? [starter-prompt.md](starter-prompt.md) runs one research pass in a single conversation, with no install.

## Your data stays yours

Your data lives in a plain folder in your Claude project: markdown and CSV files you can export and take anywhere. Only you and the system use that folder. Your team reads each edition where you publish it, such as a Claude Doc, Notion or a Claude Artifact. This repo has no tracking: nothing comes back to us.

![Your data stays in your project, then your team reads the edition in the tool it already uses](docs/media/groundline-readable.gif)

Everything the system reads and sends outside your project: [FAQ, Your data and privacy](docs/faq.md#your-data-and-privacy).

## Go deeper

| Page | Read it when | What it answers |
|---|---|---|
| [Setup guide](docs/setup-guide.md) | You install the system | Every install step, the first run, getting updates |
| [Using the system](docs/using-the-system.md) | You run it week to week | How the week runs, your competitors and their groups, how to read each output, how to share it with your team |
| [FAQ](docs/faq.md) | You have a question | How it differs from an AI search, when to trust it, how to measure success, your data and privacy, what to do if something breaks |
| [Glossary](docs/glossary.md) | A word is unclear | Every word the system uses, in plain words |

For anyone changing the method: [settings](docs/settings.md), [skills and repo map](docs/skills-index.md), [data contract](docs/data-contract.md), [design principles](docs/design-principles.md), [design system](docs/design-system.md), [contributing](CONTRIBUTING.md) and the [changelog](CHANGELOG.md).

## License

MIT. You can use it, fork it, change it and sell work built on it. Keep the license notice in your copy. See [LICENSE](LICENSE).

---

Built by [@chagoz](https://github.com/chagoz). Questions or issues? [Open an issue](../../issues).
