# page-refresh: design changes reach operators' pages and data by themselves

Written by the test writer from the ticket's interface contract and criteria
only, before the build. A critical change to the page kit, the design system
or the templates now updates what an operator already has, without asking:
an old Claude page is rebuilt in the current kit at the same address, and a
profile stored in an older form is renamed to the current form first, its
words unchanged. This replaces the old rule that a run renames nothing
without the operator's yes.

Run a test as `python3 -I -B tests/tickets/page-refresh/test_Cn.py <pr_root>`
(exit 0 pass, 1 fail). harness.py is shared code, not a test. Standard
library only, no network, no browser. Every script a test runs is
<pr_root>'s own copy, started as `python3 -I -B`. The tests read files in
<pr_root> and write only to a temp folder outside it, removed after.
Fixtures are this folder's own copies (`fixtures/`), never <pr_root>'s, so a
build cannot change what they judge. Every name in them is invented
(Groundline world).

Reading chosen (the interface contract the tests are written against):
- **Kit version.** `templates/page-kit/VERSION` holds one whole number, 2 or
  more (pages built before it count as 1). `scripts/page-kit.py page BODY
  OUT` writes `<meta name="ci-page-kit" content="N">` in the head, N being
  VERSION.
- **page-version.py.** `python3 scripts/page-version.py <page.html>` prints a
  line `CURRENT <n>`, `OLD <n>` or `OLD unknown` and exits 0 (current), 1
  (needs a rebuild) or 2 (cannot read, such as a missing file). A page with
  no ci-page-kit meta in its head is `OLD unknown`: the cobalt-strip page
  (`fixtures/old-page/profiles-page-cobalt.html`, the Groundline profiles
  page as it stood at main 4065216: no meta, a `.strip` header, `--cobalt`)
  and a kit page with its meta removed. A page whose meta is lower than
  VERSION is `OLD <its number>`.
- **migrate-profiles.py.** `python3 scripts/migrate-profiles.py <folder>
  [--write]`. With no flag it changes no file, exits 0 or 1, and its output
  names each file it would change and each old name it would rename. With
  `--write` it exits 0 and its output names each file it changed. It renames
  only what the Renamed fields table of docs/data-contract.md names:
  frontmatter keys (`Tier` to `Group`, `Tier rationale` to `Group
  rationale`, `Latest move on`, `Latest move`, `Latest move graded` to their
  Latest signal names), the Tier value (`Tier 1` to `1 · Direct`, `Tier 3 ·
  Partners and influencers` to `3 · Partners and influencers`, a bare `2`
  to `2 · Adjacent`), section headings (`At a glance`, `Changelog since last
  scan`, `Latest moves`, `What's actually true`; a heading's emoji and
  level kept, none added), and the Signal history column `Grade` to
  `Talk/Implement` in the header row. It keeps quoting as written (`"Tier":
  "Tier 1"` becomes `"Group": "1 · Direct"`), adds or removes no line, and
  changes no other line: prose holding "Tier 1" or "food-grade", emoji
  certainty marks, the table's separator and rows, the five columns. The
  exact result is `fixtures/expected/`. A current-form profile is left byte
  for byte as it is. A second `--write` changes no byte.
- **check-data after migration** is run as CI runs it, `python3 -I -B
  scripts/check-data.py <data folder> --contract docs/data-contract.md`, on
  the check-data pass sample with its `profiles/` replaced by the migrated
  profiles. It exits 0, and no output line names an old name: At a glance,
  Changelog since last scan, Latest move(s), What's actually true, Grade
  (case kept), tier or tiers (any case).
- **render-profiles.py.** `python3 scripts/render-profiles.py <profiles
  folder> <out.html> --address <URL>` exits 0 and writes the whole profiles
  page: the ci-page-kit meta of the current VERSION in its head, the
  address in a `data-address` attribute (no `[page address]` left in any),
  and one view per profile whose `data-view` is the file name without
  `.md`. Rendering onto the old page's own path with `--address` is the
  rebuild "at the same address". Parity is run as named,
  `python3 -I -B skills/weekly-digest/digest_check.py parity <profile>
  --rendered <out.html> --view <file name without .md>`; a pass is exit 0
  with a PASS line. For an old profile, parity is run on the migrated file.
