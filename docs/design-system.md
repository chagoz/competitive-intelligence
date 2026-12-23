# Design system

*How every page the system publishes on a Claude Artifact looks, and why: the output pages (weekly digest, flash report, monthly review and their home), the competitor profiles page and the Stories page. This page owns the rules. The code lives in `templates/page-kit/` (styles, icons, one snippet per component). Which markup a read layer uses for each element lives in `templates/read-layer-adapters.md`. Written for the people and the agents who build or change a page.*

## 1. Principles

The reader is a busy executive with a few minutes. The page should feel well made and calm, and give the right amount of information with as little decoration as possible. Nothing on the page tells the reader how to feel.

Colour carries meaning or it is not there. Black, white and greys do all the structure. The only hues are the threat colours and two faint tints for where we win and where not to fight.

Hierarchy comes from weight, size and space, not from boxes.

The system speaks quietly and positively. What it did sits in a small row, for readers who want it. It says what was done, not what was missed: "every source read", not "nothing missed".

Say each thing once. No line restates its heading, a count, a date or a threat level, and no section repeats the lede.

One component, one logic. Each block on every page is one of the 44 components below. Two blocks that look alike are the same component, or a rule here says why they differ. A new block is built from existing components first (section 5); a new component needs the design owner's ok.

## 2. Tokens

### Type

One family: Hanken Grotesk (SIL Open Font License), embedded in the page so nothing is fetched. No second face, no serif, no italic anywhere: the base rule sets `em`, `i` and `cite` to normal. Grey text does what italic used to.

| Role | Size | Weight | Colour | Used for |
|---|---|---|---|---|
| Page title | 52px, phone 34px | 600 | Ink | Edition title, competitor name, story name; the home card's edition title, 34px at every width |
| Lead item | 26px | 600 | Ink | The three picks of an edition only |
| Lede | 20px | 400 | Ink | The paragraph under a page title, a quote, an open question |
| Item title | 21px | 600 | Ink | Every item (I1) |
| Body | 17px, line height 1.62 | 400 | Ink | All running text |
| Label | 17px | 600 | Ink | The head of a labelled paragraph (T4), a competitor name standing alone (T3), Talk or Implement. The only bold inside content |
| Small | 14px | 400 | Grey 1 | Sources, notes, meta lines, grey lines, Details content, table cells after the first |
| Eyebrow | 12px caps, tracking 0.09em | 600 | Grey 2 | Section titles, callout names, table headers, status words |

No bold inside running text. Sizes come only from these roles and the three exceptions below; `scripts/check-sizes.py` fails any other size in the page kit's styles.

Exceptions: the brand name keeps its ported size, 16px; the header menu words are 11px caps; strip letters and counts are 10/11px to fit the cells.

### Colour

| Token | Light | Dark | Use |
|---|---|---|---|
| `--bg` Ground | #ffffff | #0c0c0c | Page |
| `--ink` Ink | #0b0b0b | #f2f2f2 | Content, icons, arrows |
| `--g1` Grey 1 | #555555 | #ababab | Secondary text |
| `--g2` Grey 2 | #6e6e6e | #8f8f8f | Labels, eyebrows, dates, certainty words. 4.5:1 on every ground |
| `--rule` Rule | #e7e7e7 | #262626 | Every divider |
| `--hov` Hover | #f2f2f1 | #161616 | Hovered item or row, search field, empty strip box |
| `--tint` Tint | #f5f5f3 | #151515 | Callouts: What's for us, decisions |
| `--win` Win tint | #eff4ee | #121812 | Where we win |
| `--nof` No-fight tint | #f8f1ea | #1a1511 | Do not fight here |
| `--hi` High threat | #e0182d | #ff4d5e | Dot |
| `--mid` Moderate threat | #f2a900 | #ffc233 | Dot |
| `--lo` Low threat | #c4c4c4 | #4a4a4a | Dot |

The page follows the reader's light or dark setting. Threat colour appears only as a dot, always next to its words.

### Space, corners, icons

