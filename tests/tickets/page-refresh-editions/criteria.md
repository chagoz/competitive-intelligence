# page-refresh-editions: digest and Stories pages follow design changes by themselves

Written by the test writer from the ticket's interface contract and criteria
only, before the build. After a page kit design change, an operator's
existing digest page (one Claude page holding every weekly, flash and
monthly edition as views) and Stories page get the current design at the
next run, at the same address, with no operator message. Approach chosen by
the product owner: each view's content stays as it is on the page and the
current design is swapped in around it; a kit change that alters how a
block is built ships an upgrade step.

Ticket: Digest and Stories pages follow design changes by themselves

Run a test as `python3 -I -B tests/tickets/page-refresh-editions/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network, no browser. Every script a test runs is
<pr_root>'s own copy (or a temp copy of <pr_root>), started as `python3 -I
-B` with that root as the working folder. The tests read files in <pr_root>
and write only to a temp folder outside it, removed after. Fixtures are this
folder's own copies (`fixtures/old-pages/`, where each came from is in
harness.py), never <pr_root>'s, so a build cannot change what they judge.
Every name in them is invented (Groundline world).

Reading chosen (the interface contract the tests are written against):
- **refresh-page.py.** `python3 scripts/refresh-page.py <saved page.html>
  <out.html>`. Kind from the page: digest (`<div id="editions">`), Stories
  (a `table` with class `sty`), profiles (a `table` with class `hub`; the
  profiles page also holds `table.sty` inside its views, so `hub` decides).
  An old page (kit meta lower than VERSION, or no meta on a kit-built page:
  `<div class="page` and `data-view` views; no meta counts as kit 1): exit
  0, a line starting `REFRESHED`, out.html written. A current page: exit 0,
  a line starting `CURRENT`, nothing written. Cannot refresh (a page from
  before the design system, a profiles page, an upgrade step that would
  change the words of a view): exit 1, a line starting `KEPT` and a reason,
  no out.html, the old page left byte for byte. Missing input: exit 2.
