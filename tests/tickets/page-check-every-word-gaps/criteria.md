# page-check-every-word-gaps: The page check reads the words page-check-every-word left out

Written by the test writer before the build. The page check is parity mode
of the run's check,
`python3 skills/weekly-digest/digest_check.py parity <stored source> --rendered <page> --view <view key>`.
After page-check-every-word was built, a gap finder showed four page
changes the built check still passed: words in an edition's footer run
data, in the back link or a Copy button, in a form field, and in a cut-off
story name's popup. The fix must make each of these fail, while the kit's
own forms still pass. The builder may change the check, the pages, or
both; the tests judge outcomes only.

Run a test as
`python3 -I -B tests/tickets/page-check-every-word-gaps/test_Cn.py <pr_root>`
(exit 0 pass, 1 fail). harness.py is shared code, not a test. Standard
library only, no network, no browser. Every test reads its pages and
stored sources from `fixtures/` beside the tests (this folder's own copies
of the example pages and profiles, invented Groundline data), so a build
cannot change what they judge; they write planted copies to a temp folder
outside <pr_root> and remove it.

Reading chosen (the assumptions the tests make):
- **The check** is run as the brief names it, from <pr_root>, with `-I -B`.
  A pass is exit 0 with a PASS line; anything else is a fail. "Fails the
  page check" means that run is not a pass.
- **Pages and views planted on.** The digest page's edition view
  `week-2026-11-30` (stored: the sample weekly digest), the flash page's
  view `flash-2026-12-09-who-checks-claims-before-a-designer-publishes`
  (stored: the sample flash report), the monthly page's view
  `month-2026-11` (stored: the sample monthly review), and the profiles
  page's views `inkhaus`, `sorrel`, `brandsure` and `claimwise` (stored:
  their profiles). Fixture names: `digest-page.html` and
  `weekly-digest.md`, `flash-page.html` and `flash-report.md`,
  `monthly-page.html` and `monthly-review.md`, `profiles-page.html` with
  `profile-inkhaus.md`, `profile-sorrel.md`, `profile-brandsure.md` and
  `profile-claimwise.md`. Brandsure and Claimwise are the two profile
  views whose point carries a story name.
- **A planted change** is an exact text replacement inside the element
  carrying `data-view="<key>"` of a copy of the page; nothing else changes.
  The unmodified copy of each pair must pass first. A test that cannot find
  the text it plants fails.
- **A faithful variant** is a planted change in a form the page kit itself
  writes. Where the kit has one for a planted part, the test also plants it
  and requires it to pass.
- **Footer run data (C1).** The page script fills an edition's empty
  `footer[data-foot]` with "By " and the view's `data-by`, and "Made with
  Competitive Intelligence " and its `data-version`. The kit's `data-by`
  wordings are "a run with the operator" and "a scheduled run"; its
  version form is `v` followed by digits and dots. The test reads the
  version from the fixture and never names it, so a version bump does not
  change what it judges; a later version (v2.25.0, v3.0.12) must pass.
- **Back link and Copy button (C2).** The back link (`a.back`, F5) names
  the parent: "All editions" on an edition, "Competitors" on a profile.
  A Copy button (`button.cp`) holds only its icon, named by
  aria-label="Copy": any text in it, even "Copy", is a word the kit does
  not show.
- **Form fields (C3).** The kit draws no form field inside an edition or
  profile view (the search box is on the profiles home view, which parity
  does not read), so C3 has no faithful variant. A textarea and an
  option's own text already fail; C3 plants an input value, an input
  placeholder, an input button value and an option label, and keeps one
  option-text case so it keeps failing.
- **Story name popup (C4).** The kit writes `data-full` as the `.sn`
  element's own text; the unmodified views, checked as baselines, are its
  faithful form.

- C1: Words planted in an edition view's run data fail the page check, on the digest, flash and monthly views: a `data-by` other than the kit's "a run with the operator" or "a scheduled run", or a `data-version` holding more than `v` and its version digits, which the page script prints in the footer; the kit's own wordings, with any version number, still pass.
- C2: Words in the back link or in a Copy button other than the kit's fail the page check, on the digest, flash and monthly views and two profile views: a back link that says more or other than its parent's name ("All editions", "Competitors"), or a Copy button that shows any text; the kit's wording with spaces around it still passes.
- C3: A form field inside a view fails the page check, on the digest, flash and monthly views and two profile views: an input's value or placeholder, or a select's option label, shown as words the stored source does not hold as text.
- C4: A cut-off story name whose popup (`.sn` `data-full`) differs from the name it stands for fails the page check, on two profile views: added words, other words, a changed word or a shorter name.

## Tests

| Criterion | Test | Result on main | Why |
|---|---|---|---|
| C1 | test_C1.py | fail | Every planted data-by and data-version passes parity; the faithful variants (7 to 9) pass. |
| C2 | test_C2.py | fail | Every planted back link and Copy button passes parity; the faithful variants (7, 8) pass. |
| C3 | test_C3.py | fail | Input value, placeholder, button value and option label pass parity; option text (case 4) already fails today. |
| C4 | test_C4.py | fail | Every planted data-full passes parity. |
