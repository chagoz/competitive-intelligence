# page-design-system: Every page the system publishes uses our design system

Written by the test writer from the ticket's brief and criteria only, before
the build. The style is settled in a design system and validated mock-ups;
the build turns it into the shared style the plugin writes from and moves the
design doc into docs/. Run a test as
`python3 -I -B tests/tickets/page-design-system/test_Cn.py <pr_root>` (exit 0
pass, 1 fail). harness.py is shared code, not a test. Standard library only,
no network, no browser: the tests read files in <pr_root> and write nothing.

Reading chosen (the assumptions the tests make):
- **The shared style** lives in one place in the repo: every `.css` file named
  on a line of `templates/read-layer-adapters.md` that mentions "Claude" (the
  Claude page rows and paragraphs), either as the path of a `.css` file or as
  the path of a folder holding `.css` files (searched recursively). Files
  under `docs/examples/` never count as the shared style.
- **The pages** are the example pages committed under `docs/`: every `.html`
  file under `docs/`, except files inside the shared style's folder. At least
  one of each kind is required, found by file name: a digest or edition page
  ("digest", "edition", "weekly", "flash" or "monthly"), a profiles page
  ("profile") and a stories page ("stor"). A build script alone is not read:
  the built examples must be committed.
- **Shared, not copied:** a page embeds a shared `.css` file unchanged in its
  `<style>` (compared after dropping comments and whitespace, so minified
  copies count) or links it with `<link rel="stylesheet">`. Pages stay
  self-contained, as `templates/read-layer-adapters.md` requires.
- **The footer** may be typed into the page or filled when the page opens.
  Filled at open means a `<footer>` marked to be filled (a `data-foot`
  attribute, or no stored text) whose page script, and
  `templates/page-kit/kit.js` too, writes it: names the footer, sets an
  href, reads `data-version` and holds the LICENSE link and the repo link
  as literals. The version shown then comes from the page's `data-version`
  attributes. Either way the license and GitHub links are required.
- **The version** shown (typed in, or in every `data-version` on a page
  filled at open) must be a released version: the one in
  `.claude-plugin/plugin.json` or a release listed in `CHANGELOG.md` (a
  line opening with the version in backticks). An example page made at an
  earlier release still passes after a plain version bump; a footer with
  no version, a made-up version or one later than the current release
  fails. Whether a stored example should be rebuilt at the current version
  is a matter for the ticket that owns that page, not for this check.

- C1: A new weekly run on the real test dataset produces the hub and edition in the new style. [kit]
- C2: Profiles and story pages use the same shared style, nothing copied per page.
- C3: Every page has the footer with the plugin version, the license and the GitHub link, typed into the page or filled by the page's script when it opens.
- C4: Phone, dark mode and no italic hold on every page.
- C5: The design system lives in docs/ and the README points to it.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | none, [kit] | Needs a real run on private data; left to the test kit. |
| C2 | test_C2.py | A shared style is found from templates/read-layer-adapters.md (Claude lines) and is not empty. docs/ holds a digest or edition, a profiles and a stories page. Every page embeds unchanged or links at least one shared `.css` file, one such file is used by every page, and what is left of the page's own CSS (its `<style>` minus the embedded shared files, plus any linked non-shared `.css`) is at most 800 characters normalised. |
| C3 | test_C3.py | Every page (all three kinds required) has a `<footer>` and, item by item, either the footer's stored content or the fill at open provides: a released version (plugin.json or a CHANGELOG.md release, with or without v), an `<a href>` ending in LICENSE (or LICENSE.md, LICENSE.txt) and an `<a href>` to https://github.com/chagoz/competitive-intelligence (that repo exactly). Fill at open counts only when a footer carries `data-foot` or has no stored text, and both the page's script and `templates/page-kit/kit.js` name the footer, set an href, read data-version (for the version, with every `data-version` on the page a released version) and hold the LICENSE and repo links as literals (for the links). |
| C4 | test_C4.py | The shared style has an `@media (prefers-color-scheme: dark)` block, an `@media` or `@container` max-width (or `width <=`) breakpoint at or below 760px, sets em, i and cite to `font-style: normal`, and contains no "italic". Every page's effective CSS has the dark block and the phone breakpoint and no "italic"; no page has an `<em>` tag, an `<i>` holding text (an empty `<i class="dot"></i>` is fine) or an inline style with italic. |
| C5 | test_C5.py | docs/design-system.md exists with more than 100 lines, at least 6 headings and a heading naming components; README.md has a markdown link to docs/design-system.md. |
