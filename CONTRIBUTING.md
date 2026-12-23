# Contributing

This repo is a method, not a workspace. It is built to be forked and run by any
company, so everything in it stays generic and nothing in it identifies whoever
is running it.

## The one hard rule

**Never commit anything that identifies a real organisation.** This applies to
every file, every commit and every pull request, whatever the change is about.
It is not a checklist item on a ticket; it outranks the ticket.

Never in this repo:

- the name of the company running the system, or any of its people
- any real customer, prospect, account or deal name
- any real competitor name, including inside an example
- real figures: deal values, revenue, customer or deal counts, OKRs
- internal addresses: Slack channels, CRM field names, document IDs or URLs
- any insight that reveals who runs the system, or what its competitive
  position is

Examples use **Groundline**, the invented demo company. If an example needs a
second company, invent one. Every company shown in this repo is fictional, and
that has to stay true.

If you are unsure whether something identifies a real organisation, treat it as
if it does.

**Two deliberate exceptions, both about the author.**

- The copyright line in `LICENSE` names the author in full, because a license
  names who holds the copyright. `scripts/check-release.sh` excludes `LICENSE`
  for that reason.
- The author's GitHub handle appears in the README footer. A public repo
  shows its owner's handle in its own address, so naming it hides nothing.

Nothing else is exempt. The author's full name anywhere outside `LICENSE` is a
leak like any other.

## Main is what people install

Anyone who installed the plugin gets the current `main` when they update. Keep
`main` working at every commit: build on a branch, test it, and merge only what
you would hand to a user.

## Every release raises the version

`main` carries one version, in `.claude-plugin/plugin.json`. An installed copy
compares it with its own version to tell that an update exists.

Each number says what the update asks of an operator:

- **Major**, 1.4.2 to 2.0.0: the operator has something to do, such as adding
  a line to their own files, or the system judges differently, such as a new
  rule for placing or scoring a competitor.
- **Minor**, 1.4.2 to 1.5.0: something new or changed that the operator sees,
  with nothing to do.
- **Fix**, 1.4.2 to 1.4.3: a fix that changes nothing the system decides, such
  as a broken link.

Raise the version in `plugin.json` and add its `CHANGELOG.md` entry in the same
commit. The entry starts with the version and the date, then one bold sentence:
its headline. Write the headline for operators: runs show it to them when the
version is out. Each file keeps its own version stamp, which is separate.

Write the headline first, before the code is done, from the rules U1 to U3 in
`rules/language-guidelines.md` (Part 4, Update headlines). Say what changes for
the operator, in positive words, in one sentence. A fix release says no more
than its headline. `scripts/check-messages.py --changelog` fails a headline that
uses a listed word or a second sentence, or, in a fix release, has text after
it on the line or any line below it, up to the next entry. An entry with no
bold headline fails too. Some older headlines break these rules, so
take your model only from the first list below.

Headlines to copy:
- "You can now copy any single line of your Claude pages with one click."
- "Flash reports, monthly reviews and profiles now look right in Notion and in a Claude doc."
- "If setup stopped before your data folder was ready, your first digest builds it once you say yes."
- "In a quiet month, your review now opens with its one or two main lessons."

Headlines not to copy:
- "More of the page your team reads is now checked against your digest."
- "A run that publishes to a Claude page passes its page check."
- "A due identity look-back is never shown as not run."
- "The first-share message no longer mentions Word files."
- "Pages now load faster. Your team sees them sooner."

The first two say how the system works (U1: "checked", "check"). The next two
use denials (U2: "never", "not", "no longer"). The last is two sentences (U3).

A major entry also carries its update note, three lines under the entry. Runs
show it once to every operator who updates (`rules/operating-rules.md` §12), so
write it for them, in plain words:

```
> **What changed:** one sentence.
>
> **What it gives you:** one sentence.
>
> **What you do:** the one step, or "Nothing, the next run does it for you."
```

## Publishing a release

When the version in `plugin.json` changes on the public repository's main
branch, a GitHub workflow (`.github/workflows/publish-release.yml`) publishes a
GitHub release named after the version. Its notes are that version's
`CHANGELOG.md` entry, with a link to Getting updates. Operators who follow the
repository's releases get them by email. The workflow runs only on the public
repository: a fork or a private copy never publishes.

## Before you open a pull request

Run the release check:

```
cp .release-denylist.example .release-denylist   # first time only
scripts/check-release.sh
```

It fails if any term in your denylist appears in a tracked file. Fill the
denylist with your own real names: your company, your people, your customers
and deals, and the competitors you actually track.

A term may be fine in one place and a leak in any other. Add `@only` and the
files where it may appear, separated by spaces and relative to the repo root.
The check then blocks it everywhere else: `a-tool-name @only README.md docs/faq.md`.

`.release-denylist` is gitignored on purpose. Committing it would publish
exactly the list it is there to protect.

A clean run exits 0. Do not open a pull request on a failing check.

The check reads text only. It cannot see what an image, GIF or video shows.
If your change adds or replaces one, watch it frame by frame. Confirm that no
term from your denylist appears on screen.

Videos stay out of the repo. Attach a video to a release on the releases page
and link to it from there. GIFs and images stay in docs/media/.

## Every pull request is checked on GitHub

Every pull request to main, and every push to main, runs the repo's checks
and shows one check run named `checks`. The checks always come from main, so
a pull request cannot loosen them to pass. Save a capture under
`tests/captures/` and it is checked against the message rules automatically,
again each time a skill or template message it names (`template: <path>, <title>`)
changes.
A ticket's acceptance criteria are tested by tests written before the build,
in `tests/tickets/<ticket>/`; name the ticket with a `Ticket: <ticket>` line in
the pull request description, or write `Ticket: none`. A change to
`.github/` is merged by a person, never through the gate. 
A pull request that changes what an operator reads also needs rule lines in
its description. Write one per writing rule that applies. Each one names a rule
that `rules/language-guidelines.md` defines and quotes the words it judges (`docs/checks.md`, rule-lines). Merge only with `scripts/merge-gate.py`, which
refuses anything but a green run on the latest commit. `docs/checks.md` says
what runs and how to read the result.

## When your change touches what an operator reads

Any change to a message the operator reads in the chat (a question, a pick
sheet, a status line, a result or the improvements table) must pass the
message rules before it merges. The rules are M1 to M18 in
`rules/language-guidelines.md`, Part 4. Human and agent reviewers use the same
checks.

1. Run the changed skill once on test data and save what the operator sees,
   one heading per message, such as `## Message 2, the pick sheet`. Leave the
   operator's replies on their own line as `--- operator: A ---`. When a
   message is a worded message, name it at the end of its heading, such as
   `## Message 1, template: rules/operating-rules.md, Share this page once`:
   the check then fails any paragraph that is not in that template.
2. Run the count checks on that capture:

```
python3 scripts/check-messages.py capture.md
```

3. Answer the judgment checks the script prints, on the same capture.

A failing count check blocks the merge. A `warn` line is a long option label:
it is fine only when the label is a term the method defines, such as a group
name.

## Why this is strict

Real names reach a public repo through examples, not through data files. The
workspace files are obviously yours, so they get handled carefully. A "good
versus bad" writing example, a gate-modification example, or a one-line skill
description is where a real name slips through unnoticed and then sits there
for months.

A later scrub does not undo it. Removing a name in a new commit leaves it
readable in history, in the diff of the commit that removed it, and in any
fork taken before the fix.
