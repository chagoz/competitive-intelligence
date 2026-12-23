# header-claude-menu: pages leave sharing and download to Claude's own menu

Written by the test writer from the ticket's brief and criteria only
(Notion: "Pages leave sharing and download to Claude's own menu"), before
reading the build. Claude now offers Share and Export in its own ••• menu
next to the page name. The page kit's header share menu (O4: `span.tip.mn`
with items `data-act` mail, slack, copytext) and the Download PDF icon
(`data-act="print"`) are removed from every page; Copy link
(`data-act="link"`) stays. Run a test as
`python3 -I -B tests/tickets/header-claude-menu/test_Cn.py <pr_root>`
(exit 0 pass, 1 fail). harness.py is shared code, not a test. Standard
library only, no network, no browser. The tests only read files in
<pr_root>.

Reading chosen (the interface contract the tests are written against):
- **The kit and the pages.** `templates/page-kit/snippets.html` (the F1
  header and every snippet), `icons.html`, `kit.css`, `kit.js`, and every
  `docs/examples/*-page.html` (built from the kit, so its styles and script
  live inside each page). The symbols `i-share` and `i-dl` may stay defined
  in icons.html; no element may use them.
- **An old header element** carries `data-act` print, mail, slack or
  copytext, or is `.tip.mn`, or uses `#i-share` or `#i-dl`, or is named
  (aria-label or title) Share, Download, Download PDF, Print, Export, Send
  by email, Post to Slack or Copy the page text; or the markup shows the
  text Download PDF, Send by email, Post to Slack or Copy the page text.
  A style rule naming `.mn` and a script naming window.print, mailto:,
  copytext, the 'print', 'mail' or 'slack' action or `.mn` (comments not
  read) belong to it too.
- **Copy link stays and works**: the F1 snippet's header holds one control
  named "Copy link" with `#i-link`; each example page's `.hdr` holds
  exactly one `data-act="link"` element named "Copy link" with `#i-link`;
  kit.js (and each page's script) has a handler for act 'link' that writes
  to the clipboard, and a statement that reads `data-address`, tests a
  "page address" placeholder and sets `[data-act="link"]` hidden.
- **Claude's menu** is named by "•••" (also "⋯" or "three dots"). A
  sentence names it "next to the page name" when it holds "next to the
  page name", "next to its name" or "by the page name".
- **Where the docs are read.** docs/design-system.md: the F1 row, the
  components table (section 4), the Validated details table (section 11),
  and the whole file for the old rule. templates/read-layer-adapters.md:
  its Claude Artifact notes, each paragraph opening with a bold label
  holding "Claude Artifact", with its table and bullets, up to the next
  bold-label paragraph or heading. docs/using-the-system.md: the section
  "How do I share my page?".
- **The old rule** (harness.old_rule_faults), read per clause (a sentence
  split at `;`, `:`, a dash or brackets; a table row per cell): a clause
  naming a share menu, send by email, post to Slack, copy the page text, or
  a download or PDF fails, unless a negation (no, not, never, without, nor,
  neither, removed, dropped) stands within the seven words before it. A
  share menu, a download or a PDF may also be named in a clause that names
  Claude's menu (•••, Export, Claude's menu), and in a table row's label
  cell when the row names •••. So "No share or download button: Claude's
  own ••• menu ... holds Share and Export" passes, and "The icons inside
  the page download it" or "hides Copy link, send by email and post to
  Slack" fails.
- **The two §11 messages** in rules/operating-rules.md are its fenced
  blocks holding "Share this page once" and "Your editions live in"; the
  latter's share sentence is the "Share it once" sentence and the two after
  it. The link must be exactly
  `[System repository]/blob/main/docs/using-the-system.md#how-do-i-share-my-page`
  as a markdown link target, and the guide must hold that heading.
- **The CHANGELOG's 2.27.0 entry** is the one line opening with
  `` `2.27.0` ``, up to the next line opening with a version in code. Its
  headline is its first bold span.

