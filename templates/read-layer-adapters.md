# Read Layer Adapters

*How each visual element named in the templates and in `language-guidelines.md` is drawn on each read layer. Templates name elements, never a surface's syntax; this file is the only place a surface's syntax lives. An adapter changes how an element looks, never what it says: same sections, same order, same scores, same legends (`docs/data-contract.md`, Read layers).*

---

## Elements by read layer

*Grey italic legend: each row is one element from the templates, each column one read layer. File is also the fallback for any element a surface cannot draw.*

| Element | Claude Doc | Claude Artifact | Notion | File |
|---|---|---|---|---|
| Page title | Doc title | `<title>` and `<h1>` | Page title | `# ` heading, first line |
| Section heading, with its emoji | `##` heading, in bold | `<h2>` | `##` heading | `##` heading |
| Competitor name heading, and a reality-check gap heading | `###` heading, name in bold | `<h3>` | `###` heading | `###` heading |
| Grey italic line (subtitle, legend, closing line, quiet competitor) | Italic | `<p class="muted"><em>` | `<span color="gray">` in italic | Italic |
| Blue callout (So what for us, impact) | One-cell table, cell background blue `#e7f1fb`, opening with the callout's icon | `<aside class="callout impact">` | `<callout icon color="blue_bg">` | Quote block opening with the callout's icon |
| Red callout, 🚩 (open decision) | One-cell table, cell background red `#fbebeb`, opening with 🚩 | `<aside class="callout open">`, opening with 🚩 | `<callout icon="🚩" color="red_bg">` | Quote block opening with 🚩 |
| Grey callout, ✅ (closed decision) | One-cell table, cell background gray `#f0efec`, opening with ✅ | `<aside class="callout closed">` | `<callout icon="✅" color="gray_bg">` | Quote block opening with ✅ |
| Correction callout, ✏️ (dated, near the top, after a correction made after publication) | One-cell table, cell background gray `#f0efec`, opening with ✏️ | `<aside class="callout correction">` | `<callout icon="✏️" color="gray_bg">` | Quote block opening with ✏️ |
| Yellow highlight (monthly review surprise sentence only) | Bold | `<mark>` | `<span color="yellow_bg">` | Bold |
| Blue inline text (OKR tag inside a callout) | Plain text, in the callout | `<span class="okr">` | `<span color="blue">` | Plain text, in the callout |
| Grey inline text (OKR tag outside a callout, low-urgency meta) | Italic | `<span class="muted">` | `<span color="gray">` | Italic |
| Inline markers, and chips outside a competitor profile (🔧 Implement · 🔴 High 4/5 · Self-declared) | As text | As text | As text | As text |
| Chip in a competitor profile: the Origin & certainty, Source and Verdict/Notes cells, and the reality-check sources line; the Signal history Grade cell stays text; the reality-check verdict line inside its quote block stays text (Self-declared · ✅ Confirmed · 🔧 Implement) | As text | As text | Inline code, one chip per code span | As text |
| Green callout, 💚 (Where we win) | One-cell table, cell background green `#e5f4e4`, opening with 💚 | `<aside class="callout win">`, opening with 💚 | `<callout icon="💚" color="green_bg">` | Quote block opening with 💚 |
| Yellow callout, ⚠️ (Do not fight here) | One-cell table, cell background yellow `#f9eeda`, opening with ⚠️ | `<aside class="callout caution">`, opening with ⚠️ | `<callout icon="⚠️" color="yellow_bg">` | Quote block opening with ⚠️ |
| Title-pair (bold title, its text on the next line, a gap before the next pair) | Bold title and text in one paragraph, a line break between; an empty paragraph between pairs | `<p><strong>` title, `<br>`, text `</p>`; the paragraph margin is the gap | Bold title, a hard line break, then text, in one paragraph; an empty paragraph `<p />` between pairs | Bold title line ending in a backslash (a hard line break), then text line; a blank line between pairs |
| Quote block with a title-pair (reality-check verdict, positioning block and its optional third line) | Quote block, bold title, a line break, then each text line, in one block | `<blockquote><p><strong>` title, `<br>`, text, one `<br>` per further line `</p></blockquote>` | Quote block, bold title, `<br>`, then each text line separated by `<br>`, in one block | `> **Title**\` then `> text`, every line but the last ending in a backslash |
| Profile fields (every Competitor Profiles field in `docs/data-contract.md`) | Not built yet | One row on the profiles hub (Profiles hub row); on the profile's view, Threat score and Group as tags under its name, then every other field, the evidence sources with their links; Threat score and Group as tags in the Notion colours, Talk/Implement and Latest signal graded as their marker and label (🗣️ Talk) | Page properties of the profile row; Threat score as a select tag in its marker's colour (🔴 High 5 and 🔴 High 4 red, 🟡 Moderate 3 yellow, ⚪ Low 2 and ⚪ Low 1 gray), Group as a select tag (1 · Direct orange; 2 · Adjacent, 3 · Partners and influencers, 4 · Emerging and niche and 5 · Alternatives gray), Talk/Implement and Latest signal graded as select tags, Latest signal on as a date, Latest signal as text | Frontmatter of the exported file; Threat score, Talk/Implement and Latest signal graded as their marker and label (🔴 High 4) |
| Source block (monthly review, one grey italic line per source) | Quote block, one italic paragraph per source line | `<blockquote class="source muted">`, one `<p><em>` per line | Quote block, each line `<span color="gray">` in italic | Quote block, one italic line per source |
| Numbered list | Numbered list | `<ol>` | Numbered list | Markdown numbered list |
| Toggle (monthly review working record; profile Older claims, Older signals and Working record) | No toggle block: a divider, then the toggle title as a bold paragraph, then its contents, open | `<details>` with the title in `<summary>` | `<toggle>` with the title as its first line, contents after a blank line | Bold title line, then its contents, open |
| Table | Table | `<table>` | Table | Markdown table |
| Divider | Divider | `<hr>` | `---` | `---` |
| Profiles hub (every competitor, two orders) | Not built yet | The opening view of the one profiles page, linking to each profile's view, with a Threats / By group switch. Columns: competitor and what they are, Threat score, Group (Group first in By group), Latest signal with its date, Latest signal graded. Rows fold into cards on a narrow screen, never a sideways scroll | The Competitor Profiles database with two views, never grouped. Threats, the default: Name, Threat score, Group, Latest signal on, Latest signal, Latest signal graded, Category, AI-native, Evidence sources, Last updated. By group: Name, Group, Threat score, Latest signal on, Latest signal, Latest signal graded, Group rationale, Category, AI-native, Evidence sources, Last updated. Both open with the hub's columns in the hub's order. On an existing database, a run only adds the missing columns and keeps the operator's order (`operating-rules.md` §11, Publishing profiles) | The shared folder, one file per profile |
| Bold heading (profile Open questions) | Bold paragraph | `<p><strong>` | Bold paragraph | Bold line |
| Link | Link | `<a>` | Link | Markdown link |

**Markers and scores are always text.** Emoji and scores are content, so they are written the same on every surface, and the parity check reads them (`skills/weekly-digest/digest_check.py`, parity mode). A profile chip on Notion is the same words in inline code, which renders as a grey chip; the words do not change. Parity compares chips in table cells as words; the reality-check sources line is not compared.

**Claude Artifact.** One self-contained page per output, holding its editions: styles live in the page, nothing is fetched from elsewhere. The page's colours follow the registers in `language-guidelines.md`; the class names above are the hooks.

**Claude Doc.** A doc has no text colour and no callout block. Table cells take a background colour from the editor's seven: gray `#f0efec`, red `#fbebeb`, orange `#f9ece7`, yellow `#f9eeda`, green `#e5f4e4`, blue `#e7f1fb`, purple `#efedff`. So a callout is a one-cell tinted table at full width, its column set to the page width (720 px), so it reads as a box and not as a cell; a callout of several lines keeps them in that one cell, one paragraph each. A plain quote block was tried first and was missed by the reader. Grey lines stay italic, the one place a doc cannot match the other read layers. Layout, in this order: a divider between the opening line and the legend; a divider after the legend; before each section title, a divider, then an empty paragraph (an empty paragraph block, never a non-breaking space), then the title in bold; competitor titles in bold with no empty paragraph before them; an empty paragraph between two items of the same section; dividers stay for sections and competitors only. A highlight, where one exists, is bold. Docs show a byline (date and author) under the title; it adds no section or score, so parity holds. Checked in render tests on 2026-11-23.

