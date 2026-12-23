# stranger-walkthrough: a stranger goes from install to second digest using only the public docs

Written by the test writer from the ticket's criteria and the round 1
grading (14 December 2026), before the build. A person with no context who
follows only the README and the setup guide must not reach a dead end
between install and the first digest.

Run a test as `python3 -I -B tests/tickets/stranger-walkthrough/test_C2_x.py
<pr_root>` (exit 0 pass, 1 fail). harness.py is shared code, not a test.
Standard library only, no network. Tests only read files in <pr_root>.

Reading chosen (the interface contract the tests are written against):
- **Blocking steps.** C2 is read as the eight blocking steps of round 1
  (B1 to B8), each checked against the skill files. Each has one test,
  test_C2_a.py to test_C2_h.py. The tests check what a stranger depends
  on, not wording: a builder may phrase every fix freely.
- **Where.** README.md, docs/setup-guide.md, docs/faq.md and
  docs/skills-index.md. The install commands (B6) may sit in the README or
  the setup guide.
- **Counts and names come from the tree.** The skill count is the folders
  under skills/ holding a SKILL.md; the plugin and marketplace names come
  from .claude-plugin/marketplace.json.
- **C1 and C3** are decided by the test kit: a no-context agent walk-through
  of the docs (C1, and the ticket's own test: the walk-through repeated on
  the fixed docs with zero blocking steps), and the ticket drafts for the
  unclear steps (C3). They have no test here.
- Not asserted: that the fixed docs are clear to a person (the kit decides
  that), or any non-blocking step from the round 1 list.
- **Docs only.** Every test reads the docs with their HTML comments removed,
  and never the skill files: a claim the docs make is fixed in the docs. A
  sentence that denies an old claim passes, when its negation sits on the
  claim's own verb.
- **Rewordings.** The tests catch the old claims and their obvious
  rewordings, not every phrasing: the C1 walk-through repeated on the fixed
  docs is the backstop for rewordings the patterns cannot catch.

- C1: An agent with no context follows only the README and setup guide and lists every unclear step. [kit]
- C2: Every step that blocks install or the first digest is fixed in the docs.
- C3: Every other step becomes a ticket draft. [kit]

## Tests

| Criterion | Test | What it asserts |
|---|---|---|
| C2 | test_C2_a.py | B1: the setup guide no longer promises a competitor research question ("evidence batch", setup asking whether, offering or proposing to research competitors, the "most common way setup goes wrong" warning) that setup never asks. A sentence denying it passes. |
| C2 | test_C2_b.py | B2: the FAQ no longer sends a reader with an empty data folder to `continue setup` for research (research, look up, competitors' profiles) or to an offer to research competitors that does not exist. |
| C2 | test_C2_c.py | B3: the setup guide no longer says setup progress is tracked in configuration.md so setup resumes, within a sentence or across two adjacent sentences. A sentence denying it passes. |
| C2 | test_C2_d.py | B4: the setup guide no longer says setup (as the subject) suggests, proposes, recommends, picks or chooses when the runs happen. Advice in the docs' own voice is not read. |
| C2 | test_C2_e.py | B5: the setup guide says how the first digest starts: setup's first digest offer (or setup asking, or "Run your first digest"), and `run competitive digest` in the same section as the first digest. |
| C2 | test_C2_f.py | B6: the README or setup guide gives the Claude Code install commands, `/plugin marketplace add <repository>` and `/plugin install <plugin>@<marketplace>` with the names from marketplace.json. |
| C2 | test_C2_g.py | B7: the README's Get started tells the reader to fork (GitHub need not be named; "do not fork" does not count), before it sends them to the plugin dialog. |
| C2 | test_C2_h.py | B8: docs/skills-index.md states no skill total (number word or digits, "the five core skills" included) other than the number of skill folders under skills/. A qualified subset is not a total. |
| C2 | test_C2_i.py | B9 (round 4, 20 December 2026): README.md or the setup guide, whichever gives the Claude Code install commands, says before them or in the paragraph just after their code block that the system needs the Claude app (runs only there, needs a Claude project, does not run in Claude Code). The commands may stay. A Claude project listed as a requirement does not count. |
| C2 | test_C2_j.py | B10 (round 5, 23 December 2026): README.md, the FAQ, the setup guide, docs/using-the-system.md and the glossary never say setup grades the inputs (a grade word with setup, an input, a gap or an answer, the image caption included) unless negated or said to stay internal, and never name Good, Thin and Missing in one paragraph or table row without saying they stay internal or are not shown. Naming what is missing is allowed. |
