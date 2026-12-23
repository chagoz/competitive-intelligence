# Setup Guide, Installing the Competitive Intelligence System

*A simple checklist to get everything running on a new Claude account. Follow the steps in order: some depend on the one before.*

*December 1, 2026*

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
- [ ] Slack connected, not needed for now. The system never posts, and reading reactions and replies to your posts waits until posting is automated. You can post the message in any chat tool without connecting it.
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

**Only use Claude Code?** To use the system, open the Claude app (desktop, web or phone) and follow **From GitHub** above. The system does not run in Claude Code (the terminal app), because setup needs a Claude project. In Claude Code, the plugin only lets you read or edit the method files:
```
/plugin marketplace add <your-github-name>/competitive-intelligence
/plugin install competitive-intelligence@competitive-intelligence
```

**Why a plugin:** everything the method needs travels together and updates in one step when you update the plugin (see [Getting updates](#getting-updates)). In the Claude app, you never upload or edit a method file by hand.

---

## Step 2: Create a project

- [ ] Open **Projects** and create a new one, for example "[Your Company] Competitive intelligence".
- [ ] Start a conversation inside it.

**Why a project:** your data lives there, in a folder named competitive-intelligence/ that setup creates. Every conversation and every scheduled run in the project reads and writes it, and you can open it from any device.

---

## Step 3: Run setup

- [ ] In the project's conversation, type `/ci-system-setup`, or write `set up competitive intelligence system`.

**Read what you already have.** Setup asks for anything that says who you are (a pitch deck, your website, a one-pager), your competitors (names are enough), and anything else handy. It reads your files, picks up your voice from them, asks short skippable questions only for what is still missing, and writes your four documents (About Us, Competitor List, Watch List, Voice) into the data folder once you confirm its closing recap. That recap is the one yes setup asks for. It builds your data folder at the same time, without asking, and says both in one message. No files at all is fine: say so and it asks a few short questions instead.

**Your first digest.** Setup then offers your first digest in one short message. When something you did not skip is still missing, such as a third direct competitor, it names that one thing: add it there, or run the digest now, at low quality. A question you skipped is never asked again there. When nothing is missing, choose **Run my first digest**. Your first digest looks back 12 months.

**Cadence and scheduling.** You choose when the Weekly Digest and the Monthly Reality Check run. After your first digest, scheduling the weekly run is the first of four things it offers to set up: you pick the day and time, and Claude creates the scheduled task in your project, with the prompt `run competitive digest`. A day your team is less busy works best, such as Tuesday morning ([Which day should the weekly run happen?](using-the-system.md#which-day-should-the-weekly-run-happen)). You can change it any time in **Scheduled**. If Claude cannot create it, it gives you the steps instead, the same as for the monthly task, which you create yourself: in the project, open **Scheduled**, then **Add**, write `run monthly reality check`, pick the day and time, and set the permission mode to auto, so it runs on its own. Scheduled tasks run in the cloud, so your computer can be off. A task Claude creates may stop and wait for your approval on a website it reads, when its permission mode is not auto: open it in **Scheduled** and set the permission mode to auto ([FAQ](faq.md#my-scheduled-run-stops-to-ask-for-approval-what-do-i-do)).

**When a scheduled run is ready.** Claude sends a notification to your phone. The run then waits for your pick in the task's own conversation, in your Claude project. Reply in that conversation with your picks: the signals for a digest, or the learnings for a monthly review. The system then writes the edition there. If you open a new conversation instead, the research starts over.

Where your team reads the editions is asked once, right after you pick your first three signals: a Claude Doc, Notion, a Claude Artifact, or only here in the conversation. Your answer also starts the writing, and it is kept in your settings, so it is never asked again. If you pick Notion, the run builds the home page and the profiles database it needs, with no question. The message that hands over your digest gives its link and says how to share the page once. Then comes the short version, ready to paste in any chat tool.

---

## Step 4: Test that it actually works

Run through these checks before trusting the system day to day:

- [ ] **Weekly digest test.** Let it finish a full run, check the edition looks right, and that it stopped and asked you to confirm the top 3 before writing anything (it should never skip this).
- [ ] **Slack test, if connected.** Check the post options the system drafts for your chat tool. Then check that it gives you the chosen post, ready to paste.
- [ ] **CRM test, if connected.** After your first digest, run the monthly reality check and confirm the lost-deal table has real numbers in it, not an empty table or an error.

---

## What it costs

What a run costs, by the size of your setup, and which plan to choose: [What it costs](../README.md#what-it-costs) in the README.

---

## Getting updates

**Each run tells you when a new version is out.** One line names the version and what it brings. On the weekly digest, it comes after the digest, as the first row of the improvements message, so your pick and your edition come first. Other runs show it at the start. Say **update** and Claude walks you through the steps below, one at a time. To get an email too, follow the releases: on this repository's GitHub page, click **Watch**, then **Custom**, tick **Releases** and click **Apply**.

**The version number tells you what an update asks of you.** A version has three numbers, such as 1.4.2. The first rises when you have something to do, or when the system judges differently. After such an update, your next run shows a short note once, in the same place as that line: what changed, what it gives you, and what you do. The middle number rises for something new you will see, with nothing to do. The last one rises for a fix.

**In the Claude app**, your copy follows your fork. With **Sync automatically** on, it updates by itself once your fork has the new version. To get one sooner, or if a run still names a newer version:

1. On GitHub, open your fork and click **Sync fork**.
2. In Claude, open **Customize**, then **Plugins**, then **Competitive intelligence**.
3. Click **...**, then **Check for updates**, and wait for "Update available".
4. Click **Update**.

**In Claude Code**, where you read or edit the method files, you can switch on auto-update once and updates arrive on their own: type `/plugin`, open **Marketplaces**, pick this one and switch on auto-update. Without it, type `/plugin marketplace update competitive-intelligence` to get one. If your marketplace is a fork, click **Sync fork** on GitHub first, with auto-update on or off. An update only brings what your fork holds. A run still names a newer version until your copy has it.

If you installed from a file, download the new version from this repository and upload it again in **Customize**, **Plugins**.

To see which copy you run, open the **Files** tab: its top line says when it was synced. Your data folder sits in your project, outside the plugin, so an update never touches it. Then check [CHANGELOG.md](../CHANGELOG.md): when an update adds a setting, the system proposes the line for your configuration.md.

When an update renames a field or a value, your files keep working. Your next run renames them in your files for you. Only the labels change, never what they say.

---

## If something breaks

The most common problems and their fix are in the FAQ: [Something broke](faq.md#something-broke).

---

*This system was built for and by a real company's competitive intelligence practice, then generalised for anyone to fork. The four documents that need your own answers are About Us, Competitor List, Watch List and Voice, plus your settings in configuration.md. They are written for you. Everything else is reusable method as is. If you find company-specific content in any other file, that is a defect in this system, not something to work around: [open an issue](../../../issues).*
