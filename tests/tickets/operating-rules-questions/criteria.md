# operating-rules-questions: the operator questions in the rules say what silence does, and the check reads the rules

Written by the test writer from the ticket's brief and criteria only, before
the build. The four operator questions in `rules/operating-rules.md` that
offer options gain a `*No answer ...*` line, and the skills mode of
`scripts/check-messages.py` also reads the fenced message blocks in
`<root>/rules/*.md`, with the same rules as for skills and templates.

Run a test as `python3 -I -B tests/tickets/operating-rules-questions/test_Cn.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network. C1 reads <pr_root> only. C2 works on
copies of <pr_root> in a temp folder outside <pr_root>, removed at the end,
and also runs the check on <pr_root> itself, read only. Every name used is
invented (Claimwise, Example Pay, Sample Group).

Reading chosen (the interface contract the tests are written against, from
the brief):
- **A block** is the text between a line starting three backticks and the
  next such line. A block's **title** is its first line that is bold
  (`**...**`). Titles are compared with U+FE0F removed.
- **The questions** (C1) were first four fenced blocks of
  `rules/operating-rules.md` titled `🔔 Who needs the short version?`,
  `✅ Saved to your settings`, `✅ Your editions live in a [Claude Doc]` and
  `📤 Change where your editions live`. The owner's decision in
  setup-asks-only and first-digest-result-first (2.36.0, 2.37.0) replaced
  the 🔔 question and the ✅ blocks with the where-it-lives question
  (`📤 Where should your digest live?`: A Claude Doc, B Notion, C Claude
  Artifact, D Only here, E Not sure) and the result block, which asks
  nothing. C1 now reads every fenced block of the file that offers options
  (`- **A.** ...` or `**Next:** **A.** ...`). Only the start of the
  silence line, `*No answer`, is asserted (after leading spaces).
- **Skills mode** is `python3 <copy>/scripts/check-messages.py --skills
  <copy>`. Planted cases run on a full copy of <pr_root> (real skills,
  templates and rules kept, since rules/language-guidelines.md holds the
  emoji list and the method names) with `rules/x.md` planted.
- **A FAIL line** is an output line holding `FAIL`. For a planted fault it
  names `rules/x.md`, the rule (`M10`, `M11`, or the word "emoji" in any
  case) and a line number from the fault block's opening fence to its
  closing fence.
- Not asserted: the wording of the new No answer lines; the wording of a
  FAIL line beyond file, line and rule; whether the builder exempts some
  block of the rules files from the check, as long as the repo passes.

- C1: Each operator question in rules/operating-rules.md (every fenced block that offers options, in the dash form "- **A.** label" or the inline form "**Next:** **A.** label · **B.** label"; today the where-it-lives question "📤 Where should your digest live?" and "📤 Change where your editions live") holds a line starting "*No answer". The old "🔔 Who needs the short version?", "✅ Saved to your settings" and "✅ Your editions live in ..." blocks are gone (owner's decision, setup-asks-only and first-digest-result-first).
- C2: `python3 scripts/check-messages.py --skills <root>` also reads the fenced message blocks in `<root>/rules/*.md`, with the same rules as skills and templates: a block with options and no line starting "*No answer" fails (M11), a label of more than five words fails (M10), and a title emoji not on THE EMOJI SYSTEM list fails ("emoji"); each fault gives exit 1 and a FAIL line naming the rules file and the line, and clean blocks pass with exit 0. `--skills` on the repo itself exits 0 with no FAIL line, the real rules files included.

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C1 | test_C1.py | Every fenced block of rules/operating-rules.md that offers options (at least three) holds a line starting `*No answer`; a block titled `📤 Where should your digest live?` offers A Claude Doc, B Notion, C Claude Artifact, D Only here..., E Not sure... in order; exactly one block titled `📤 Change where your editions live` has an inline `**Next:** **A.** ...` line; no block is titled `🔔 Who needs the short version?`, `✅ Saved to your settings` or `✅ Your editions live in ...`. |
| C2 | test_C2.py | On a full copy with a planted rules/x.md: a block with inline `**Next:**` options and no No answer line, and a block with dash options and no No answer line, each fail (exit 1) with a FAIL line naming rules/x.md, M11 and a line in the block; a 6-word label `Keep the old plan for Claimwise` fails with M10; a title `**🦄 ...**` fails with "emoji"; an option marked `*(suggested)*` fails with M10 (owner's decision, setup-asks-only: no option carries a mark); a file of clean blocks (dash form, inline Next form, a title emoji on the list, a five-word label) gives exit 0 and no FAIL line. `--skills <pr_root>` exits 0 with no FAIL line. |
