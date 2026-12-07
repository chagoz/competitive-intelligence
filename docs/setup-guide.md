# Setup Guide, Installing the Competitive Intelligence System

*A simple checklist to get everything running on a new Claude account. Follow the steps in order: some depend on the one before.*

*[Your name] x Claude · December 1, 2026*

---

## Before you start

You'll need:
- [ ] A paid Claude plan (Pro is enough)
- [ ] A GitHub account, to add the system from its repository
- [ ] Notion connected to that account, with access to your workspace, if Notion is where your readers read the outputs
- [ ] Slack connected, if you want digest posts distributed there (optional)
- [ ] Your CRM connected, if you want lost-deal data in the monthly reality check (optional, the system works without it)

If any connector (Notion, Slack, your CRM) isn't available yet, that's usually an admin setting on Team or Enterprise plans. Ask whoever manages your workspace to turn it on.

Nothing needs to run on your computer. The system lives in your Claude account, so it works from the desktop app, the web and your phone, and scheduled runs happen with your computer off.

---

## Step 1: Add the plugin

The method (the skills, the rules and the templates) installs as one plugin, straight from GitHub.

- [ ] Fork this repository to your own GitHub account. The plugin dialog lists your own repositories, and a fork lets you adapt the method if you want to.
- [ ] In Claude, open **Customize**, then **Plugins**, then **Add**, then **Add marketplace**, then **Add from a repository**.
- [ ] Pick your fork from the list, keep **Sync automatically** on, and click **Sync**.
- [ ] Open **Competitive intelligence** in the list and click **Install**.

**Why a plugin:** everything the method needs travels together and updates from the repository when you update the plugin in Claude (see [How do I get updates?](../README.md#how-do-i-get-updates)). You never upload or edit a method file by hand.

---

## Step 2: Create a project

- [ ] Open **Projects** and create a new one, for example "[Your Company] Competitive intelligence".
- [ ] Start a conversation inside it.

**Why a project:** your data lives there, in a folder named `competitive-intelligence/` that setup creates. Every conversation and every scheduled run in the project reads and writes it, and you can open it from any device.

---

## Step 3: Run setup

- [ ] In the project's conversation, type `/ci-system-setup`, or write `set up competitive intelligence system`.

Setup runs these steps in order. Each is tracked in `configuration.md`, so if you stop partway through, writing `continue setup` later picks up where you left off.

**Read what you already have.** Setup asks for anything that says who you are (a pitch deck, your website, a one-pager), your competitors (names are enough), and anything else handy. It reads your files, picks up your voice from them, asks short skippable questions only for what is still missing, and writes your four documents (About Us, Competitor List, Watch List, Voice) into the data folder once you confirm what it read. No files at all is fine: say so and it asks a few short questions instead.

**Create the data folder.** Setup shows the folders and files it will create in the project, waits for your yes, then creates them, `configuration.md` included. You never create, upload or edit a file yourself. When a setting changes later, the system shows you the changed lines and saves them once you confirm.

**First competitor evidence batch.** Setup shows your direct competitors and asks whether to research all of them now or a smaller batch first. **Say yes to something here.** Skipping this step is the most common way setup goes wrong: the structure gets built but stays empty.

**Cadence and scheduling.** Setup suggests when the Weekly Digest and the Monthly Reality Check should run. Create each one as a scheduled task inside the project: **Scheduled**, then **Add**. Write `run competitive digest` for the weekly task and `run monthly reality check` for the monthly one, then pick the day and time. Scheduled tasks run in the cloud, so your computer can be off. Create these tasks yourself, and check that each one can run without asking for approval. A task that Claude creates for you from a conversation can stop on the source addresses it reads, because nobody is there to approve them.

Where your team reads the editions is chosen later, the first time you share one: one message shows where your readers already read next to the place that fits, and you pick a letter. If you pick Notion, setup then builds the Notion pages it needs, one at a time, each confirmed before it is created.

---

## Step 4: Test that it actually works

Run through these checks before trusting the system day to day:

- [ ] **Weekly digest test.** Let it finish a full run, check the edition looks right, and that it stopped and asked you to confirm the top 3 before writing anything (it should never skip this).
- [ ] **Slack test, if connected.** Check the Slack post options it drafts, and that it asks where to post rather than posting automatically.
- [ ] **CRM test, if connected.** Run the monthly reality check and confirm the lost-deal table has real numbers in it, not an empty table or an error.

---

## Quick reference, if something breaks later

| Problem | Most likely cause |
|---|---|
| Setup says it needs a project | The conversation isn't inside a Claude project. Open Projects, create one, start a conversation in it, then write `continue setup` |
| A skill can't find the data folder | The conversation or scheduled task isn't in the project that holds `competitive-intelligence/` |
| A run stops and asks which of two files to keep | A file was uploaded with the same name as one the system wrote. Keep the system's, and remove the upload |
| The plugin shows a warning after sync | Open **Manage marketplaces** to read it, then sync again after the fix lands in the repository |
| Claude can't find a Notion page | The title in `configuration.md` doesn't match the actual page title, or Claude doesn't have Notion access turned on |
| Slack post doesn't send | Claude never sends it automatically: check it's asking you where to post |
| CRM data comes back empty | Your CRM isn't connected, or the field names in `configuration.md` don't match your workspace. See `operating-rules.md` §8 for what it expects |
| The data folder exists but everything is empty | The first competitor evidence batch never ran. Write `continue setup` and say yes when it offers to research your direct competitors |

---

*This system was built for and by a real company's competitive intelligence practice, then generalised for anyone to fork. The four documents that need your own answers are About Us, Competitor List, Watch List and Voice. Everything else is reusable method as is.*