- 40px between sections, one 1px grey divider between two sections only: never under a title, never after the last row of a table or list. No black dividers; the 2px ink bar of a quote and of the rail's current section are marks, not dividers.
- An item has 20px by 24px of padding, so its hover ground leaves room on both sides. 16px between blocks inside an item (source line to What's for us, quote to source).
- A label or a competitor name sits 6px above the text it names. An icon sits 6px before its word.
- Corners are 2 to 3px.
- Icons are line icons, 16px, in ink, drawn for this system (`templates/page-kit/icons.html`). Implement is the one solid icon (a rocket); Talk is a round bubble; a story is three lines. One arrow for every link: sharp, ink, small move on hover. No icons on section titles, except the story icon on a section that lists stories (R2).

## 3. Writing rules the page enforces

- **What it is comes first.** In any text, Talk or Implement comes first, then the threat, then the story. Only a table keeps its own column order.
- **Threat words.** Always "High threat 5", "Moderate threat 3", "Low threat 2", next to the dot. Never "Medium", never a check mark next to a threat. In an edition row (H2) the number is a count, not a score: a level that comes more than once reads "High threat ×2", the ×2 in g2.
- **One date per component.** An item shows only "Read [date]" in its source line. A source's own date sits in that source's tooltip.
- **No type words.** Signal, Change, Claim and Event stay in the data; the page never prints them.
- **An icon never sits alone at a line end.** It wraps with its word; an arrow wraps with the last word before it.
- **Every item has a title.**
- **Every link opens its exact target.** A competitor name opens that profile, a story opens that story, an edition opens that edition. Never a hub or list page in its place.
- **Who ran it is said once,** in the footer, read from the stored `data-by`. No name is stored or shown.

Eight system rules hold on every page. `scripts/check-pages.py` fails a page that breaks R1 to R4, R7 or R8, and runs on every pull request; R5 is a method rule (`rules/analysis-rules.md` §3), so the run stores what the page draws; the run's page check (`skills/weekly-digest/digest_check.py`, parity mode) fails a view that breaks R6.

- **R1. A table's title is an eyebrow.** A table's title is the 12px caps grey eyebrow, the same style as its column titles, never a bold label (T4, `.lab`). Write it `p.eyebrow.tt`: inside a section it titles the table, not the section.
- **R2. The story icon marks stories.** Every column title, label or section title that lists stories (Story, Stories, Stories that built) carries the story icon (`#i-story`) before its word. It is the one icon a section title may carry.
- **R3. A competitor name standing alone is semibold.** A competitor or story name standing alone in a table cell or row (L1 to L4, L2 rows, watch list rows) is `.cn`: semibold 600, linking to its page when that page exists. Inside running text it stays regular.
- **R4. Meta order and threat words.** In a meta line, Talk or Implement comes first, then the threat, then anything else (New signal, the story). A level is always written "<Level> threat <n>" (High threat 4, Moderate threat 3, Low threat 2): a page never shows a bare level ("High", "High threat" with no number, "High 4", "High 4/5") and never mixes scored and unscored levels. The level is the band of its number (Low 1 or 2, Moderate 3, High 4 or 5, `rules/analysis-rules.md` §3), and a threat dot beside it takes that level's colour from its class. A Talk or Implement mark carries its own icon (bubble or rocket), and a story's Growing status always carries the up arrow, which marks nothing else. Every icon outside the page's frame sits only in its own place: a mark, a status, a gap or info line, a certainty word, a sort arrow, the copy button, the search field, or before the words of a story list's title.
- **R5. A group of signals takes their Talk or Implement only when they agree.** Anything that groups several signals (a Theme Watch row, a story, a summary item) shows Talk or Implement when all its signals agree, and none when they are mixed or carry none.
- **R6. Every word a reader can see is what the run stored.** No words hide on a view: nothing hidden (`hidden`, `display:none`, `template`, `noscript`, a part the kit hides), commented out, written inside a drawing (svg), a divider or an image's alt text, and no aside or footer inside a section. A view holds no style, script or embedded frame. An inline style sets only spacing (never negative) or the link line, and no element carries a browser tooltip (`title`). The footer holds only who ran it and the credit line: `data-by` is "a run with the operator" or "a scheduled run", `data-version` is the version alone. The back link names its parent ("All editions", or "Competitors" on a profile), a Copy button shows only its icon, and a view holds no form field. A cut-off story name's popup (`data-full`) is the name itself. The title is the stored title (an edition's level 1 heading, a profile's Name). The date line names the run's date (`data-published`: its day, weekday and week). The covers line names the window the stored opening states; any other note beside it holds only the opening's words and dates. Every Read date reads "Read 10 Sep 2026" (I3): on an edition the run's date, on a profile the point's stored Read. A tooltip holds one of three things only: the kit's definition of its word (below), one date note from its own stored source line (its dates and words that line gives), or a story's competitor names. The key holds the kit's wording, Implement first. The side rail holds only its title, the key and its links. It names each pick by its item's title and each section by its title (a title may be cut to its start; a long one may be named by its first word and words the section holds, keeping any no or not of the title); every link opens a part of the view, once.
- **R7. A page holds only the page kit.** A page carries one `<style>`, the kit's, and every class on it is one the kit defines (`templates/page-kit/`). Its `<style>` holds only the kit's rules, unchanged, and imports nothing (the run embeds the current kit each time it publishes), no stylesheet is linked, and an inline style sets only display, a top margin or the link line. A run never adds a stylesheet, a class or a drawing of its own: every part is drawn with its component, old-form profiles included (`templates/read-layer-adapters.md`, Claude Artifact, profile parts). A page that breaks R7 fails the page check and is redrawn with the components before it is published.
- **R8. The Stories page shows no store words.** The run draws the Stories page wholly from stored fields, so what a reader sees there, the text and the titles, labels and popups, never names the store's own tables, columns or rows, such as a Signal history row or a Story cell. The words are listed under Never on a page in `rules/language-guidelines.md`. A part with nothing to draw is left out, never explained in those words. A profile or an edition shows stored prose, so R8 does not judge it: an older one keeps the words it was written with.

The kit's one wording for each word a tooltip explains (O1) and for the key:

| Word | Tooltip |
|---|---|
| Confirmed | Confirmed: we are confident this is accurate, whoever said it. |
| Reported | Reported: credible, but not fully verified yet. |
| Inferred | Inferred: our own reading, not stated by a source. |
| Our reading | What we conclude from the evidence, not what they say. |
| Key | Implement: they shipped it · Talk: they said it |

## 4. Components

44 components in eight groups. The id names the same component in the snippets (`templates/page-kit/snippets.html`, `data-component="ID"`), in this table and in any review. Classes are the hooks in `templates/page-kit/kit.css`.

### Page frame

| Id | Component | Where | Rule | Classes |
|---|---|---|---|---|
| F1 | Header | All pages. | Brand left with the radar mark (goes to the latest edition, the home), a grey divider, then the pages in 11px caps grey, current page in ink. One icon button right: copy link. No share or download button: Claude's own ••• menu next to the page name holds Share and Export. When the space is narrow (phone, or a narrow column) the pages become a second row under a grey line. Each icon button names itself in the one tooltip style (O1) on hover and focus, never the browser's own title box. | `.hdr .brand .nav .acts` |
| F2 | Page title block | Every page and view. | Back link (F5) if the view has a parent, eyebrow with the one date of the page (an edition reads "Wednesday 9 Dec", a divider, "W50"), title (52px, 34px on phone), system row (F6), then the lede (T2). The date appears here only, never again in the title. | `.back .eyebrow .t52 .sys` |
| F3 | Side rail | Edition "In this edition", profile and story "On this page". | Caps title, then one row per section. The section in view gets the hover grey, ink text and a 2px ink bar; at the top of the page that is the first section. In an edition the three picks show first with their threat dot. The Talk and Implement key closes the rail. | `.rail .pick .key` |
| F4 | Footer | All pages. | Two grey lines. The system log (what was read, last change) then the credit. The name and version are plain text; only License and See it on GitHub are links, each to its own place. Nothing already shown on the page is repeated here. Written as a `<footer>` element, so the credit is found the same way on every page. | `footer.foot .cr .lk` |
| F5 | Back link | Edition, profile, story views. | One style everywhere: 12px caps grey with the same arrow, names the parent ("All editions", "Competitors", "Stories"). | `.back` |
| F6 | System row | Under every title. | The system's own voice: 14px grey, a status icon, positive wording, at most two parts. Each part is short: dates as "26 Oct", never hours. A gap uses the alert icon (C6). When the row is too narrow, a whole part (icon and words) moves to the next line; a part never breaks in two, and no line starts or ends with a separator. | `.sys .u` |

### Text

| Id | Component | Where | Rule | Classes |
|---|---|---|---|---|
| T1 | Section | Every page. | Eyebrow title in caps, one grey subtitle saying what the section is, then its content. 40px between sections. A 1px grey divider only between two sections, and between two items of the same section: never under a title, never after the last row of a table or list. Content starts 20px under the title or subtitle. A section that holds only a callout (Do not fight here after Where we win) sits under the one above, with no divider. A profile has no group eyebrow above its name: the group is said in the facts. | `.sec .eyebrow .sub .sec.join` |
| T2 | Lede | Page and profile openings. | 20px, ink, one paragraph, says what the page or competitor is. Never repeats the title. | `.lede0` |
| T3 | Competitor name | Every page. | Standing alone (a table cell, a compact row, a watch list row, an item title naming only the company): semibold 600, links to the profile (R3). Inside running text: regular, no link. Above a text it sits 6px from it, the same gap as a label (T4). | `.cn .lab` |
| T4 | Label | Inside a section: Verdict, Where they're going, What they are. | Body size, semibold 600, on its own line, 6px above the text it names. A label is never in caps. Caps are kept for the Eyebrow role and the small grey labels drawn in its style: section and table titles, column headers, callout names, a follow-up's status word (I6), an opportunity's kind (I8) and a fact's label (L6). | `.lab` |
| T5 | Positioning quote | Profile, What they claim. Also: flash What users actually say (inside its item, after the body), monthly surprise in their words. | Their own words only, never ours, at lede size in semibold. A 2px ink bar runs the full height of the quote: it marks a quote, it is not a divider. Under it, outside the bar, one small grey line says who said it and where, then the reading if there is one. | `blockquote.q .qn` |

### Items

| Id | Component | Where | Rule | Classes |
|---|---|---|---|---|
| I1 | Item | Digest signal, pulse block, profile claim, proof, change, reality check row. Also: flash strategy brief, flash Talk versus implement, flash What users actually say (with a T5 quote), monthly Theme Watch (one per active theme), profile Bets reading (tags in the meta line, What it means for us as C1), lead of Where they touch us, monthly key learning (I10). | Same parts in the same order: title, meta line (I2), body, source line (I3), Details toggle (I4) if there is a note, What's for us (C1) if there is one. Two sizes: lead (26px, the edition's three picks) and item (21px). Every item has a title. An item reached by a jump (a pick in the side menu) lands 80px from the top, below the header, as a section does. On a profile, What changed shows at most three items since the last scan. Hover: grey tint, 20px by 24px padding everywhere, copy icon top right. What's for us always sits 20px under the part above it. | `.it .lead .cp` |
| I2 | Meta line | Under every item title and in every row. | One line only: Talk or Implement first (what it is), then threat, then story. An icon never sits alone at a line end: it always wraps together with its word, and an arrow with the last word before it. The same order wherever these sit in text; only a table keeps its own column order. No date, no type word. It takes the full width of the item. Only when the line reaches the item's right edge is the story name cut with "…", and it shows in full on hover. No fixed size limit. | `.meta .ti .st` |
| I3 | Source line | Every item. | 14px grey, one line: "Read [date]", origin and certainty, then the sources as links. The read date is the component's only date; a source's own date is in its tooltip, on a source with no link too (its name underlined, as the digest does). Several origins follow each other. No brackets, no body size. A wrapped line never starts with a separator. Every source shown on a page uses this line, inside a reading (I5) too, never body text. Dates in meta and source lines read "10 Sep 2026". | `.src` |
| I4 | Details toggle | Items with a reading note. Also: monthly Working record. | "Details" in 14px semibold ink with a chevron, so it reads as a control, closed by default, under the source line. Open, it shows the note in 14px grey. Only for a note; the source never hides in it. A table inside it (an older stored table) wraps its text at word ends and never runs out of the reading column; on a phone, what still does not fit scrolls in its own box, as every table does there. | `details.dt` |
| I5 | Verdict | Profile, Reality check. | A Reality check row tests one of their claims. Left: the question, ending with a question mark, what we found, then origin and certainty in the meta line, and Details (read date, sources, longer note). Right, in its own column: "Our reading" (our conclusion from the outside, explained on hover), Talk or Implement, and the verdict in one short clause. On a phone the verdict column moves under the text. | `.it .v3 .v3l .v3r .meta.mw` |
| I6 | Follow-up row | Edition, Follow up. | Open rows first, then Closed. Status word in 12px caps (Open in ink, Closed grey), then the text. Readers see only Open or Closed: a decision that waits for the operator stays on its profile and is asked in the improvements message, never shown in the edition. | `.fr .sw` |
| I7 | Watch list row | Edition, Next week. | Competitor name semibold, then what to watch in body text. A divider between rows, none after the last. | `.wr` |
| I8 | Opportunity | Edition, Opportunities. | Kind as a 12px caps grey label above, title in semibold body size right under it (4px), text under. No number. Titles start with a capital, also after an opening quote. When the stored opportunity closes on a certainty line, it is the grey source row with its word (Inferred), never dropped. | `.eyebrow .lab .src` |
| I9 | Items in a section | Profile, What changed (and What they actually do, What they claim). | Every line is an item (I1): a short title, the body, then the source line. What changed shows at most three, newest first, since the last scan, then a closing grey line (C6) on what did not change. The meta line (Talk or Implement, then threat) appears once the run stores them for these items. | `.sec .it .ln` |
| I10 | Surprise sentence | Monthly review, key learning. Replaces the yellow highlight. | An item (I1) whose title is the finding. The one sentence that carries the surprise takes no new style. It goes where its kind already lives: their own words go in a quote (T5) with who said it, a sentence about us goes in What's for us (C1), anything else closes the body as plain text. | `.it .q .qn .fu` |