- **The refreshed page.** The head's `ci-page-kit` meta is VERSION. Its
  `<style>` text holds kit.css and its `<script>` text holds kit.js
  (whitespace collapsed on both sides), and nothing of the old page's own
  style or script is left (the fixtures' marks `ci-kit2-band`, `ciKit2`).
  Same `data-address`. Every `data-view` but the digest page's `home`: same
  keys, same data-kind, data-published, data-by, data-version, same order;
  on the digest page each sits inside `<div id="editions">`. "Reads word
  for word as before" is judged on each view's visible text: scripts and
  styles left out, a space at each block element's edge, whitespace
  collapsed, entities decoded; old and new must be equal.
- **Current home and header.** "The current one" is read as what
  <pr_root>'s `docs/examples/groundline-digest-page.html` (digest) and
  `groundline-stories-page.html` (Stories) hold: the digest home view must
  have the same tags, attributes (any order) and words as the example's;
  the header `div.hdr` the same as the example's for that kind, `<a>`
  addresses left aside. The addresses are then judged by link (the `brand`
  link, and the links reading Latest edition, Competitors, Stories): one
  that held a real address (`http...`) or a placeholder (`[...]`) on the
  old page holds the same on the new. A build that changes the header or
  home in the kit rebuilds the example pages too, as the kit README asks.
- **Upgrade steps.** `templates/page-kit/upgrades.py`, loaded by itself
  from <pr_root>, holds a dict `UPGRADES`, whole-number keys from 3 to
  VERSION, each `(description, function or None)`. Tests add a step on a
  temp copy by appending `UPGRADES[N+1] = (...)` at the end of the file and
  writing N+1 in VERSION, so both refresh-page.py and the kit-upgrade check
  must load the module, not parse a literal. A step receives one view's
  HTML (outer or inner, as the build chooses); the planted steps act on the
  first `<p` they find.
- **kit-upgrade** is run as CI runs it, `python3 -I -B
  scripts/run-checks.py --base <pr_root> --pr <copy> --changed <list>`.
  "snippets.html changed" is made both ways: the copy's file differs from
  <pr_root>'s, and the list names it. Only the lines starting `PASS
  kit-upgrade` or `FAIL kit-upgrade` are judged; other checks' lines are
  not.
- **Where the rules are written.** In `rules/operating-rules.md` section 11
  and `skills/weekly-digest/SKILL.md`, a paragraph (a run of non-blank
  lines) names refresh-page.py and, loosely: the digest page (C1), the
  Stories page (C2), the operator with a no-message wording ("no message",
  "without a message", "never tells", "silently" and the like), the old
  page and the run record (C3). Section 11 no longer says output pages or
  the Stories page are "not rebuilt yet".
- Not asserted: that a live run calls refresh-page.py and publishes to the
  same address (C5, the real run), the kit's look in a browser, and the
  rebuild of the profiles page (the page-refresh ticket's).

- C1: A run that finds the digest page built with an older page kit gives it the current design at the same address, keeping every edition on it (archived ones included), with no message to the operator.
- C2: The Stories page gets the current design the same way.
- C3: A refreshed page goes live only when every view reads word for word as before; otherwise the old page stays and the next run tries again.
- C4: A page kit change that alters how a block is built cannot merge without its upgrade step for old pages.
- C5: The real Tuesday run on an operator's digest and Stories pages built with an older kit: both show the current design at their same addresses, and the operator got no message. [kit]

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | The kit 2 digest page (four editions: flash, monthly, two weekly, one archived) and the same page with no meta: REFRESHED, exit 0; the new page has the VERSION meta, kit.css and kit.js, no old mark, the same data-address, every edition view with the same key, attributes and order inside `#editions`, word for word; the current home and header, the real Competitors address and the Stories placeholder kept. On its own output: CURRENT, nothing written. Missing file: exit 2. Section 11 and SKILL.md name refresh-page.py with the digest page and no operator message. |
| C2 | test_C2.py | The kit 2 Stories page: the same checks (home view kept here), the real digest address on the brand and Latest edition links, the Competitors placeholder kept; CURRENT on its output. Section 11 and SKILL.md name refresh-page.py with the Stories page and no operator message. |
| C3 | test_C3.py | On a temp copy with VERSION N+1: a word-keeping step N+1 is applied (its mark on the page) and the page is REFRESHED; a step N+1 that adds a word gives KEPT, exit 1, no out.html, the old page unchanged, twice (the next run tries again). On <pr_root>: the cobalt-strip page and a profiles page give KEPT the same way. Section 11 and SKILL.md keep the old page and the reason in the run record. |
| C4 | test_C4.py | upgrades.py has an entry (description, function or None) for every version 3 to VERSION. run-checks.py: unchanged copy PASS kit-upgrade; snippets.html changed + VERSION raised + entry None FAIL; the same with a function PASS; only kit.css changed + entry None PASS; VERSION raised with no entry FAIL. |
| C5 | none | Left to the real run ([kit]). |

## Result on main (34e347f)

| Test | Result | Why |
|---|---|---|
| test_C1.py | FAIL | scripts/refresh-page.py is missing; section 11 and SKILL.md do not name it; section 11 still says output pages are not rebuilt yet. |
| test_C2.py | FAIL | scripts/refresh-page.py is missing; section 11 and SKILL.md do not name it; section 11 still says the Stories page is not rebuilt yet. |
| test_C3.py | FAIL | templates/page-kit/upgrades.py and scripts/refresh-page.py are missing; section 11 and SKILL.md do not name refresh-page.py. |
| test_C4.py | FAIL | templates/page-kit/upgrades.py is missing; run-checks.py prints no kit-upgrade line. |

Positive paths checked once on a throwaway copy of main (not committed),
with a small refresh-page.py, an upgrades.py, a kit-upgrade line in
run-checks.py and the rule sentences: C1 to C4 passed. Mutations of that
copy (an edition dropped, the old header kept, the old style rule kept, the
address lost, a word changed in a view, no word check) each made the
matching test fail.