- **No Signal history (C5).** The page's visible text (scripts, styles,
  comments and tags removed) holds neither "Signal history" nor "Working
  record", nor the "What happened" words of a Signal history row that is
  not the profile's newest row, carries no Story, and appears nowhere else
  in the profile (a story's steps and the latest signal may be drawn).
- **26 profiles (C5)** are generated from the nine example profiles
  (`fixtures/current/`, copied from docs/examples/groundline-profiles/ at
  main 20694c6), taken in turn and renamed "<Name> 01" to "<Name> 26",
  each file named after its new name (`claimwise-01.md`). Under 60 seconds
  is wall time of the render-profiles.py process.
- **Merge rule (C3)** is run as CI runs it, `python3 -I -B
  scripts/run-checks.py --base <pr_root> --pr <copy> --changed <list>`, on a
  copy of <pr_root> (.git left out). The copy with one line appended to
  `templates/page-kit/kit.css`, the list naming only that file: exit 1 and a
  FAIL line holding "page kit changed without a new kit version". The same
  copy with VERSION raised by one, the list naming both files: no line
  holds that phrase and no FAIL line names "kit version" or "VERSION" (a
  FAIL line for another reason is not judged here).
- **Where the rules are written.** C1: in `rules/operating-rules.md` section
  11 and in `templates/read-layer-adapters.md`, one paragraph (a run of
  non-blank lines) each that names page-version.py and says "before", an
  insertion ("insert..."), a republish ("republish..."), a rebuild
  ("rebuild" or "rebuilt"), the "same address", and that the operator gets
  no message ("no message", "no operator message", "without a message",
  "never tells", "does not tell", "silently" and the like). C2: the
  Renamed fields paragraph of docs/data-contract.md and the Old names after
  an update paragraph of operating-rules.md section 9 each name
  migrate-profiles.py and say it runs without asking ("without asking",
  "never asks", "does not ask", "no question" and the like); no .md file in
  docs/data-contract.md, rules/, templates/ or skills/ still says "renames
  nothing without the operator's yes".
- Not asserted: that a live run calls these scripts (C4, the real run), the
  second half of the contract's merge rule (a change to the Renamed fields
  or the profile template keeps the migrate fixtures green), and the output
  page rebuild for editions (only the profiles page is rebuilt here).

- C1: Before writing to a Claude page, a run checks which page kit built it; an older or unknown page is rebuilt whole in the current kit, at the same address, with no operator message: page-version.py tells OLD (a cobalt-strip page, a lower kit number) from CURRENT (a page freshly built by page-kit.py), and the rule is written in operating-rules.md section 11 and read-layer-adapters.md.
- C2: A profile stored in an older form is moved to the current form first, words unchanged: migrate-profiles.py lists its changes without --write, renames only by the Renamed fields table with --write, changes nothing on a second run, leaves check-data.py naming no old name, and the rule says it runs without asking.
- C3: A change to the page kit is not safe to merge until a test shows an old page and an old profile brought up to date: run-checks.py fails a kit.css change without a new VERSION and passes it with one, and an old page and old profiles, through migrate-profiles.py then render-profiles.py, come out CURRENT with parity passing.
- C4: Real data: old operator profiles and a page in an older kit, brought up to date at a Tuesday run. [kit]
- C5: About 26 profiles inside a scheduled run: render-profiles.py builds the page from 26 profiles in under 60 seconds, every stored visible line is on the page (parity), no Signal history is drawn, and the page carries the ci-page-kit meta and the --address value in data-address.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | VERSION holds a whole number, 2 or more. A page built by page-kit.py from a small body carries the meta with VERSION; page-version.py says CURRENT N, exit 0. The cobalt-strip page and the built page with its meta removed: OLD unknown, exit 1. The built page with its meta set to N-1: OLD N-1, exit 1. A missing file: exit 2. operating-rules.md section 11 and read-layer-adapters.md each hold the rule paragraph. |
| C2 | test_C2.py | Folder: the three old-form profiles (quillmere, brindlecote, marrowby) and the current claimwise. No flag: no file changed, each old file and Tier, Tier rationale, Changelog since last scan, What's actually true and Grade named. --write: exit 0, each file named, each old file equal to fixtures/expected/ line for line, claimwise unchanged. A second --write: no byte changed. check-data.py on the migrated profiles: exit 0, no line naming an old name (guard: before migration it prints RENAME for Tier). The contract and section 9 name migrate-profiles.py running without asking; the old wording is gone. |
| C3 | test_C3.py | run-checks.py on a copy with kit.css changed alone: exit 1 and the FAIL line; with VERSION raised too: no such line. The cobalt-strip page (OLD unknown first) and the three old profiles: migrate --write, then render-profiles.py onto the old page's path with --address: page-version CURRENT N, exit 0, data-address holds the address, parity passes for each migrated profile. |
| C4 | none | Left to the real run ([kit]). |
| C5 | test_C5.py | 26 renamed example profiles: render-profiles.py exits 0 in under 60 s; the meta holds VERSION; data-address holds the address and no placeholder; parity passes for all 26; no Signal history, Working record or history-only row on the page. |

## Result on main (20694c6)

| Test | Result | Why |
|---|---|---|
| test_C1.py | FAIL | templates/page-kit/VERSION does not exist (page-kit.py writes no ci-page-kit meta, page-version.py does not exist); neither operating-rules.md section 11 nor read-layer-adapters.md names page-version.py. |
| test_C2.py | FAIL | scripts/migrate-profiles.py does not exist; neither the Renamed fields paragraph nor section 9 names it; docs/data-contract.md still says "renames nothing without the operator's yes". |
| test_C3.py | FAIL | run-checks.py passes a kit.css change with no new VERSION (exit 0, no kit line); VERSION does not exist; page-version.py, migrate-profiles.py and render-profiles.py do not exist. |
| test_C5.py | FAIL | templates/page-kit/VERSION and scripts/render-profiles.py do not exist. |

Positive paths checked once on a throwaway copy of main (not committed),
with a VERSION file, the meta in page-kit.py, a small page-version.py, a
small migrate-profiles.py, a kit-version line in run-checks.py and the rule
sentences: C1 and C2 passed, and C3's merge rule part passed. C3's rebuild
part and C5 need render-profiles.py, which was not faked: their parity
pipeline was checked on the example page instead (all nine example profiles
pass parity on docs/examples/groundline-profiles-page.html, which draws no
history-only row).
