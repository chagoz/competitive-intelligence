# copy-icon-every-block: every content block carries the copy icon (K1), navigation rows never do

Written by the test writer from the ticket's brief and criteria only, before
the build. Rewritten after the first build (PR #136 at dd2dfb5) on the lane
owner's change of approach: the stored markup does not change, and
templates/page-kit/kit.js adds the copy control when the page opens.
The rule is docs/design-system.md K1: "Copy icon. Every block.
The edition's copy icon, top right of the block, 16px grey, on hover and
focus. Never a text button." An audit of real pages found blocks without
it: Follow-up tracker rows, next week watch list rows, ledes, facts rows
(L6, `dl.facts`) and rows of content tables. Run a test as
`python3 -I -B tests/tickets/copy-icon-every-block/test_Cn.py <pr_root>`
(exit 0 pass, 1 fail). harness.py is shared code, not a test. Standard
library only, no network, no browser. The tests only read files in
<pr_root>. Fixtures are this folder's own copies (`fixtures/`), never
<pr_root>'s, so a build cannot change what they judge; every name in them
is invented (Groundline world).

Reading chosen (the interface contract the tests are written against):
- **Why at open (the lane owner's approach).** A run only inserts the new
  edition; a page already published keeps its old styles and script
  (operating-rules section 11). A control stored in a new edition's markup
  would show unstyled and misplaced on such a page. So the stored markup
  stays as it is, and kit.js adds the control when the page opens, with
  the same element, class, icon and aria-label as the I1 control; the
  page's styles place it. On a page with an older kit.js nothing is added,
  so nothing shows broken. A block that already holds a stored `.cp` (items,
  callouts) keeps it and gets no twin.
- **Where it is read.** The five example pages `docs/examples/*-page.html`
  (built from the kit by `scripts/page-kit.py`, so the kit's styles and
  kit.js live inside each page), `templates/page-kit/kit.js`,
  `templates/page-kit/snippets.html` (one `<section data-component="ID">`
  per component) and the K1 row of the Controls table in
  `docs/design-system.md`. No browser.
- **kit.js, read statically**, the approach of stored-content-checks
  test_C8 (harness.Step; its reader is adapted here, not imported): kit.js
  is split into top-level statements, with strings, regular expressions and
  comments read as such. Code runs at open when it is not inside an
  addEventListener callback for an event other than DOMContentLoaded, load,
  pageshow or readystatechange; a top-level function runs at open when open
  code calls it. **The open-time step** is one top-level statement that runs
  at open and, outside event callbacks, holds the control's markup (class
  `cp` and `#i-copy`, as a string or built with createElement and a class)
  and inserts it (append, appendChild, prepend, insertAdjacentHTML,
  insertAdjacentElement, insertBefore, before, after, innerHTML +=).
  Strings of top-level constants the step names count as its own.
- **Where the step puts the control.** Its targets are the selectors it
  passes to querySelectorAll or querySelector (or holds in a variable),
  other than one ending in `.cp`; a selector ending in `.cp` is its
  duplicate guard. `:not(...)`, `:first-child`, `:last-child` and
  `:only-child` are read; other pseudo classes ignored. Its closest(...)
  and matches(...) tests are guards: one inside `if(...)` followed by
  return or continue, or under a `!`, skips what it matches (closest: the
  element or an ancestor); any other must match. The tests place a control
  in each element the step selects on the parsed page.
- **The copy control** is the element I1's snippet uses:
  `<button class="cp" aria-label="Copy"><svg><use href="#i-copy"></use></svg></button>`,
  with the aria-label of the I1 snippet's control and no visible text.
- **Which block a control copies** is read from kit.js's copy handler (the
  addEventListener call whose callback finds the control with
  `closest('.cp')`): the nearest ancestor that a `closest('...')` selector
  of the handler matches; when none matches and the handler reads
  `parentElement`, the control's parent element. A control in a table cell
  copies the row only if the handler names `tr`. **A facts row** is one dt
  and the dd that follow it, stored directly in `dl.facts` (the locked
  test page-block-forms test_C5 reads the Theme Watch dt there): the
  control in its dt or dd copies the label and the value when the handler
  reads the sibling (previousElementSibling or nextElementSibling) and
  names dt, dd or facts, or when the handler's block holds that dt and its
  dd and no other dt.
- **Content blocks of the kinds this ticket adds** (harness.content_blocks,
  tooltips `.pop` left out): follow-up rows `.fr` (I6), watch list rows
  `.wr` (I7), ledes `.lede0` (T2) of every view without `data-default`,
  facts rows of `dl.facts` (L6), and body rows (rows holding a td) of a
  content table: a `table.tb` that is neither `.hub` nor `.sty` (on the
  example pages: L2 `.cmp`, L4 `.cis2`, L5 `.clm`). Items (I1 and the items
  built from it) and callouts (`.cpb`, C1 to C4) keep their stored control.
