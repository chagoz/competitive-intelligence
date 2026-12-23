# page-text-sizes: Pages use only the text sizes the design system names

Written by the test writer from the ticket's brief and criteria only, before
the build. Run a test as
`python3 -I -B tests/tickets/page-text-sizes/test_Cn.py <pr_root>` (exit 0
pass, 1 fail). harness.py is shared code, not a test. Standard library only,
no network. The tests read <pr_root> and write nothing in it; test_C2 works
on temporary copies.

Reading chosen (the assumptions the tests make):
- **Named sizes** are read from the pull request's `docs/design-system.md`,
  never from a fixed list. A px size is named when it is:
  1. in the Size column of a table in section 2 (`## 2. ...`) whose header
     has a Role column and a Size column (a suffix such as "Size (px)" is
     fine); the row must have a role name and, when the table has a "Used
     for" column, say what the role is used for. A row names at most 2 px
     sizes (a size and its phone size). A catch-all row names nothing and
     fails C1: a role called Other, Misc, Rest, Fallback or the like, or a
     "Used for" that says anything, everything, any other, the rest, other
     sizes and so on; or
  2. in a text-size exception clause. Exception text is the Rule cell of a
     row of the Validated details table whose first cell contains
     "exception" (Exceptions, Type exceptions ...), and any non-table line
     of section 2 that starts with "Exception:" or "Exceptions:" (any case
     or spacing, bold allowed, up to two words before it such as "Type
     exceptions:"). It is split into clauses on ";". A
     clause names its px sizes only when it says it is about text (one of
     the words text, size, letters, caps, type, font, title, label, words,
     nav, brand, heading), is not about spacing (padding, margin, width,
     height, between, indent ...), names at most 2 px sizes and has at least
     3 words, so each exception names what it is for. Together the
     exceptions may add at most 3 sizes that no role names; more fails C1
     (fold them into roles or name new roles). A size is written `10px`, or
     `10/11px` for two sizes in one clause (in exception clauses only; no
     other format). So "the brand keeps its ported size, 16px" names 16px,
     "strip letters are 10/11px to fit the cells" names 10px and 11px, and "on a phone an item is padded 16px by 12px"
     names nothing. Sizes said only in a component table (such as F1's
     "11px caps") are not named: put them in a role or an exception.
  - **Caps on the scale.** The roles table may name at most 10 distinct
    sizes and the whole design system (roles plus exceptions) at most 12.
    Why: the scale today is 8 role sizes and the owner's decision of 13 Dec
    keeps 3 named exceptions (the brand size, the header menu's 11px caps
    and the strip letters), 11 in all. The caps leave room for a role more,
    but stop a doc from passing by listing every size the style happens to
    use, which would make "only the named sizes" mean nothing.
- **The shared page style** is every `.css` file in `templates/page-kit/`
  except `sheet.css`, which styles the internal component sheet, not
  published pages. Today that is kit.css and fonts.css; a new page-kit
  `.css` file is covered automatically. Sizes set from kit.js or in HTML are
  out of scope.
- **A size** is every `font-size` value and the size in every `font`
  shorthand (the line height after `/` is not a size). `var(--x)` is followed
  to its definition in those files. `inherit`, `initial`, `unset`, `revert`,
  `100%` and `1em` add no size and are allowed; any other unit or keyword
  (em, rem, %, pt, small, larger, calc of non-px ...) fails.
- **The check on every pull request** is found by behaviour, not by name:
  it may live in any script `scripts/run-checks.py` calls. It must print a
  FAIL line whose block (the FAIL line and the `     |` lines under it, as
  run-checks prints them) names the added size as `<n>px`, and
  docs/checks.md must list that check in its table: the row that names the
  check (its first word after FAIL) must also contain the word "size" (or
  "sizes"), for example "Every text size in the page kit is one the design
  system names". The check must read every page-kit style, not only
  kit.css: a size added to a new page-kit `.css` file or to fonts.css must
  fail too.
- **A FAIL from the size check** is a FAIL block whose check (first word
  after FAIL) is one a probe made fail, or whose text says "size"/"sizes" or
  names any px value. On the unmodified copy, and after adding a rule with a
  size a role names (the 14px negative probe), the run must print no such
  block at all, so a size check that is always red fails C2. FAIL blocks of
  other checks (no "size", no px) are allowed.
- When C1 finds an unnamed size, its output lists every exception clause
  that did not count, with the reason, and says where and how to name a
  size.

- C1: The shared page style uses only the text sizes named in the design system.
- C2: A check on every pull request fails when a page style adds another size.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | The roles table is found in section 2 and each of its sized rows has a role and a use, at most 2 px sizes and is not a catch-all; roles name at most 10 sizes, exceptions add at most 3 non-role sizes, at most 12 named in all. Every font-size and font shorthand size in templates/page-kit/*.css except sheet.css (kit.css required, at least one size present) is a named px size, var() followed, only inherit/initial/unset/revert/100%/1em allowed otherwise. |
| C2 | test_C2.py | On a temp copy of the PR (no .git or media), `scripts/run-checks.py --base <copy> --pr <copy> --changed <file listing templates/page-kit/kit.css>` is run unmodified and once per off-role probe, with `--changed` listing the probed file: A kit.css `font-size:<a>px`, B kit.css `font:600 <b>px/1.3 Georgia,serif`, C a new templates/page-kit/probe.css `font-size:<c>px`, D fonts.css (when it exists) `font-size:<d>px` (a to d: first sizes of 19, 23, 29, 37, 13, 43, 9 that the doc does not name). Each probe run exits 1 with a FAIL block naming the size; the unmodified run, and a negative probe adding a role size (14px, or the smallest role size) to kit.css, print no FAIL block from the size check (a check a probe made fail, or a block saying "size" or naming a px value; other checks' FAILs allowed); docs/checks.md has a table row naming that FAIL line's check and the word "size". |

Not guarded by these tests (left to the build review): a lazy new role made
only to hold an old size (such as 15px), and a size check that hard-codes
its allowed list instead of reading docs/design-system.md.