### Callouts

| Id | Component | Where | Rule | Classes |
|---|---|---|---|---|
| C1 | What's for us | Digest item, story "What it means for us". Also: monthly surprise about us (I10), profile Bets reading "What it means for us". | The label is the block's own name (What's for us, What it means for us). Grey tint, 18px by 22px padding, 12px caps grey label, body text in ink, weight 400. Copy icon on hover. | `.fu .cpb` |
| C2 | Where we win | Profile. Also: "They are good at" in Where they touch us. | Faint green tint, same padding and label as C1. Each point is a semibold label line, then its text; a divider between points, stacked. Copy icon copies the whole block. | `.fu.win .pt2 .lab` |
| C3 | Do not fight here | Profile, after Where we win. Also: "Where they lose" in Where they touch us. | Same as C2 with a faint orange tint. | `.fu.nof .pt2 .lab` |
| C4 | Decided / Open decision | Profile, above What changed. | Grey tint like C1, label "Decided" or "Open decision", one short sentence. No icon. | `.fu .cpb` |
| C5 | Open questions | Profile and story. | Lede size, ink, no bold. Several are numbered, numbers in ink, a divider between them. One question: same text, no number. Copy icon on the block. | `.oq` |
| C6 | Grey line | Empty section, nothing found, gap. Also: monthly data-sufficiency note, Who owns whom when nothing changed, Theme Watch quiet themes (one line naming them all) and themes not read (alert). | One 14px grey line with its icon: info for a neutral note, alert for something missing or not confirmed. Never a block, never bold. | `.gl` |

### Tables and lists

| Id | Component | Where | Rule | Classes |
|---|---|---|---|---|
| L1 | Competitors table | Profiles hub. Interactive. | Search field above (grey fill), sticky header, sort by clicking a column header (arrow on the sorted one). Default sort: threat, highest first. Columns: competitor (name, one grey line), threat, group, latest signal. Last scan is said once, in the page's system row. A row opens the profile. On a phone the threat column is as narrow as its words (14px) so the competitor column gets the room. Correction 12 Dec: on a phone the threat moves into the grey line under the name, first, and the column is hidden. Cells other than the name are 14px. | `.search .tb .srt` |
| L2 | Quiet competitors | Edition, end of Competitor pulse. Also: monthly Who owns whom (name, New owner, Bought or Renamed, grey note with the date). | Compact, no header sort, under its table title "Other competitors" (an eyebrow, R1) so the reader knows what it is, with space above the label as after any item. Name, status word in 14px ink (Quiet, or Unconfirmed with the alert icon), a short note in 14px grey. Status and note share one size. Unconfirmed competitors that share a reason are one row: their names, each a semibold link to its own profile, separated by commas, then Unconfirmed and the note once. Not interactive. On a phone each row is one block: name and status on one line, the note under it. | `.tb.cmp` |
| L3 | Stories table | Stories hub. Interactive. Also: monthly Stories that built, profile Stories (filtered). | The Story column title carries the story icon (R2). The story is the widest column: its name in semibold (`.cn`, R3), one grey line under it, wrapping if needed. Everything else is 14px and squeezes: competitors (one name, then "+ N more" with a list tooltip, so the column stays narrow), signals count, the strip (H3, small, one letter per month), status. Every small box is interactive: hover or focus shows its tooltip. Growing always carries the up arrow. In a narrow column (side panel) competitors and the count move to a grey line under the story name; on a phone the status joins that line too, so the story and its strip keep the room. A row opens the story. No sorting. Monthly Stories that built: columns Story, Signals, Status only; under the name the latest step, then "N competitors" with the names in a list tooltip (O3), never a date and no Competitors column. On a phone it is not a table: one story per row, in one column. Name, its one line, the months strip at full width, then competitors, signals and status in one grey line (option A, chosen 12 Dec). | `.tb.sty .nar .ph .sp` |
| L4 | Competitors in a story | Story page. | Same table as the stories table (L3), with the competitor in place of the story: Competitor (semibold, links to its profile), Threat, Signals as a number, Over time as the small strip (H3) holding only this competitor's signals. Same header, sizes and tooltips as L3. With fewer columns than L3 it keeps them longer: only on a phone do threat and count move to a grey line under the name. Sorted by signal count, latest signal first on a tie. | `.tb.cis2 .nar .sp` |
| L5 | Claims table | Profile, What they claim. Also: flash vocabulary map, story page signals. | Two columns. Left: the read date (grey), what they said, the source line under it. Right: Talk or Implement. Latest 5 only; older claims and the signal history are not shown to readers. On a phone the right column is only as wide as its word. On a phone it is not a table: each row stacks, Talk or Implement first, then the text and its source line. | `.tb.clm .src` |
| L6 | Facts | Profile, under the lede. Also: tracked employees, a Theme Watch item's Activity this cycle (and Since last cycle when it is not New signal). | Two columns: 12px caps grey label, value in body text, 18px between rows. Order: Category, AI-native, Why direct, Deals lost, Website, Evidence. | `.facts` |
| L7 | Threat summary | Profiles hub, edition card. | Dot, number in ink, word in grey, separated by grey dividers. Each part filters the table below (it is navigation, not decoration). On a phone, one line per threat level, no dividers. | `.risk` |

### Overlays

| Id | Component | Where | Rule | Classes |
|---|---|---|---|---|
| O1 | Definition | Certainty words, a source's own date. | One or two sentences in grey. No title. A word's definition is the kit's one wording (section 3, R6); a source's own date is its stored date note. | `.tip .pop` |
| O2 | List | Story strip cell, rail pick truncated. | Small caps title carrying the one date, the count and the threat ("October 2026 · 2 High threat"), then one row per entry: dot, competitor semibold, the text. No date repeated in the rows. | `.tip .pop .li` |
| O3 | List with a link | Hub counts: competitors, stories. | Same as O2, one name per row, a divider, then a last row that goes to the full page. | `.tip .pop .li2 .more` |
| O5 | Icon label and toast | Icon buttons; after a copy. | An icon button shows its name in the O1 box. A toast is the same box at the bottom of the screen, one word ("Copied"), for 2 seconds. | `.toast` |

### Controls

| Id | Component | Where | Rule | Classes |
|---|---|---|---|---|
| K1 | Copy icon | Every block: items (I1 and the items built from it), callouts (C1 to C4), follow-up rows (I6), watch list rows (I7), ledes (T2) other than the home and hub ledes, facts rows (L6), and each body row of a content table: quiet competitors (L2), competitors in a story (L4), claims (L5). | The edition's copy icon, top right of the block, 16px grey, on hover and focus. Items and callouts store it in their markup. The page's script (kit.js) adds it to the other kinds when the page opens, so the stored markup of those blocks stays as it is and a page published with an older kit shows none. It sits at the same place beside the text as on an item, and the text always keeps room for it, so showing it moves nothing. A content table wider than its box when it first shows gets none, so the icon never sits off screen or adds sideways scroll. It copies its whole block: a table row, never one cell; a facts row, its label and value. Never a text button. Navigation rows carry no copy icon: the home's edition rows (H2), the competitors hub rows (L1) and the stories table rows (L3) open a page as a whole. | `.cp` |
| K2 | Show all | Long lists. | 14px semibold ink with the arrow, right after the list or table, which holds every item. The page's script shows the latest 8 and opens the rest in place on a click, Enter or Space. | `.more` |
| K3 | Search field | Profiles hub. | Grey fill, search icon, placeholder in grey, no border. Filters as you type. | `.search` |

### Hub and story

| Id | Component | Where | Rule | Classes |
|---|---|---|---|---|
| H1 | Latest edition card | Home. | One card with a thin border: eyebrow "Latest edition · date · week", the title (no date in it), the opening line, the three picks as rows with their dot, then "Read the edition" with the arrow. | `.card .lr .more` |
| H2 | Edition row | Home, earlier editions. | A list, one row per edition, a divider under each row. Date in ink with the week under it, the title semibold with the arrow, then the threat in words, right-aligned in small grey: a dot and its level (High threat), with ×2 in lighter grey when a level comes more than once. Dots never stand alone: a dot without its word reads as decoration. The whole row is the link and tints on hover. On a phone: date small, then the title, then the same threat words under it. The kind of edition is said by its title, so no extra marker: say each thing once. | `.eds .er .rk` |
| H3 | Story strip | Stories table, competitors in a story. | Before, then the last 6 months, matching the 6-month archive. Before is wider and shows its count. Each month: one dot per signal in its threat colour, a number when there are 3 or more, the month under it as one letter. Every box, empty ones included, shows the list tooltip (O2) on hover and focus: month, count and threat, then one row per signal. The number is drawn from the box's `data-n`, so no italic-prone tag holds it. | `.sp .c .bf`, `i[data-n]` |

## 5. Reuse map

These blocks have no component of their own. Each is built from the components above, so a change there reaches them too. Before drawing anything new, check it against this table and section 4.

| Page | Block | Built from |
|---|---|---|
| Flash | Strategy brief | I1 Item, one per strategy |
| Flash | Vocabulary map | L5 table |
| Flash | Talk versus implement | I1 Items, Talk or Implement first in the meta line (I2) |
| Flash | What users actually say | I1 Item per competitor, one T5 quote with where it was said when a reviewer sentence is stored |
| Monthly | Key learning and its surprise | I10 (I1 + T5, C1 or plain) |
| Monthly | Who owns whom | L2 compact rows under an eyebrow table title (R1); C6 when nothing changed |
| Monthly | Stories that built | L3 Stories table: Story (with the story icon), Signals, Status; latest step and N competitors under the name |
| Monthly | Theme Watch | I1 Item per active theme (meta line: Talk or Implement, threat, New signal), L6 facts for Activity this cycle, C6 for quiet themes and themes not read |
| Monthly | Working record | I4 Details toggle |
| Monthly | Data-sufficiency note | C6 Grey line |
| Profile | Bets reading | I1 Item, its tags in the meta line, What it means for us as C1 |
| Profile | Stories | L3 Stories table, filtered to this competitor |
| Profile | Tracked employees | L6 Facts row |
| Profile | Where they touch us | I1 lead item, then C2 and C3 |
| Story page | Signals | L5 table |
| Home | Kind of edition | The title says it (H2); no marker |

## 6. Pages

Every page opens with F1 and the F2 title block and closes with F4. In between, each page is these components, in this order.

| Page | Components, in order |
|---|---|
| Output home | H1 latest edition card, then H2 rows for every earlier edition (weekly, flash and monthly together, newest first) |
| Weekly digest | F3 "In this edition". T2 opening line. Then T1 sections: Three things to remember (I1 lead items with C1), This week in AI (I1), Regulation watch (I1, or C6), Follow-up tracker (I6), Competitor pulse (I1, then L2 for quiet competitors), Opportunities (I8), Next week watch list (I7). Closing lines as C6 |
| Flash report | F3. T2 scope line. T1 sections: Three things to remember (I1 lead), the strategy brief (I1 per strategy), The vocabulary (L5), Talk versus implement (I1), What users actually say (I1 per competitor with a T5 quote), Where nobody is playing (I1), Regulation watch and What is hot elsewhere when present (I1), Open questions (C5). Closing lines as C6 |
| Monthly review | F3. T2 context. T1 sections: the things to remember, titled by their count, The three things, Two things to remember or One thing to remember (I1 lead; with one learning, that one learning drawn in full as an I10 item and no Key learnings after it), Key learnings (one I10 item per learning, its title the finding, with two or three), What changed in the category (I1, then Stories that built as L3 and Who owns whom as L2, each under an eyebrow table title), Where the opportunity sits (I8), Data-sufficiency note (C6), Working record (I4: each part name a T4 label, each item its bold title, a line break and its one or two lines; Theme Watch as I1 items, C6 for quiet themes) |
| Competitors (profiles hub) | F6 with the last scan, L7 threat summary, K3 search, L1 table |
| Competitor profile | F5 back to Competitors, the name as title, F6, T2 lede, L6 facts, F3 "On this page". C4 above What changed. T1 sections: What changed (I9, then C6 on the threat), Reality check (I5), What they claim (T5 then L5), What they actually do (I9), Bets reading (I1), Stories (L3, this competitor), Where we win (C2), Do not fight here (C3), Open questions (C5). Smaller profiles (groups 2 to 4): Where they touch us (I1 lead, then C2 and C3) and What would change the picture (I1). Signal history and the Working record are never shown to readers |
| Stories (hub) | L3 table |
| Story page | F5 back to Stories, the name as title, F6 status row, T2 lede, F3. T1 sections: Signals (L5), Competitors in this story (L4, which is also its Over time view), Open question (C5), What it means for us (C1) |

## 7. Phone and narrow columns

Every page works from 320px wide and in a narrow column (the side panel). Components react to the width of their own column, not only to the screen:

- F1: the pages become a second row under the brand.
- I3 and I2: a wrapped line never starts with a separator; the meta line cuts only the story name, at its end.
- I5: the Our reading column moves under the text.
- L3: competitors and the count move to a grey line under the story name, then the status joins it on a phone. L4 keeps its columns longer and moves threat and count under the name only on a phone.
- H2: the threat words move under the title.
- F3 "On this page" is hidden below 1180px.

## 8. How a page is built

- `python3 scripts/page-kit.py page body.html page.html` wraps a body made of snippets into one self-contained file: the font, the styles, the icons and the copy behaviour live inside the page, so nothing is fetched.
- Every page carries the page kit's number (`templates/page-kit/VERSION`) in a `ci-page-kit` line of its head. `python3 scripts/page-version.py page.html` reads it. A run that finds an older number on the competitor profiles page rebuilds it from the store with `python3 scripts/render-profiles.py`, checks every view, and publishes it at the same address before it adds anything, only when every view passes. On the digest page and the Stories page, `python3 scripts/refresh-page.py` keeps every view as it is and swaps the current kit in around it (styles, script, header, the digest home), applies the upgrade steps in `templates/page-kit/upgrades.py`, and writes the page only when every view reads word for word as before.
- The stored content never changes for the look. Every heading, marker and score is stored as the templates write it; the page draws the dots, icons, eyebrows and "On this page" when it shows. The parity check reads the stored page.
- Header links hold `[digest page address]`, `[profiles page address]` or `[stories page address]` until that page exists (`templates/read-layer-adapters.md`). The page's script hides such a link when the page opens, and hides Copy link while the page's `data-address` holds `[page address]`.
- Not stored by a run yet, so not drawn yet: the count of sources read under an edition's title, the trend against last week on the home, deals lost in the facts, and "The real threat" sentence on a profile.

## 9. Changing the design

1. Find the component by its id. Change its rule here first, then its snippet and its styles in `templates/page-kit/`.
2. Build the gallery (`python3 scripts/page-kit.py gallery gallery.html`) and look at the component at 390, 900 and 1400px, in light and dark, next to the previous version.
3. Rebuild every page that uses it (section 6), on real run content with every content kind (section 10).
4. Raise the number in `templates/page-kit/VERSION` when the kit's code changed: the checks fail without it, and the number is how every operator's pages follow the change at their next run. Add the new number to `templates/page-kit/upgrades.py`: with None when only styles or script changed, or with a step that rewrites one old view to the new markup when a snippet changed (the kit-upgrade check fails without it). The step changes markup only, never a word.
5. Run section 11 as a checklist and report the result. A change to a validated detail needs the design owner's ok.

A review comment is never fixed where it was seen. Map it first: which component, and does this document already have its rule? If the rule is here, the component broke it: fix the component, and every page gets the fix. If the rule is missing, write it into the component's row in the same change. Then scan every page for the same component and check the rule holds there too.

## 10. Content kinds

Every design is shown with each kind below, filled from a real run, before it is validated. A new kind found in a real run is added here the same day.

| Kind | What a real run brings | How it shows |
|---|---|---|
| Normal item | A signal, claim or change with its source | I1: title, meta line, body, source line, Details if there is a note |
| Long item | Several sentences or a long line of facts | Split into a list or a table, never one long line |
| Many items | A busy story or section (14 signals, 8 competitors) | Latest 8, then K2 Show all; "+N" with a list tooltip |
| Empty section | Nothing to report this time | C6 grey line with the info icon |
| Nothing found | A competitor or source with no new signal | C6, never a block |
| Quiet or unconfirmed competitor | Quiet / Unconfirmed rows | L2 |
| Gap line | Not scanned, stopped early, could not be read, not confirmed, missing | C6 with the alert icon, in grey, never red. Gaps in one block that share their opening word and reason are one line: "Not scanned, no web search this run: Approval workflow, Evidence trail, Pricing." |
| Partial or stopped scan | The search did not finish | F6, in positive wording |
| Missing data field | A field the profile does not store | The column or fact is left out, never filled with a dash |
| Decided block | A decision already taken | C4 above What changed |
| Their own words | A quote, a tagline, a page title | T5 with who said it |

## 11. Validated details

One testable line per validated detail. A change to any line needs the design owner's ok. Before calling a page change done, run this list against the output and report the result.

| Detail | Rule | Validated |
|---|---|---|
| Copy | Icon only (K1), on hover, on every block, works in dark mode. Never a text button | 2026-12-10 |
| Share and download | No share, download or PDF button on our pages: Claude's own ••• menu next to the page name holds Share and Export. Copy link stays in the header | 2026-12-15 |
| Header | Brand left with the radar mark, links to the latest edition; Latest edition, Competitors, Stories after a grey divider; copy link on the right; pages as a second row when narrow | 2026-12-15 |
| Side rail | Section in view in ink with hover grey and a 2px ink bar; the edition rail starts with the three picks | 2026-12-10 |
| Italics | None anywhere | 2026-12-10 |
| Exceptions | The brand keeps its ported size, 16px, and gap; the header menu words are 11px caps; strip letters and counts are 10/11px to fit the cells; on a phone an item is padded 16px by 12px | 2026-12-13 |
| Keyboard | Everything that acts on a click (rail links, sortable headers, header buttons) can be reached with Tab and used with Enter or Space, and shows a visible focus ring | 2026-12-12 |
| Dividers | 1px, one grey, between sections, rows and items of one section, never after the last row, never before a callout-only section | 2026-12-11 |
| Dates | No hours on a page except the run time where needed. Inside an edition, dates read "26 Oct" (the edition carries its week). On profile and story pages, which span years, they read "26 Oct 2026" | 2026-12-11 |
| Threat | Dot plus words, "High threat 5"; Moderate, never Medium | 2026-12-10 |
| Edition row | Dot plus words, never dots alone; a repeated level reads ×2 in g2 | 2026-12-12 |
| Order | Talk or Implement, then threat, then story, in all text; tables keep their column order | 2026-12-11 |
| Icons with words | An icon never sits alone at a line end | 2026-12-11 |
| Bold | Only item titles, labels, competitor names standing alone, Talk and Implement | 2026-12-11 |
| Type scale | Sizes only from the roles in section 2 | 2026-12-10 |
| Greys | Ink for content, g1 secondary, g2 labels, dates, certainty and the ×2 repeat count only; g2 at 4.5:1 | 2026-12-11 |
| Source line | 14px grey, starts with "Read [date]", the only date of the item; a source's own date in its tooltip | 2026-12-11 |
| Item | Every item has a title; title, meta line, body, source line, Details, What's for us, in that order | 2026-12-11 |
| Quote | Their own words only, 2px ink bar, then who said it | 2026-12-11 |
| Surprise sentence | No highlight: quote, What's for us or plain, by its kind (I10) | 2026-12-11 |
| Verdict | Question with "?", what we found, certainty, Details; Our reading in its own column | 2026-12-11 |
| What changed | At most three items since the last scan, then one grey line on the threat | 2026-12-11 |
| Readers never see | Signal history, older claims, the Working record of a profile | 2026-12-11 |
| Competitors table | No Last scan column: said once in the system row | 2026-12-11 |
| Story strip | Before plus the last 6 months, one letter per month, every box with its tooltip | 2026-12-11 |
| Over time | Inside Competitors in a story (L4), never a separate block | 2026-12-11 |
| Authorship | Said once, in the footer, read from the run data; no name, no "Prepared by" | 2026-12-10 |
| Footer | Name and version as plain text; only License and See it on GitHub are links | 2026-12-11 |
| Say each thing once | No line restates a heading, count, date, threat or subtitle | 2026-12-10 |
| Arrows | Sharp, ink, one size, small move on hover | 2026-12-10 |
| Corners | 2 to 3px | 2026-12-10 |
| Links | Every link opens its exact target | 2026-12-10 |
| Table title | A table's title is a caps grey eyebrow, like its column titles, never a bold label (R1) | 2026-12-13 |
| Story icon | Every column title, label or section title listing stories carries the story icon (R2) | 2026-12-13 |
| Competitor name | Standing alone in a cell or row, semibold `.cn` (R3) | 2026-12-13 |
| Threat words | "<Level> threat <n>" everywhere, in the meta order Talk or Implement, threat, then New signal or the story; never bare, never mixed (R4) | 2026-12-13 |
| Grouped signals | Talk or Implement only when all the signals agree, none when mixed (R5) | 2026-12-13 |
| New signal | A Theme Watch row with no earlier edition reads "New signal" | 2026-12-13 |