**Notion.** Read back every write: toggles, callouts, tables and chips fail silently (`operating-rules.md` §11). In the returned markdown, look for escaped tags, orphaned summary lines, runaway indentation, or a span wrapped around a link, which splits into several spans. A table of contents block cannot be inserted through the API: remind the operator to add it by hand.

**File.** Plain markdown, exported to the shared folder named in `configuration.md`, never the data folder.

**Claude Artifact, profile view.** Each profile view opens with Copy link and Copy profile, so a reader shares or extracts it in one click. The viewer blocks the native share sheet and downloads, so these two buttons stand for them. Copy link copies the page's address plus `#` and the competitor identifier, which opens that profile's view, and Claude's own Share link follows the open view. Copy profile includes the text inside closed toggles and copies the same text at any screen width. Every view opens at its top: the page turns off scroll restoration, ignores any scroll the reader did not make in its first seconds, and never scrolls Claude's outer page, which on a phone hides Claude's bar and leaves a grey band. Back on the hub, the reader's chosen order is kept, even when the browser blocks storage. Tables fold into cards on a narrow screen, each label above its value. Links to sources open in a new tab; where the viewer blocks new tabs, as Claude's does, a click copies the link and says so. No heavy dividers between sections. A working page to start from: `docs/examples/groundline-profiles-page.html`. Its Copy link holds `[profiles page address]` until the page exists: the first run publishes the page, reads its address, writes it in place of the placeholder and publishes again, so Copy link works from the first share. Styles stay in the page, with no external fetch, fonts included. Checked in Claude's viewer at phone and desktop width on 2026-11-30.

