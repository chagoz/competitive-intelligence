# run-after-pick-docs: The docs say what the run really does after the pick

Written by the test writer from the ticket's brief and criteria only, before
the build. Value: a stranger replies to the scheduled run where it waits,
instead of starting a second paid run, and no doc promises a step the run
does not take.

What a real scheduled run did on 15 December 2026 (plugin 2.24.0): a
scheduled weekly digest task ran its research, sent a push notification to
the operator's phone (research done, waiting for your pick), then waited
for the pick in the scheduled task's own conversation inside the Claude
project. The operator replied there, and the write pass (the digest and the
short message) ran in that same conversation. The task ran in auto
permission mode; no approval prompt reached anyone.

Run a test as `python3 -I -B tests/tickets/run-after-pick-docs/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network. Tests only read files in <pr_root>.

Reading chosen (the interface contract the tests are written against):
- **Rules, not wording.** The builder phrases every fix freely. Tests look
  for the parts of each fact (accepted forms are listed in each test's
  docstring), and for the old claim being gone.
- **The docs.** README.md and every docs/*.md, except docs/history.md (it
  quotes old claims on purpose) and docs/checks.md (the repository gate,
  not a run). HTML comments are removed before reading. C3's intent check
  also reads your-workspace/configuration.md, since the operator reads that
  template's notes in their own copy.
- **C1, one passage.** A unit naming a scheduled run or task plus the next
  three units under the same heading must together say: a notification
  (notification, notify, push or alert; not negated, so "you get no
  notification" does not count), a wait, the task's own conversation
  (its / the task's / that / the same / own conversation, chat or thread,
  or "the conversation the (or your) task opened / started / runs in";
  "this chat" does not count), the project, and a reply (reply, answer,
  respond). Any
  doc may hold it; the setup guide's scheduling step is the natural place.
  No sentence may still say a scheduled run never writes the page, digest
  or edition (docs/skills-index.md, Status, on 2.24.0) unless it bounds it
  (until, before, unless, once, after). "Never posts to Slack" stays true
  and is not read.
- **C2, the setting.** The scheduling step is the "Cadence and scheduling"
  passage of docs/setup-guide.md (a heading or a bold lead, to the next
  heading or rule). The setting is auto permission mode. The step must
  name it: "auto mode", "Auto permission(s)", "auto-approve /
  auto-accept", "permission mode" with "auto" a few words later,
  "Permissions: Auto", or "Auto" a few words before "permission(s)"
  ("Choose Auto under Permissions"). Only not, never, n't or no in the two
  words just before "auto" negate it; "run without approval in auto
  permission mode" names it.
- **C3, four sub-checks, each a contradiction on 2.24.0** (the update
  notice is the exception, see below):
  - *Slack asks where to post.* The run never posts: it hands you the
    chosen post to paste (weekly-digest Phase 2 Step 6, "Do not auto-post").
    It asks once which tool readers use (the ping question, operating-rules
    §11), never where to post for you. Gone: "asks (you) where to post" in
    any doc (faq.md Something broke, setup-guide.md Step 4), and
    "engagement tracking reads Slack" (using-the-system.md) unless it says
    that waits. Present: the FAQ row on a post that does not send (it must
    stay), and the Step 4 Slack check if kept, say you paste, copy or post
    it yourself (or drop it into, put it in, share it in, ready for you
    to). "Never sends it automatically" alone does not count.
  - *Where the update notice appears.* On the weekly digest it is the
    first row of the improvements message, after the digest
    (operating-rules §12). The setup guide already says so on 2.24.0: no
    doc contradicted it, so this sub-check is a guard that it stays (one
    unit names the update, the digest, the improvements message, and
    "after" or "first row").
  - *Where the short message is chosen.* The post option is picked in the
    write pass's hook message, before the digest is written; the docs agree
    on that and it is not tested. The short message intent (the 💬 line) is
    asked as a row of the improvements message, after the result
    (weekly-digest Phase 2 Step 2 and Phase 3). Gone: "under / below /
    beneath / with your (or the) first or next short message (or post)"
    (glossary.md, settings.md, using-the-system.md, configuration.md
    template). Present: a doc unit
    naming the intent says improvements message, ways to sharpen, or after
    the digest or result.
  - *Glossary Fork.* The fork is what the plugin installs and updates from;
    your company lives in the data folder in your Claude project. Gone:
    "which you then fill with your company", or any "fill" whose object is
    the fork ("you fill it with", "fill it / the fork / your copy", "the
    fork is filled"); a "fill" whose object is the data folder is fine.
    Present: the Fork row says what the fork is for (plugin,
    install, updates, sync, marketplace) or where your data lives (data
    folder, project).
- **C4, the template.** The template is your-workspace/configuration.md;
  the steps that do not exist are its "evidence batch" and "suggest
  cadence, walk through scheduling" Setup Progress rows. It names no
  "evidence batch"; no Setup Progress row, nor any line naming setup or a
  step, says it suggests, proposes, recommends, picks or chooses a
  cadence or schedule, or walks you through scheduling (other notes, like
  "Pick a cadence your team can read", are fine); a Setup Progress table,
  if kept, names no evidence, cadence or scheduling row. Setup
  (skills/ci-system-setup) does none of these. The
  file and its Scheduled tasks section must stay.
- Not asserted: the wording of any fix; that the phone notification is
  named "phone" (a notification, push or alert is enough); the monthly
  reality check's own after-the-pick flow beyond what the docs share with
  the weekly digest.

- C1: The docs say a scheduled run sends a phone notification, then waits for the pick in the task's own conversation in the Claude project, and that you reply there.
- C2: The scheduling step names the setting that lets the task run without approval.
- C3: Every doc line about the run matches the skills: Slack asks where to post, where the update notice appears, where the short message is chosen, the glossary Fork entry.
- C4: The data folder settings file template no longer lists setup steps that do not exist.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | One doc passage on a scheduled run says it notifies you, waits for the pick in the task's own conversation in the project, and that you reply there. No doc still says a scheduled run never writes the page, digest or edition, unbounded. |
| C2 | test_C2.py | The setup guide's Cadence and scheduling step still says to create the scheduled tasks and names auto permission mode. |
| C3 | test_C3.py | No doc says the system asks where to post or that engagement is read from Slack; the FAQ row on a post that does not send is kept, and it and the Step 4 Slack check say you paste the post yourself. A doc still says the weekly update line comes after the digest in the improvements message (guard). No doc or the configuration template says the intent is asked under the first or next short message, and a doc says it is chosen in the improvements message. The glossary Fork entry no longer says you fill the fork with your company and says what the fork is for or where your data lives. |
| C4 | test_C4.py | The configuration template keeps its Scheduled tasks section and names no evidence batch step, no step suggesting a cadence or walking through scheduling, and no Setup Progress row on evidence, cadence or scheduling. |
