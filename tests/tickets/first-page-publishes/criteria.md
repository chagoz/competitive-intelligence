# first-page-publishes: a first Claude page publishes without stopping, whatever the number of profiles

Written by the test writer from the ticket's brief and criteria only, before
the build. On 15 Dec a scheduled weekly digest run in the Claude app was
asked to share digest #21 on a Claude page (Claude Artifact read layer). It
stopped before building anything: `rules/operating-rules.md` section 11
"Publishing profiles" and `templates/read-layer-adapters.md` "Claude
Artifact, profile view" never say which profiles a new profiles page holds,
so the run tried to put all 26 profiles (about 0.5 MB) on it, gave up, and
improvised a long stop message and a question.

Run a test as
`python3 -I -B tests/tickets/first-page-publishes/test_Cn.py <pr_root>`
(exit 0 pass, 1 fail). harness.py is shared code, not a test. Standard
library only, no network. C3 opens pages in a headless Chrome or Chromium
(found on PATH as google-chrome, chromium and the like, then under
PLAYWRIGHT_BROWSERS_PATH, then through node with playwright), so the page's
own script runs; GitHub's ubuntu runner has google-chrome. C6 runs the
pull request's `scripts/check-pages.py` on page copies in a temp folder.
The tests read
files in <pr_root> and write only to a temp folder outside it, removed
after. Fixtures are this folder's own copies (`fixtures/`), never
<pr_root>'s, so a build cannot change what they judge (C6 swaps in only
the pull request's kit styles and kit.js). Every name in them is invented.

Reading chosen (the interface contract the tests are written against):
- **A live run is the real proof** that a first share publishes with no
  stop and no question (C1), that a later run adds the profiles it names
  (C2) and that the share message passes a cold read (C4). That is C5,
  left to the test kit. C1, C2 and C4 test what a file can show: the
  method the run follows, and the message it sends. Tests on method text
  catch wording, not behaviour, so they ask for the facts in one sentence
  each and leave the wording free.
- **Where the method is read.** Section 11 "Publishing profiles" of
  `rules/operating-rules.md`: from the paragraph starting
  `**Publishing profiles.**` to the one starting `**Mixed backends.**`,
  its Claude Artifact part only (the bullet starting `- Claude Artifact`,
  and any paragraph or bullet of the block naming "Claude Artifact" or
  "profiles page"). In `templates/read-layer-adapters.md`, every paragraph
  starting `**Claude Artifact` (the page paragraph, profile view, output
  page, or a new one) and any other paragraph naming "profiles page";
  table rows are left out. A sentence ends at `.`, `!`, `?` or a colon
  followed by a capital, a backtick or a bracket; bold marks are ignored;
  case is ignored.
- **Which profiles a new profiles page holds (C1).** In each of the two
  places, one sentence about a new or first page (new, first or creates;
  page or artifact) says it holds the competitors the edition names (name,
  names or named) and the profiles the run changed (change, changes or
  changed). In one of the two places, one sentence says the run never
  stops or asks over it (never, no, not or without; stop, ask or
  question).
- **Later runs (C2).** In each of the two places, one sentence about each
  later run (each, every, later or next; run or edition) says it adds
  (add, adds, added) the profiles, views, competitors or "ones" it names
  and changes (both stems in the sentence, as "names or changes").
- **A name with no profile (C3), behaviour.** kit.js, when the page
  opens, turns a link to a view the page does not hold into plain text
  that keeps its words (`#<id>` where no element has `data-view="<id>"`).
  It keeps every link that works: a link to a view the page holds, to the
  home (`#home`), to an element id inside a view (a section, such as
  `#quillbay--where-we-win`), the back links (`#`) and source links. Read
  on `fixtures/profiles-page.html` with the pull request's
  `templates/page-kit/kit.js`, and on the pull request's
  `docs/examples/groundline-profiles-page.html` with its own embedded
  kit.js, after the test adds a hub row and a mention for a competitor
  with no view. Whether the words stay in a span, with the link's class,
  is left to the build (the placeholder step already does that).
- **A name with no profile (C3), other pages.** A link from the digest,
  monthly or stories page to `<profiles page address>#<id>` cannot be
  checked from that page: kit.js cannot read the other page. The run
  knows which profiles the page holds (the Read layer addresses rows,
  Output `competitor profile`), so the method says it: one sentence of
  section 11 Publishing profiles (Claude Artifact) or the adapter's
  Claude Artifact paragraphs names a competitor (or its name), says it
  shows as text, and says when: a negation (no, not, without, missing,
  lacks) followed within 60 characters by profile or view. How the run
  writes it (plain text in the markup, or a list kit.js reads) is the
  build's choice; the tests do not read the digest page for it.
