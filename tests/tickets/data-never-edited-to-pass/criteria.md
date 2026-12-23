# data-never-edited-to-pass: A run never changes your data to pass its own check

Written by the test writer from the ticket's brief and criteria only, before
the build. On a weekly run that published a competitor profile to a Claude
page, the page check failed a page that drew the profile faithfully, with
"legend lines differ between source and rendered". The line was a reality
check source line that joins two tagged sources with " · " (backtick chips,
markdown links). The page drew the same words (chips as plain words, links
as anchors with the link text, " · " kept). The view was not in the page
kit's sectioned form, so the check's older comparison applied: it compares
every line holding " · " as written, backticks and link addresses
included. The run then edited the operator's profile file (" · " to ". ")
so the check would pass. Reproduced on main with this folder's fixtures:
the faithful page fails with that one line, and the same pair with " · "
changed to ". " in both passes.

Run a test as `python3 -I -B tests/tickets/data-never-edited-to-pass/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network, no browser. Tests read files in
<pr_root> and this folder's fixtures, and write planted page copies to a
temp folder outside <pr_root>, removed after. Every name used is invented
(Groundline world).

Reading chosen (the interface contract the tests are written against):
- **Parity** is run as named: `python3 -I -B
  skills/weekly-digest/digest_check.py parity <profile> --rendered <page>
  --view brandsure`, from <pr_root>; a pass is exit 0 with a PASS line,
  anything else a fail.
- **The fixtures.** `fixtures/profile-brandsure.md` is an invented
  old-form profile (frontmatter as in docs/examples/groundline-profiles)
  whose Reality check holds the line
  `` `Independent` `✅ Confirmed` as bounded absence, [help centre category list](https://brandsure.example/help) checked September 9, 2026 · `Self-declared` `✅ Confirmed` [Annual index](https://brandsure.example/index) ``.
  `fixtures/profile-page.html` is a Claude page with a home view and a
  view `data-view="brandsure"` with no `<section class="sec">`: a header
  drawing the fields, then the body as plain headings and paragraphs. It
  draws the line as the same words: chips as plain words, links as
  anchors with their link text, " · " kept. The pair without that line
  passes on main.
- **C1** reads "the 15 Dec case" as that pair: the faithful page passes,
  and so does a copy whose chips are `<code>` elements (the same words).
  A read-layer markdown form was not added: it is not the reported case.
- **C2 and failing first.** Failing a changed page already holds on main,
  since the check fails the faithful page too. As in
  parity-grouped-links test_C2, the test first asserts the faithful page
  passes, then that each plant on the drawn line fails: a word changed
  ("bounded" drawn "partial"), a word dropped ("bounded"), a word added
  ("checked twice"), and a chip's word changed (the second "✅ Confirmed"
  drawn "✅ Reported", the marks unchanged). The profile is never changed.
  So a build that stops comparing such lines in the older comparison
  fails C2: the line must still be compared, word for word.
- **C3, the skills' text.** Read over skills/weekly-digest/SKILL.md,
  skills/monthly-reality-check/SKILL.md and rules/operating-rules.md. In
  each file, some parity paragraph must state two rules. A parity paragraph
  is a paragraph that mentions "parity" (today: the publishing step 4 of
  each skill, "A FAIL is fixed on that read layer", and the operating
  rules' profile publication paragraph), with any indented lines or
  sub-bullets under it; fenced code is left out. Case-insensitive,
  markdown emphasis and backticks ignored; sentences split at ". ", "! ",
  "? " or a line end. Exact wording is free; the concepts are required:
  - **A. Never edit the data to pass:** one sentence holding a negation
    (never, not, no), an edit word (edit, change, rewrite, alter, modify,
    touch, any form), the data (data, source, source file, profile file,
    stored file) and a pass (pass, clear, satisfy, any form). Example:
    "A FAIL is fixed on the page or in the check, never by editing the
    operator's data: the source file is not changed to make a check pass."
  - **B. A faithful page that still fails:** a run of at most three
    consecutive sentences, the first holding "faithful" or "faithfully",
    that together hold fail (any form), keep (keep, keeps, kept), the data
    (data, source, source file, profile file), publish (any form), "run
    record" and "line". Example: "When the page draws the source
    faithfully and the check still fails, keep the data as it is, publish,
    and record the failing check line in the run record."

- C1: A competitor profile whose reality check source line joins two tagged sources with a middle dot passes the page check when its page draws it faithfully (the 15 Dec run's case, invented here).
- C2: The check still fails a page that changes, drops or adds words in such a line.
- C3: The skills say a failed page check is fixed on the page or in the check, never by editing the operator's data. When the page is faithful and the check still fails, the run keeps the data, publishes, and records the failing line in the run record.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | The fixture profile's line is two tagged sources joined by " · "; the pair without the line passes; parity passes on the faithful page, and on a copy with the chips drawn as `<code>`. |
| C2 | test_C2.py | Parity passes on the faithful page; it fails on four copies whose drawn line has a word changed, a word dropped, a word added, or a chip's word changed. |
| C3 | test_C3.py | In each of the three files, a parity paragraph holds rule A (never edit the data to pass) and rule B (faithful page that still fails: keep the data, publish, failing line in the run record). |
