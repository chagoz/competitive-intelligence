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

## Why this is strict

Real names reach a public repo through examples, not through data files. The
workspace files are obviously yours, so they get handled carefully. A "good
versus bad" writing example, a gate-modification example, or a one-line skill
description is where a real name slips through unnoticed and then sits there
for months.

A later scrub does not undo it. Removing a name in a new commit leaves it
readable in history, in the diff of the commit that removed it, and in any
fork taken before the fix.
