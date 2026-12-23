# output-page-run-data: The Claude output page reads its date, author and version from the run

Written by the test writer from the ticket's brief and criteria only, before
the build. The problem: the adapter note and operating-rules §11 describe an
output page (a hub with a stamp line, `<div id="editions">`, edition
sections with data-date, data-label, data-by, data-version, and an add step
of two replacements) that no longer matches the validated example page from
the design system, which has a static home and footer. A run following the
adapter cannot produce the validated page, and the footer's facts are typed
in, not read from the run. Run a test as
`python3 -I -B tests/tickets/output-page-run-data/test_Cn.py <pr_root>`
(exit 0 pass, 1 fail). harness.py is shared code, not a test. Standard
library only (html.parser and re), no network, no browser: the tests read
files in <pr_root> and write nothing.

Reading chosen (the assumptions the tests make):
- **The adapter note** is the paragraph of `templates/read-layer-adapters.md`
  that opens with a bold label holding "Claude Artifact" and "output page",
  with its table and bullets, up to the next paragraph opening with a bold
  label or the next heading.
- **The §11 block** is the paragraph of `rules/operating-rules.md` that opens
  with a bold label holding "Adding an edition" and "Claude", with its steps,
  correction paragraph and message, up to the next paragraph opening with a
  bold label or the next heading.
- **The example page** is `docs/examples/groundline-digest-page.html`. A view
  is an element carrying `data-view`, `data-kind` or the class `view`. The
  home is the view with `data-default`, or whose `data-view` or id is home,
  hub or v-hub. Edition views are the other views, outermost only.
- **The stored digest's title** is the `# ` line of
  `docs/examples/groundline-weekly-digest.md` holding "Competitive
  Intelligence Digest" (the file's first `# ` line, "Sample weekly digest",
  is the sample's own heading, not the digest's).
- **Hooks a run is told to use** are the ids, class tokens, `data-`
  attribute names and CSS selectors written in code spans of the adapter
  note and the §11 block. Prose without code spans is not read for hooks.
- Fixed names are strict: data-published, data-by, data-version, data-kind,
  the kind words weekly, flash and monthly, the two author wordings, "Other
  competitors" (exact case). Wording around them is matched loosely.