**Claude Artifact, output page.** The weekly digest, the flash report and the monthly review each have one page. The page opens on a hub, the list of every edition, newest first. Each edition is a view of its own, reached by `#` and its view key. A working page to start from: `docs/examples/groundline-digest-page.html`.

| Output | View key | Hub line |
|---|---|---|
| Weekly digest | `week-` and the Monday of the run's week in UTC, `week-2026-11-30` | The edition's title |
| Flash report | `flash-`, the flash report's date, then its whole question from the title: lowercase, accents removed (é becomes e), apostrophes dropped (straight or curly), every other character that is not a to z or 0 to 9 turned into a hyphen, repeated hyphens kept as one, a hyphen at either end removed, `flash-2026-12-02-does-sorrels-portal-reach-our-buyers` for "Does Sorrel's portal reach our buyers?" | The edition's title |
| Monthly review | `month-` and the month reviewed, `month-2026-11` | The edition's title |

- **Page.** Created with no doctype and no `html`, `head` or `body` tags of its own: the service adds one wrapper. The stored page then carries that wrapper, and a run that republishes the stored file keeps it as it is. Its `<title>` names the output. Styles stay in the page, with no external fetch.
- **Hub.** A `<section class="view" id="v-hub">` holding the list `<ul id="list">` and one stamp line: `<p class="muted" id="stamp"><em>Last edition added on [date, as 2026-12-01] by [who published].</em></p>`. Who published is "a scheduled run" when a schedule started the run, and "a run with the operator" otherwise. The list is built from the edition sections when the page opens, so adding an edition never edits the list.
- **Editions.** All inside one `<div id="editions">`. Each edition is a `<section class="view edition">` with `id="v-[view key]"`, `data-date` (the date the hub sorts on: the Monday or the flash report's date as 2026-11-30, the month as 2026-11), `data-label` (its hub line) and `data-by` (who published, worded as in the stamp line). Inside it: a link back to the hub, the edition drawn through this adapter, and Copy link under its title. An edition holds no `<section>` of its own.
- **Copy link** copies the page's address plus `#` and the view key. The page carries its own address for this: the first run publishes the page, reads its address, writes it in place of `[page address]` and publishes again.
- Every view opens at its top. Links to sources open in a new tab; where the viewer blocks new tabs, a click copies the link and says so.

## Index per output

Each output has one index on each read layer, listed in the Read layer addresses collection (`docs/data-contract.md`):

| Read layer | The index is | A new edition is |
|---|---|---|
| Claude Doc | One doc per output, holding every edition, newest first | Republished into that doc, on top. Each earlier edition stays below it, after a divider and a bold line `Earlier edition, [date]`. An edition's link is the doc's address |
| Claude Artifact | One page per output. It opens on a hub that lists every edition, newest first, and holds each edition as a view of its own (Claude Artifact, output page) | Added to that page as one more view, with two exact replacements on the stored page (`operating-rules.md` §11, Adding an edition on a Claude Artifact). Its link is the page address plus `#` and its view key |
| Notion | The home page | A page under the home page |
| File | The shared folder | A new dated file in the shared folder |

**Competitor profiles are the exception: one entry per competitor, not editions.** Their index is the profiles hub (Profiles hub row): on a Claude Artifact, one page that opens on the hub and holds a view per competitor, so the page is shared once and a new competitor needs no new share; on Notion, the Competitor Profiles database; in File, the shared folder. An update republishes the profile in place (`operating-rules.md` §11, Publishing profiles).

**Why one page on Claude.** A page or doc a run creates is visible to its owner only, and no run can share it. So on Claude a new edition never gets a new page: it is republished into the one page the operator shared once. A scheduled run republishes a page shared with anyone who has the link with no approval asked, and a signed-out reader sees the new version, both tested on 2026-11-27. A new page per edition was tested the same day: readers hit a sign-in wall on every edition. Adding an edition as one more view keeps the page whole: a run changes two exact places and never retypes the editions already published. A scheduled run added an edition this way with no approval asked, from a Claude project and from another session, tested on 2026-12-01.

---

*v14*