- **"Block" excludes navigation rows (an interpretation of K1, to confirm
  with the owner).** A row that is a whole-row link is navigation, not a
  content block, so a hover never offers to copy a link row: the H2
  edition rows of the home (`a.er` in `.eds`, built by kit.js), the
  competitors hub rows (`table.tb.hub`, L1) and the stories table rows
  (`table.tb.sty`, L3; kit.js opens any `.sty` row as a whole). The lede of
  a view with `data-default` (home and hub views) opens a navigation page;
  it is neither required nor forbidden to get the icon.
- **On hover and focus** is read from the page's own styles: a rule whose
  selector holds `.cp`, whose part before `:hover` (and before
  `:focus-within` or `:focus`) matches the block or the element holding the
  control (for a facts row, a part naming `.facts` also counts), setting
  opacity 1 (or visibility visible, or a display).
- **"Never a text button"**: no `<button>`, element with `role="button"`
  or element with `data-act` shows the word "Copy" as visible text
  (tooltips and menus `.pop` left out: the header's Copy link label and the
  share menu's "Copy the page text" row are not K1 controls). The K1
  snippet in snippets.html must show the control itself (today
  `span.cpdemo`, no aria-label); a sheet-only class such as `cpdemo` may
  stay beside `cp`.
- **Snippets.** The I6, I7, T2, L6, L2, L4 and L5 snippets need not carry
  the control; the tests neither ask for it nor forbid it. A note for the
  build, not a test: a run copies its markup from the snippets, so a
  stored `.cp` there would come back in new editions (problem 1 above).
- **Where the rule is written**: the K1 row of the Controls table in
  docs/design-system.md, by component id or name (an id as a whole word,
  or the name in any case).
- **Self-checks.** test_C1 passes `fixtures/open-page.html` (stored markup
  unchanged, dt directly in `dl.facts`) with `fixtures/open-kit.js.txt` (an
  invented open-time step), fails it with `fixtures/main-kit.js.txt`
  (main's handler, no step) and fails `fixtures/built-page.html` (controls
  stored in the markup). test_C2 passes the open fixture and fails it with
  the step's `.hub,.sty` exclusion taken out.
- **A note for the build, not a test.** `scripts/check-pages.py` (R3)
  reads a watch list row's first child as the competitor name. It reads
  the stored page, so a control added at open does not reach it.

- C1: templates/page-kit/kit.js has an open-time step that adds I1's copy control (same element, class, icon and aria-label, skipping an element that already holds a .cp) to every content block of the kinds above (follow-up rows, watch list rows, ledes outside home and hub views, each facts row as its dt and dd pair, body rows of content tables) on the five example pages, one per block; its copy handler copies that block's text (a facts row: its label and value); the page's styles show it on hover and focus. The example pages store no .cp on those blocks and carry kit.js with that step.
- C2: Navigation rows (the home's H2 edition rows, the competitors hub rows, the stories table rows .sty: whole-row links) get no copy control: the kit.js step excludes them on every example page and in the H2, L1 and L3 snippets, none is stored, kit.js's H2 builder writes none, and the K1 row says so.
- C3: No button anywhere shows the visible text "Copy" (K1: never a text button), and every copy control, the K1 snippet's and the ones kit.js adds included, is a button with the copy icon and an aria-label.
- C4: docs/design-system.md K1 names the block kinds that carry the copy icon (I1, C1, I6, I7, T2, L6, L2, L4, L5) and says the page's script adds the control when the page opens; the I1 and C1 snippets keep their stored control.
- C5: Facts rows (L6) keep their stored form and get the copy control when the page opens: the locked test tests/tickets/page-block-forms/test_C5.py still passes on the build, every dt of a dl.facts on the five example pages sits directly in it, no facts row stores a .cp, and kit.js's open-time step adds one control to each facts row that copies its label and value.

| Criterion | Test | On main (e2b23cf) | On the first build (dd2dfb5, stored approach) |
|---|---|---|---|
| C1 | test_C1.py | FAIL: kit.js has no open-time step adding the control | FAIL: no open-time step; 76 blocks hold a stored .cp (digest 7, flash 1, monthly 7, profiles 55, stories 6) |
| C2 | test_C2.py | FAIL: no open-time step to read; the K1 row does not exclude navigation rows | FAIL: no open-time step to read (no control stored in a navigation row) |
| C3 | test_C3.py | FAIL: the K1 snippet holds no copy control (`span.cpdemo`) | PASS |
| C4 | test_C4.py | FAIL: the K1 row names none of the kinds and does not say the script adds it at open | FAIL: the K1 row does not say the page's script adds the control when the page opens |
| C5 | test_C5.py | FAIL: the locked page-block-forms test_C5 passes, but kit.js has no open-time step giving facts rows the control | FAIL: page-block-forms test_C5 finds no Theme Watch facts row (dt wrapped in a div); no open-time step |