- C1: The adapter's Claude Artifact output page note and operating-rules §11 describe the structure the example page really has: every element id, class or data attribute they tell a run to find, insert at or fill exists in docs/examples/groundline-digest-page.html, and the insertion point for a new edition exists exactly once.
- C2: Each edition view on the example page carries its run data as attributes: the publish date (an ISO date, attribute named data-published), who published (data-by, worded "a run with the operator" or "a scheduled run", in any case), the plugin version (data-version, equal to "v" plus the version in .claude-plugin/plugin.json) and the kind of edition (weekly, flash or monthly, attribute data-kind).
- C3: The home (latest edition card and the list of earlier editions) and the footer's author, version and date are not typed into the page: the example page's stored HTML holds no fixed "By a run with the operator", "By a scheduled run" or version text outside the edition views' attributes, and the page's script (which comes from templates/page-kit/kit.js) reads data-published, data-by and data-version.
- C4: There is no hub stamp line anywhere: no `id="stamp"` and no "Last edition added on" in the adapter, operating-rules, the page kit or the example page.
- C5: One Claude output page holds every kind of edition: the adapter says weekly digests, flash reports and monthly reviews share one page and one index, and no longer says each output has a page of its own; operating-rules §11 adds every kind to that page.
- C6: Adding an edition to an existing Claude page is one exact insertion and touches nothing else: operating-rules §11 describes one replacement (not two), and no step edits the home list, the card or the footer.
- C7: The adapter's Claude Artifact rows describe sharing as the page has it: download and copy link as header icons, and a share menu with send by email, post to Slack and copy the page text; no "Copy profile" button inside profile content and no "Copy link under its title" button inside an edition.
- C8: The example page shows the stored example digest as it is now: its edition title equals the `# ` title of docs/examples/groundline-weekly-digest.md, and the page text contains "Other competitors", every opportunity kind line of the stored digest (Sales point, Content angle, Product signal as present), and the stored gap and Quiet/Unconfirmed rows' words.
- C9: A live run on the real test dataset publishes a new edition to an existing Claude page with one insertion, and the home and footer show it. [kit]

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | Every id, class token and `data-` attribute named in code in the adapter note or the §11 block exists on the example page (an id with a `[placeholder]` matches when some id fits it; file names and paths are skipped; a `#week-`, `#flash-` or `#month-` key is an address). At least one hook is named. Of the code spans holding markup in the sentences that say where the new edition goes ("insert", or add/put/place with after/before), at least one with no placeholder is found exactly once on the page: a start tag as an element with that tag and those attribute values, anything else (an HTML comment) by its literal text. |
| C2 | test_C2.py | The page has at least one edition view, and each carries `data-published` (YYYY-MM-DD, a time after it allowed), `data-by` ("a run with the operator" or "a scheduled run", any case), `data-version` (exactly "v" plus the plugin.json version) and `data-kind` (weekly, flash or monthly, any case). |
| C3 | test_C3.py | Outside the edition views' own attributes, no text or attribute value holds "By a run with the operator" or "By a scheduled run" (any case) or a version (`v?N.N.N`; script, style, comments and SVG geometry not read). No `<footer>` holds a date in its stored text (ISO, or day and month). A home view exists and its stored text does not hold the stored digest's title, so the card and the list are built when the page opens. The page's script and `templates/page-kit/kit.js` each read data-published, data-by and data-version (the attribute name or `dataset.published`, `dataset.by`, `dataset.version`). |
| C4 | test_C4.py | No `id="stamp"` (any quotes or none) and no "Last edition added on" (any case) in the adapter, operating-rules, any text file under `templates/page-kit/`, or the example page. |
| C5 | test_C5.py | The adapter has a paragraph or line naming weekly, flash and monthly and one/same/single/shared page, a paragraph or line (or the Claude Artifact row of Index per output) tying the index to all three kinds or every kind or edition without "each output" or "per output", and none of "page per output", "each have one page", "each output has one/a/its own page", "a page of its own", "own page", "each output's page". The §11 block names weekly, flash and monthly, says one page, and has none of those phrases. |
| C6 | test_C6.py | The §11 block says one (or a single) insertion or replacement, says "nothing else", and holds no sentence that replaces, edits, updates, rewrites, retypes, changes or puts back the stamp, home, list, card or footer without a negation. Neither the §11 block nor the adapter says two replacements, places, edits, changes or insertions. |
| C7 | test_C7.py | A Claude line or paragraph of the adapter names the header with download and copy link; one names a share menu with email, Slack and page text. No sentence places Copy profile in the view as a button (opens with, button, under its title, top of, in the profile) without naming the menu. No sentence puts Copy link under an edition's title or says an edition holds a Copy link. |
| C8 | test_C8.py | An element inside an edition view has the stored digest's title as its whole text. The edition views' text holds "Other competitors" (exact case), each opportunity kind line of the stored Opportunities section (any case), and every word of each Quiet or Unconfirmed row under Other competitors and each gap line of the stored digest (any case; a month matches by its first three letters, so "Sep" shows "September"). |
| C9 | none, [kit] | Needs a live run on the real test dataset; left to the test kit. |

**C7 changed on 15 Dec 2026 by the header-claude-menu ticket.** The page
header no longer carries a download icon or a share menu (send by email,
post to Slack, copy the page text): Share and Export are Claude's own •••
menu next to the page name. test_C7.py now asks for a Claude line or
paragraph naming the header with copy link, and one naming Claude's •••
menu with Share and Export, in place of the two old assertions (header with
download and copy link; share menu with email, Slack and page text). The
Copy profile and Copy link under a title checks are unchanged.
