# Setup Guide, Installing the Competitive Intelligence System

*A simple checklist to get everything running on a new Claude account. Follow the steps in order: some depend on the one before.*

*[Your name] x Claude · December 1, 2026*

---

## Before you start

**Required**
- [ ] A paid Claude plan (Pro is enough)
- [ ] A Claude project, created in Step 2

**Choose one way to install**, in Step 1
- [ ] From GitHub, recommended. It needs a GitHub account, and updates arrive in a few clicks.
- [ ] From a file, possible but not recommended. You lose the updates: you download the plugin again for each new version.

**Optional**
- [ ] Notion connected, if Notion is where your readers read the editions. Without it, they read on a Claude Doc or a Claude Artifact.
- [ ] Slack connected, if you want the system to read reactions and replies to your posts. You can post the message in any chat tool without connecting it.
- [ ] Your CRM connected, if you want lost-deal data pulled for the monthly review. You can also drop a lost-deal export at setup.

If any connector (Notion, Slack, your CRM) isn't available yet, that's usually an admin setting on Team or Enterprise plans. Ask whoever manages your workspace to turn it on.

Nothing needs to run on your computer. The system lives in your Claude account, so it works from the desktop app, the web and your phone, and scheduled runs happen with your computer off.

---

## Step 1: Add the plugin

The method (the skills, the rules and the templates) installs as one plugin. Pick one way.

**From GitHub** (recommended)
- [ ] Fork this repository to your own GitHub account. The plugin dialog lists your own repositories, and a fork lets you adapt the method if you want to.
- [ ] In Claude, open **Customize**, then **Plugins**, then **Add**, then **Add marketplace**, then **Add from a repository**.
- [ ] Pick your fork from the list, keep **Sync automatically** on, and click **Sync**.
- [ ] Open **Competitive intelligence** in the list and click **Install**.

**From a file** (possible, not recommended: updates no longer reach you)
- [ ] On this repository's page, click **Code**, then **Download ZIP**.
- [ ] In Claude, open **Customize**, then **Plugins**, choose the upload option, and select the file.

**Why a plugin:** everything the method needs travels together and updates in one step when you update the plugin (see [Getting updates](#getting-updates)). You never upload or edit a method file by hand.

---

## Step 2: Create a project

- [ ] Open **Projects** and create a new one, for example "[Your Company] Competitive intelligence".
- [ ] Start a conversation inside it.

**Why a project:** your data lives there, in a folder named competitive-intelligence/ that setup creates. Every conversation and every scheduled run in the project reads and writes it, and you can open it from any device.

---

## Step 3: Run setup

- [ ] In the project's conversation, type `/ci-system-setup`, or write `set up competitive intelligence system`.

Setup runs these steps in order. Each is tracked in configuration.md, so if you stop partway through, writing `continue setup` later picks up where you left off.

**Read what you already have.** Setup asks for anything that says who you are (a pitch deck, your website, a one-pager), your competitors (names are enough), and anything else handy. It reads your files, picks up your voice from them, asks short skippable questions only for what is still missing, and writes your four documents (About Us, Competitor List, Watch List, Voice) into the data folder once you confirm what it read. No files at all is fine: say so and it asks a few short questions instead.

**Create the data folder.** Setup shows the folders and files it will create in the project, waits for your yes, then creates them, configuration.md included. You never create, upload or edit a file yourself. When a setting changes later, the system shows you the changed lines and saves them once you confirm.

**First competitor evidence batch.** Setup shows your direct competitors and asks whether to research all of them now or a smaller batch first. **Say yes to something here.** Skipping this step is the most common way setup goes wrong: the structure gets built but stays empty.

**Cadence and scheduling.** Setup suggests when the Weekly Digest and the Monthly Reality Check should run. Create each one as a scheduled task inside the project: **Scheduled**, then **Add**. Write `run competitive digest` for the weekly task and `run monthly reality check` for the monthly one, then pick the day and time. Scheduled tasks run in the cloud, so your computer can be off. Create these tasks yourself, and check that each one can run without asking for approval. A task that Claude creates for you from a conversation can stop on the source addresses it reads, because nobody is there to approve them.

Where your team reads the editions is chosen later, the first time you share one: one message shows where your readers already read next to the place that fits, and you pick a letter. If you pick Notion, setup then builds the Notion pages it needs, one at a time, each confirmed before it is created.

---

## Step 4: Test that it actually works

Run through these checks before trusting the system day to day:

- [ ] **Weekly digest test.** Let it finish a full run, check the edition looks right, and that it stopped and asked you to confirm the top 3 before writing anything (it should never skip this).
- [ ] **Slack test, if connected.** Check the Slack post options it drafts (named after your tool: Teams post options on Teams), and that it asks where to post rather than posting automatically.
- [ ] **CRM test, if connected.** Run the monthly reality check and confirm the lost-deal table has real numbers in it, not an empty table or an error.

---

## What it costs

What a run costs, by the size of your setup, and which plan to choose: [What it costs](../README.md#what-it-costs) in the README.

---

## Getting updates

**Each run tells you when a new version is out.** It opens with one line naming the version and what it brings. Say **update** and Claude walks you through the steps below, one at a time. To get an email too, follow the releases: on this repository's GitHub page, click **Watch**, then **Custom**, tick **Releases** and click **Apply**.

**The version number tells you what an update asks of you.** A version has three numbers, such as 1.4.2. The first rises when you have something to do, or when the system judges differently. After such an update, your next run opens once with a short note: what changed, what it gives you, and what you do. The middle number rises for something new you will see, with nothing to do. The last one rises for a fix.

**In the Claude app**, your copy follows your fork. With **Sync automatically** on, it updates by itself once your fork has the new version. To get one sooner, or if a run still names a newer version:

1. On GitHub, open your fork and click **Sync fork**.
2. In Claude, open **Customize**, then **Plugins**, then **Competitive intelligence**.
3. Click **...**, then **Check for updates**, and wait for "Update available".
4. Click **Update**.

**In Claude Code**, you can switch on auto-update once and updates arrive on their own: type `/plugin`, open **Marketplaces**, pick this one and switch on auto-update. Without it, type `/plugin marketplace update competitive-intelligence` to get one. If your marketplace is a fork, click **Sync fork** on GitHub first, with auto-update on or off. An update only brings what your fork holds. A run still names a newer version until your copy has it.

If you installed from a file, download the new version from this repository and upload it again in **Customize**, **Plugins**.

To see which copy you run, open the **Files** tab: its top line says when it was synced. Your data folder sits in your project, outside the plugin, so an update never touches it. Then check [CHANGELOG.md](../CHANGELOG.md): when an update adds a setting, the system proposes the line for your configuration.md.

When an update renames a field or a value, your files keep working. Your next digest offers once to rename them for you, and changes nothing unless you say yes.

---

## If something breaks

The most common problems and their fix are in the FAQ: [Something broke](faq.md#something-broke).

---

*This system was built for and by a real company's competitive intelligence practice, then generalised for anyone to fork. The four documents that need your own answers are About Us, Competitor List, Watch List and Voice, plus your settings in configuration.md. Setup writes all five for you. Everything else is reusable method as is. If you find company-specific content in any other file, that is a defect in this system, not something to work around: [open an issue](../../../issues).*
