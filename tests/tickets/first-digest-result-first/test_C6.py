"""C6: no message offers Teams, and Notion pages are built with no question.

Teams. Reads <repo_root>/skills/weekly-digest/SKILL.md (before "## Check
script"), rules/operating-rules.md section 11 (from "## 11." to "## 12."),
templates/slack-message-template.md and templates/operator-message-blocks.md:
- no example message (a fenced block or a run of blockquote lines) names
  Teams (the word "Teams", capital T);
- no clause outside the examples names Teams unless it is negated (such as
  "Teams is not offered").
Notion. Reads Part B of <repo_root>/skills/ci-system-setup/SKILL.md (from
"### Part B" to "### Phase 2 output"), with section 11 and the weekly skill:
- a sentence, read with the next, holds "Notion", what is built ("home
  page", "database", "page" or "Part B") and no question ("without a
  question", "without asking", "no question", "asks nothing", "ask
  nothing", "asking nothing");
- no clause of Part B, not negated, still asks before building ("wait for",
  "ask the operator", "confirm or rename", "propose" as a verb), unless its sentence
  names a Notion backend item ("backend", "Employee List", "Impact
  Tracker", "Digest Actions", "items 3").
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

NO_QUESTION = r"(without (a |any )?question|without asking|no question|asks? nothing|asking nothing)"
ASKS = r"(wait for|ask the operator|confirm or rename|\bproposes?\b)"
BACKEND = r"(backend|employee list|impact tracker|digest actions|items 3)"


def test(root):
    errors = []
    rules = c.need(c.read(root, c.RULES), r"^## 11\.", r"^## 12\.", c.RULES, "section 11")
    for rel, t in [(c.WEEKLY, c.method_text(root)), (c.RULES, rules),
                   (c.SLACK, c.read(root, c.SLACK)), (c.BLOCKS, c.read(root, c.BLOCKS))]:
        for ex in c.examples(t):
            if re.search(r"\bTeams\b", ex):
                errors.append(f"{rel}: a message names Teams: " + c.flat(ex)[:160])
        for s in c.sentences(c.without_examples(t)):
            for k in c.clauses(s):
                if re.search(r"\bTeams\b", k) and not c.negated(k):
                    errors.append(f"{rel}: an instruction still names Teams: " + c.flat(s)[:160])
                    break

    setup = c.read(root, c.SETUP)
    part_b = c.need(setup, r"^### Part B", r"^### Phase 2 output", c.SETUP, "Part B")
    where = part_b + "\n\n" + c.share_part(root) + "\n\n" + c.method_text(root)
    if not c.any_window(c.without_examples(where), r"notion", r"(home page|database|\bpages?\b|part b)", NO_QUESTION):
        errors.append("no sentence says the Notion home page and profiles database are built with no question "
                      "('Notion', 'home page' or 'database', and 'without a question' or 'no question')")
    still = []
    for s in c.sentences(c.without_examples(part_b)):
        s2 = re.sub(r"[*_`]", "", s)
        if re.search(BACKEND, s2, re.I):
            continue
        for k in c.clauses(s2):
            if re.search(ASKS, k, re.I) and not c.negated(k):
                still.append(s2.strip()[:160])
                break
    if still:
        errors.append(f"{c.SETUP} Part B still asks before building the Notion pages: " + " | ".join(still[:3]))
    return errors


if __name__ == "__main__":
    c.main(test)
