# parity-grouped-links: Parity checks one profile link per name in a grouped Other competitors row

Written by the test writer from the ticket's brief and criteria only, before
the build. In a weekly digest, Unconfirmed direct competitors that share a
reason are one row under Other competitors, each name a semibold link to its
own profile (`<a class="cn" href="...#<profile-id>">Name</a>`), separated by
", ". The page check must read those links, not only the row's words.

Run a test as `python3 -I -B tests/tickets/parity-grouped-links/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network, no browser. Tests read files in
<pr_root> and write planted page copies to a temp folder outside <pr_root>,
removed after. Every name used is invented (Groundline world).

Reading chosen (the interface contract the tests are written against):
- **Parity** is run as named: `python3 -I -B
  skills/weekly-digest/digest_check.py parity
  docs/examples/groundline-weekly-digest.md --rendered <page> --view <key>`;
  a pass is exit 0 with a PASS line, anything else a fail.
- **The grouped row** is the first row of the `table.tb.cmp` after the
  "Other competitors" eyebrow in the weekly view of
  docs/examples/groundline-digest-page.html whose first cell holds two or
  more `a.cn` links (today "Fernwood Advisory, Shopform · Unconfirmed").
  Plants change only that cell; the stored digest is not changed.
- **A profile id** is the name lowercased, each run of other characters one
  hyphen (as the page check already uses).
- On main the check already fails a name whose anchor is not the slug of its
  own link text (plant b), so the gaps the build closes are a link that
  wraps several names with an anchor matching that joined text (plant a), and
  a name drawn with no link (plant c and C2's control). Plant b stays in C1
  so the build cannot lose it.
- **C2 and failing first.** docs/checks.md asks every new test to fail
  before the build, and C2 has no `[kit]` part. Parity passing on the
  unmodified example already holds on main, so test_C2 reads the criterion
  as "the example passes the page check that reads the profile links": it
  asserts the pass, and a control (the example with every grouped name drawn
  as plain text) that the check must fail. The control is not one of C1's
  plants.

- C1: On a Claude page, the page check fails a grouped Other competitors row where a name has no profile link of its own or links to another competitor's profile.
- C2: The example weekly page passes.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | Parity passes on an unmodified copy of the weekly page, and fails on three copies with only the grouped row's name cell changed: (a) one `a.cn` wrapping "Fernwood Advisory, Shopform", anchored `#fernwood-advisory-shopform`; (b) Shopform's href pointing to `#fernwood-advisory`; (c) Shopform drawn with no link. |
| C2 | test_C2.py | Parity passes on an unmodified copy of the example weekly page; the same page with every name in the grouped row drawn as plain text (no link) fails. |