- **The share message (C4).** Every fenced block of
  `rules/operating-rules.md` whose first line holds "Share this page
  once" (another thread may change its words). The rules hold one version
  per page a run shares (the editions page, the profiles page, the Stories
  page, and any page added later), each the usual share message for its
  page, so each is held to C4 and their number is not fixed. At least one
  must exist, and one of them must be the profiles version (its text names
  profiles), the page this ticket is about. "The README's page about
  sharing" is the docs page
  `docs/using-the-system.md`, section "How do I share my page?" (anchor
  `#how-do-i-share-my-page`): the sharing guidance lives there, not in
  README.md, and the operator calls the docs "the README document". Each
  block holds a Markdown link to `docs/using-the-system.md` or to
  `README.md`, any prefix (such as
  `[System repository]/blob/main/docs/using-the-system.md`) and any
  anchor. An anchor must be a heading of the pull request's copy of the
  file the link targets (GitHub's anchor form) and hold a form of
  "share"; a link with no anchor needs that file to speak of sharing a
  page. Each block, written as a one-message capture,
  passes the count checks of the pull request's `scripts/check-messages.py`
  (exit 0). It passes on main; it is a guard folded into C4. "The only
  message" (no stop, no question) is C1's third assertion and C5.
- **Kit styles and classes only (C6).** Added 15 Dec, from a run that
  published a profile view on a Claude page with a second `<style>` block
  of its own and classes of its own (`.pf`, `.pt`, `.pq`, `.pa`, `.pi`,
  `.chip`, `.scroll`). `fixtures/foreign-style-profile.html` has that
  shape with invented names: a kit page (head, kit styles, icons and
  kit.js copied from the example profiles page), a hub, and one profile
  view drawn with the second `<style>`, h2 headings with emoji, the
  callouts as `div.pa` with a `p.pi` emoji and a bold title, and the
  claims and evidence as `table.pt`. Before the check, the test swaps the
  fixture's kit (first `<style>`, last `<script>`) for the pull request's,
  read from `docs/examples/groundline-profiles-page.html`, so a change to
  the kit alone cannot make it fail. The pull request's
  `scripts/check-pages.py` is run on a copy in a temp folder. The tests
  hold no list of the kit's classes: the build reads them from the kit
  (kit.css selectors and the classes kit.js writes). They assert only that
  the fixture fails with a FAIL line naming the style or one of its own
  classes (pf, pq, pa, pi, chip, scroll; `pt` is left out, kit.css has
  it), that the example profiles page with only the second `<style>` added
  fails naming the style, that the fixture without its second `<style>`
  fails naming one of its own classes, and that every
  `docs/examples/*-page.html` passes. "The run then redraws it": one
  sentence of section 11 Publishing profiles or of
  `templates/read-layer-adapters.md` (any paragraph or table row) holds
  fail, redraw (redraw, redrawn, rebuild, rebuilt) and component or kit.
- **Every profile part by its component (C7).** Read in the Claude
  Artifact column of the Elements by read layer table of
  `templates/read-layer-adapters.md` (each sentence with the row's
  element name before it), its other paragraphs, and every paragraph and
  row of `docs/design-system.md`. One sentence each: Where we win names a
  component id whose section 4 name is Where we win (C2), and Do not
  fight here likewise (C3), a guard that holds on main; an old-form claims
  table (old form, old-form, older form, old claims, old tables) is drawn
  as the claims table, L5 or its class `clm`; an evidence table is drawn
  as L5 or `clm`; a section title or heading is the eyebrow with no emoji
  (a negation, or drop, removed, stripped); an old-form heading (or At a
  glance) is drawn as the eyebrow or without its emoji. Every component id
  those sentences name must be a row of `docs/design-system.md` section 4.
  Where we win and Do not fight here already name C2 and C3 on main, so
  the test turns on what main lacks: the section heading row draws a bare
  `<h2>` and says nothing of the emoji, and no claims or evidence table,
  old or new, is mapped to the kit table.
- **Not tested, a note for the build.** The weekly and monthly skills say
  "republish every profile the plan changed" (weekly-digest SKILL.md and
  monthly-reality-check SKILL.md, The read layer waits for the gate). They
  point to section 11, so the tests read section 11 only; a line there
  that adds the profiles an edition names would keep the skills in step.

- C1: A first share on a Claude page with 26 real profiles publishes the digest page and the profiles it names, with no stop and no question.
- C2: Each later run adds the profiles its edition names or changes.
- C3: A competitor name with no profile on the page shows as text, never as a broken link.
- C4: The only message is the usual share message, with a link to the README's page about sharing, and it passes rules M1 to M17 and a cold read.
- C5: A live first share on a Claude page with 26 real profiles, then a later run, publish with no stop and no question, each adding the profiles its edition names or changes, and the share message passes a cold read. [kit]
- C6: A published page uses only the page kit's styles and classes. The page check fails a page that adds its own, and the run then redraws it with the components.
- C7: Every part of a profile, old form included, is drawn with its named component: Where we win and Do not fight here as their callouts, claims and evidence as the kit table, section titles as grey caps without emoji.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | Section 11 Publishing profiles (Claude Artifact) and the adapter's Claude Artifact paragraphs each hold one sentence saying a new or first profiles page holds the competitors the edition names and the profiles the run changed; one of them says the run never stops or asks over it. |
| C2 | test_C2.py | Section 11 Publishing profiles (Claude Artifact) and the adapter's Claude Artifact paragraphs each hold one sentence saying each later run adds the profiles its edition names or changes. |
| C3 | test_C3.py | In a headless browser: on the fixture page with the pull request's kit.js, the links to #tessaline (hub row and a mention) and #oxenridge (a mention), which have no view, are no longer links and their names still show; the links to #quillbay, #marrowfield, #home, #quillbay--where-we-win, the back links and the source link stay. On the example profiles page with a hub row and a mention added for #nowhere-co, no link to it is left, "Nowhere Co" shows twice, and every link to the page's own views, the back links and a link to a sorrel section stay. And the method says, in one sentence, that a competitor with no profile on the profiles page shows as text. |
| C4 | test_C4.py | At least one Share this page once block exists and one is the profiles version (names profiles). Every Share this page once block links docs/using-the-system.md or README.md (the README's page about sharing is the docs section "How do I share my page?"); an anchor is a heading about sharing in the file it targets; each block as a capture passes the pull request's check-messages.py. |
| C5 | none, [kit] | Needs a live first share and a later run on the real test dataset, and a cold read; left to the test kit. |
| C6 | test_C6.py | With the pull request's check-pages.py: the fixture (its kit swapped for the pull request's) fails, a FAIL line naming the style or one of its classes; the example profiles page with only the second `<style>` added fails naming the style; the fixture without its second `<style>` fails naming one of its classes; every docs/examples/*-page.html passes. And section 11 Publishing profiles or the adapter says, in one sentence, that a page the check fails is redrawn with the components. |
| C7 | test_C7.py | The adapter's Claude Artifact column and paragraphs, or the design system, say in one sentence each: Where we win and Do not fight here by component id (guard); an old-form claims table and an evidence table as the claims table (L5, clm); a section title as the eyebrow with no emoji; an old-form heading the same way. Every id named is a component of design-system.md section 4. |

## Result on main (9611bd7)

| Test | Result | Why |
|---|---|---|
| test_C1.py | FAIL | The Claude Artifact bullet says "one page holds every profile" and the adapter note says nothing about which profiles; neither says the run never stops or asks. |
| test_C2.py | FAIL | Section 11 republishes only the changed profiles ("The changed profiles are then republished"); no sentence says a run adds the profiles its edition names. |
| test_C3.py | FAIL | kit.js turns only placeholder links into text: the links to #tessaline (2), #oxenridge (1) and #nowhere-co (2) stay links to views that do not exist. No method sentence says a name with no profile shows as text. |
| test_C4.py | FAIL | The Share this page once block holds no link to docs/using-the-system.md or README.md (the Claude Doc confirmation block above it already links docs/using-the-system.md#how-do-i-share-my-page). Its words pass check-messages (the guard). |
| test_C6.py | FAIL | check-pages.py checks R1 to R4 only: it passes the fixture, the example page with a second `<style>`, and the fixture's own classes. No sentence says a failed page is redrawn with the components. The example pages pass (that part holds). |
| test_C7.py | FAIL | Where we win and Do not fight here name C2 and C3 (the guard holds). The section heading row draws a bare `<h2>` and says nothing of its emoji, nothing maps an old-form heading such as At a glance, and no claims or evidence table, old or new, is drawn as L5. |

## Correction 2026-12-22: every Share this page once message

test_C4.py was written 15 Dec, when `rules/operating-rules.md` held one
fenced block titled "Share this page once", and it failed whenever there
was more than one ("expected one"). Approved work since added the profiles
version (4732dfa, c0b7f5a) and the Stories page version (PR 207,
stories-share-once, 79174d8), each for a page of its own, in Sharing a
Claude page. The rules are right; the test's "exactly one" was out of date,
and test_C4.py failed on main 09cc346. Corrected without testing less:
- Every block titled "Share this page once" is now held to what the one
  block was: the link to `docs/using-the-system.md` or `README.md`, its
  anchor a heading about sharing, and the block as a one-message capture
  passing `scripts/check-messages.py`. A block that fails names its line.
- At least one block must exist, and one of them must be the profiles
  version (its text names profiles), the page this ticket is about. The
  number of blocks is not fixed.
- `harness.py` is unchanged (its `share_once_block` still expects one and
  is no longer used by any test), so the other tests stay unchanged from
  main for the tests-PR gate.
Run with these tests on main 09cc346: C1 to C4, C6 and C7 pass. On a copy
with the link taken out of the Stories block only, C4 fails naming that
block's line; on a copy with the profiles block deleted, C4 fails with no
profiles version.
