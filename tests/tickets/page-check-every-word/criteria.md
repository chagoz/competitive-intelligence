# page-check-every-word: The page check reads every word a reader can see

Written by the test writer from the ticket's brief and criteria only, before
the build. The page check is parity mode of the run's check,
`python3 skills/weekly-digest/digest_check.py parity <stored source> --rendered <page> --view <view key>`.
A review found parts of a Claude page it never reads: tooltip words, the
page title, date line and covers line, the key, the side rail, text hidden
with the hidden attribute, display:none or an HTML comment, and source Read
dates. The fix must make a page whose words differ from what the run stored
fail, while every example page still passes. The builder may change the
check, the pages, or both; the tests judge outcomes only.

Run a test as
`python3 -I -B tests/tickets/page-check-every-word/test_Cn.py <pr_root>`
(exit 0 pass, 1 fail). harness.py is shared code, not a test. Standard
library only, no network, no browser. C1 to C4 read their pages and stored
sources from `fixtures/` beside the tests (this folder's own copies of the
example pages, invented Groundline data), so a build cannot change what
they judge; they write planted copies to a temp folder outside <pr_root>
and remove it. C5 reads the example pages in <pr_root>.

Reading chosen (the assumptions the tests make):
- **The check** is run as the brief names it, from <pr_root>, with `-I -B`.
  A pass is exit 0 with a PASS line; anything else is a fail. "Fails the
  page check" means that run is not a pass.
- **Pages and views planted on.** The digest page's edition view
  `week-2026-11-30` (stored: the sample weekly digest), the flash page's
  view `flash-2026-12-09-who-checks-claims-before-a-designer-publishes`
  (stored: the sample flash report), the monthly page's view
  `month-2026-11` (stored: the sample monthly review), and the profiles
  page's views `inkhaus` and `sorrel` (stored: their profiles). Fixture
  names: `digest-page.html` and `weekly-digest.md`, `flash-page.html` and
  `flash-report.md`, `monthly-page.html` and `monthly-review.md`,
  `profiles-page.html` with `profile-inkhaus.md` and `profile-sorrel.md`.
- **A planted change** is an exact text replacement inside the element
  carrying `data-view="<key>"` of a copy of the page; nothing else changes.
  The unmodified copy of each pair must pass first. A test that cannot find
  the text it plants fails.
- **A tooltip** is an element of class `pop` (inside a `.tip`): words shown
  on hover or focus. Two kinds: a source tooltip, which carries stored
  content (a source's Dated or Seen date, the names a story was told by);
  and a word tooltip, which explains a kit word (Confirmed, Reported,
  Inferred, Our reading). A source tooltip must say what the run stored; a
  word tooltip must hold the one definition the page kit gives that word.
  Any other words, or an added sentence, fail.
- **The title** is the view's title, `p.t52` at its top: the stored level 1
  heading on an edition, the stored Name on a profile. The browser tab
  title sits outside the view and is not planted.
- **The date line** is the eyebrow just above the title on an edition (such
  as "Monday 30 Nov / W49"): it must name the run's date, the date the view
  carries as `data-published`. On a profile the date line is its "Last
  scan" line, which must name the stored Last updated date.
- **The covers line** is `p.sys` on an edition ("Covers 23 Nov to 29 Nov",
  "Blind spot after 29 Nov"): it must name the covered window the stored
  edition states.
- **The key** is `.key` in the rail: the kit's one wording of Implement and
  Talk ("Implement: they shipped it", "Talk: they said it"), which must
  agree with the stored legend.
- **The rail** is `.rail` (a div on an edition, an `<aside>` on a profile).
  It holds the stored lead pick titles and one link per section of the
  view, each naming that section as its eyebrow or stored heading does (a
  shorter start of a long monthly learning title is allowed, as the example
  draws it). A renamed link or a link for no section fails.
- **Header and rail are page chrome**, so "fails" for C2 means: the planted
  chrome says something other than what the run stored (or, for the date
  line, than the run date the view carries), every content section is left
  unchanged, and the check must still not pass.
- **Hidden text** is text a reader cannot see on the open view: inside an
  element with the `hidden` attribute, an element styled `display:none` or
  `display: none`, or an HTML comment. The view element carries `hidden`
  until the page script opens it, so a view's own attribute does not count.
  A collapsed `<details>` is not hidden. Each planted sentence has only one
  copy on the view, so hiding it leaves no visible copy.
- **A Read date** is the "Read <date>" part of a source line (`.src`). On a
  profile it must be that point's stored `- Read:` date. An edition stores
  no Read part, so each Read date on an edition must be its run date
  (`data-published`).
- **Not tested, on purpose:** asides, footers and svg text inside a section
  are named in the brief but by no criterion; no test plants them. The
  stories page has no stored source, so parity does not apply to it.
- **C5's precondition.** docs/checks.md asks every test of a new ticket to
  fail before the build. The example pages already pass today, so test_C5
  also requires two planted pages from C1 and C3 to fail; it fails on main
  for that reason only and guards the example pages after the build.
- **C6 is `[kit]`.** The saved test runs hold real data kept outside the
  repository; no file of them enters it, so no test here reads them.

- C1: A change to any tooltip's words fails the page check, on the digest edition view, the flash and monthly views and a profile view: a source tooltip (Dated or Seen date, a story tooltip's names) or a word tooltip (Confirmed, Reported, Inferred, Our reading) whose words differ, or that gains a sentence.
- C2: A change to the title, date line, covers line, key or rail fails the page check, on the digest edition view, the flash and monthly views and a profile view, with every content section left unchanged.
- C3: Stored text that is hidden (hidden attribute or display:none) or commented out on the page fails the page check, whether a sentence, a paragraph, an item or a section, on the digest edition view, the flash and monthly views and a profile view.
- C4: A changed Read date fails the page check: on a profile one that differs from the point's stored Read date, on an edition one that differs from the run's date, on the digest edition view, the flash and monthly views and two profile views.
- C5: Every example page still passes the page check: the digest, flash and monthly edition views and every profile view, each against its stored source in docs/examples, once the stricter check is built.
- C6: The saved test runs of the real dataset still pass the page check. [kit]

## Tests

| Criterion | Test | Result on main | Why |
|---|---|---|---|
| C1 | test_C1.py | fail | Word tooltips (cases 3, 4, 6, 9, 12, 13) pass parity; source date and story name tooltips (1, 2, 5, 7, 8, 10, 11) already fail today. |
| C2 | test_C2.py | fail | Title, date line, covers line, key and rail changes pass parity; the profile Last scan change (20) already fails today. |
| C3 | test_C3.py | fail | Every hidden or commented sentence, item and section passes parity. |
| C4 | test_C4.py | fail | Every changed Read date passes parity. |
| C5 | test_C5.py | fail | The example pages pass; the precondition does not. |
| C6 | none, [kit] | | Needs the saved runs outside the repository. |