- C1: No page made with the kit shows a Share or Download PDF button. Copy link stays and works: kit.js still handles data-act="link" and still hides it while data-address holds a "[page address]" placeholder.
- C2: docs/design-system.md (F1 Header row, components table, Validated details), templates/read-layer-adapters.md (Claude Artifact notes) and docs/using-the-system.md section "How do I share my page?" say Share and Export are in Claude's ••• menu next to the page name. None of them still describes a header share menu, send by email, post to Slack, copy the page text, or a download icon or button on our pages.
- C3: Both "Share this page once" messages in rules/operating-rules.md §11 (the "📤 Share this page once" block and the share sentence in the "✅ Your editions live in a [Claude Doc]" block) tell the operator to select ••• next to the page name, then Share, and link to [System repository]/blob/main/docs/using-the-system.md#how-do-i-share-my-page.
- C4: CHANGELOG.md's 2.27.0 entry (the release that shipped this ticket) has a bold headline that names where Share and download now are (the ••• menu), and it has the "What it gives you" and "What you do" lines. .claude-plugin/plugin.json's version is at or above 2.27.0.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | In snippets.html, icons.html and each example page: no old header element (see Reading chosen). No `.mn` rule in kit.css or a page's styles. No old action handler in kit.js or a page's script. The F1 snippet keeps one Copy link control (`#i-link`); each page's header keeps exactly one `data-act="link"` named Copy link with `#i-link`; kit.js and each page's script handle 'link' with the clipboard and hide `[data-act="link"]` while `data-address` holds a page address placeholder. |
| C2 | test_C2.py | design-system: the F1 row names Claude's menu next to the page name with Share and Export, and copy link; no O4 row and no component row naming a header share button or menu; every "N components" equals the section 4 row count; a Validated details Rule names Claude's menu with Share and Export. Adapter: a Claude Artifact note sentence names Claude's menu with Share and Export. Guide section: a sentence says ••• next to the page name, then Share; a sentence names Export with ••• or a menu. No old rule clause in the whole design system, any Claude Artifact note or the guide section. |
| C3 | test_C3.py | Each "Share this page once" block, and the share sentence of each "Your editions live in" block, holds a sentence with ••• next to the page (or its) name and Share after it; no sentence says "then Share" or "select Share" without ••• before it; the block links to the guide's anchor; the guide holds "How do I share my page?". |
| C4 | test_C4.py | Exactly one entry opens with `` `2.27.0` ``; its bold headline holds ••• and names sharing and download or export; the entry has `**What it gives you:**` and `**What you do:**`; plugin.json's version is at or above 2.27.0. |

Locked tests updated by this ticket (their criteria are replaced):
- tests/tickets/output-page-run-data/test_C7.py: the header now carries copy
  link and Claude's ••• menu holds Share and Export (was: download and copy
  link in the header, and a share menu with email, Slack and page text).
- tests/tickets/claude-page-parity/test_C4.py: an approved change maps the
  header's removed Download PDF and share menu labels back around its one
  Copy link before the fingerprints are compared.

## Results

| Test | On main (99b4178) | On the build (share-menu-click, a26b9ec) |
|---|---|---|
| C1 | FAIL: the F1 snippet and every page still hold Download PDF (`data-act="print"`, `#i-dl`) and the share menu (`.tip.mn`, mail, slack, copytext, `#i-share`); kit.css styles `.mn`; kit.js prints, mails and copies the page text | PASS |
| C2 | FAIL: the F1 row, the O4 row and the Validated details still describe download and the share menu; no doc names Claude's ••• menu | FAIL: design-system.md section 8 still says the script "hides Copy link, send by email and post to Slack"; the adapter's output page note (Page bullet) still says "Copy link, send by email and post to Slack use that address"; the guide's share section does not name Export, and says "The icons inside the page download it or copy its link" |
| C3 | FAIL: both messages say "open the page, then Share"; the Share this page once block has no Read more link | PASS |
| C4 | FAIL: the newest entry is 2.24.0 | PASS |
| output-page-run-data C7 (updated) | FAIL: the adapter does not name Claude's ••• menu (main still holds the old rule; allowed) | PASS |
| claude-page-parity C4 (updated) | PASS | PASS |
