"""C2: the data folder is created without a question; Phase 2 asks only for
the Notion items (outside writes).

Reads skills/ci-system-setup/SKILL.md of <repo_root>.
- Part A (from "### Part A" to "### Part B") holds none of "wait for yes",
  "show the plan", "create nothing before", and every clause (a sentence
  split at , ; : and brackets) that holds "confirm" is negated (no, not,
  never, nothing, without...): no plan to confirm, no Data folder or Status
  line to confirm.
- Part A says the folder is made without a question: a sentence, read with
  the next, holding "folder" and one of "without a question", "without
  asking", "no question", "asks nothing", "ask nothing", "asking nothing".
- Part A says one line is shown once it is done: a sentence, read with the
  next, holding "one line" and one of "done", "created", "ready", "after".
- In the skill's description (from "Phase 2" on), Route first, Status, the
  Phase 2 introduction (from "## PHASE 2" to "### Part A") and Gotchas,
  Phase 2, every clause holding "confirm" names Notion or Part B, or is
  negated: confirmation in Phase 2 stays only for the Notion items, which
  write outside the data folder.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

NO_QUESTION = re.compile(r"without (a |any )?question|without asking|no question|asks? nothing|asking nothing")


def confirm_clauses(text, allow_notion):
    bad = []
    for s in c.sentences(text):
        for k in c.clauses(s):
            kl = k.lower()
            if "confirm" not in kl or c.negated(k):
                continue
            if allow_notion and ("notion" in kl or "part b" in kl):
                continue
            bad.append(s)
            break
    return bad


def test(root):
    errors = []
    skill = c.read(root, c.SETUP)
    part_a = c.need_section(skill, r"^### Part A", r"^### Part B", "Part A")
    low = c.flat(part_a).lower()
    for phrase in ("wait for yes", "show the plan", "create nothing before"):
        if phrase in low:
            errors.append(f"Part A still holds {phrase!r}: the data folder is created without a question")
    for s in confirm_clauses(part_a, allow_notion=False):
        errors.append(f"Part A asks for a confirmation: {s[:150]!r}")
    ws = c.windows(part_a)
    if not any("folder" in w and NO_QUESTION.search(w) for w in ws):
        errors.append("Part A does not say the data folder is created without a question "
                      "(a sentence holding 'folder' and 'without a question', 'without asking', 'no question' or 'asks nothing')")
    if not any("one line" in w and re.search(r"\b(done|created|ready|after)\b", w) for w in ws):
        errors.append("Part A does not say one line is shown once the folder is done "
                      "(a sentence holding 'one line' and 'done', 'created', 'ready' or 'after')")

    m = re.search(r"(?s)^---\n(.*?)\n---", skill)
    desc = m.group(1) if m else ""
    desc = desc[desc.find("Phase 2"):] if "Phase 2" in desc else ""
    regions = [
        ("the description, Phase 2 part", desc),
        ("Route first", c.section(skill, r"^## Route first", r"^## ") or ""),
        ("Status", c.section(skill, r"^## Status", r"^(## |---)") or ""),
        ("the Phase 2 introduction", c.need_section(skill, r"^## PHASE 2", r"^### Part A", "PHASE 2")),
        ("Gotchas, Phase 2", c.section(skill, r"^### Gotchas, Phase 2", r"^(## |---)") or ""),
    ]
    for name, text in regions:
        for s in confirm_clauses(text, allow_notion=True):
            errors.append(f"{name} asks for a confirmation that is not about a Notion item: {s[:150]!r}")
    return errors


if __name__ == "__main__":
    c.main(test)
