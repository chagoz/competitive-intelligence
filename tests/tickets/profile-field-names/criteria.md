# profile-field-names: Every profile builds the Competitors page, whatever its field names

Written by the test writer from the ticket's brief and criteria only, before
the build. `docs/data-contract.md` (Fields per collection) lets a profile's
frontmatter keys be the contract's field names or "the same names in
snake_case" and says the checks read both. `scripts/render-profiles.py`
reads only the capitalised names (`F['Name']`, `F.get('Category')`, ...), so a
profile stored with `name:`, `ai_native:` or `threat_score:` stops the build
with "CANNOT BUILD: 'Name'" or draws blank fields.

Run a test as `python3 -I -B tests/tickets/profile-field-names/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). Standard library only, no network. Every
profile the tests write is invented, in a temp folder, with invented company
names; C3 reads the invented Groundline examples of `docs/examples/`.

Reading chosen (the interface contract the tests are written against):
- **Key forms.** The capitalised form is the contract name, quoted
  (`"Name": "X"`, as stored now) or plain (`Name: X`). The snake_case form is
  the name in lower case with each run of characters other than a-z and 0-9
  written as one `_` (`name`, `ai_native`, `talk_implement`, `threat_score`,
  `last_updated`, `group_rationale`, `evidence_sources`,
  `tracked_employees`, `latest_signal_on`), quoted or plain, as
  `check-data.py` and `digest_check.py parity` normalise keys.
- **Same page.** A profile in any form draws what the capitalised form draws:
  same hub row, same view. For an item-form profile this is asserted byte for
  byte; for a prose-form profile (no item lines) only that its name, marks and
  field values appear, not the labels it gives them.
- Not asserted: lower-case keys with spaces (`threat score`), which the
  contract does not name; `digest_check.py parity` on a snake_case profile.

- C1: A profile whose frontmatter uses any allowed key form (capitalised quoted or plain, snake_case quoted or plain) builds the Competitors page and shows its name and the value of every field the page draws, the same as the capitalised form.
- C2: A folder that mixes capitalised and snake_case profiles builds with every profile present on the hub and in its own view.
- C3: The capitalised form keeps building as before, and the same profiles with snake_case keys build the identical page.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | For each of four forms (quoted, plain, snake, snake quoted), a folder of Quorrin Ledger (item form, every contract field plus Real threat, Deals lost, Latest signal on, Latest signal) and Vellicott Works (prose form) builds: exit 0, no CANNOT BUILD. Quorrin Ledger's view shows its name, Implement, "High threat 4", "Last scan 30 Nov 2026" and every drawn field value (Latest signal on as "12 November 2026"); Vellicott Works' view shows its name, Talk, "Low threat 2", "Last scan 2 Dec 2026" and its field values; each hub row shows category, threat and group. Quorrin Ledger's view and the hub are byte for byte those of the quoted form. |
| C2 | test_C2.py | Six invented item-form profiles, three capitalised (quoted and plain) and three snake_case (one quoted), threats 5, 4, 3, 3, 2, 1, in one folder: exit 0, no CANNOT BUILD, "6 profiles" printed; the hub says "6 competitors followed" and counts 2 High, 2 Moderate, 2 Low; one row per profile linked to `#<file name>` with category, "<Level> threat <n>" and group, none "Not scored"; one view per profile with its name, Talk or Implement, threat, Last scan date, category, AI-native and group rationale. |
| C3 | test_C3.py | The nine Groundline example profiles, copied with contract-name keys, build (exit 0) and pass `digest_check.py parity` on every view; the same copies with snake_case keys build (exit 0, no CANNOT BUILD) a page byte for byte the capitalised one. |

C3 note: the existing tests that build pages from capitalised profiles keep
covering that form and are not changed here: `page-refresh/test_C3.py` and
`test_C5.py` (render-profiles.py on old and current Groundline profiles, with
parity), `every-row-talk-implement/test_C4.py` (a profile view's latest
signal), and `page-refresh-editions/test_C3.py` (a profiles page rebuilt by
render-profiles.py).
