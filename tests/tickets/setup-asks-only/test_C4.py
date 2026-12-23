"""C4: a message with nothing to decide carries no next-step block.

Reads skills/ci-system-setup/SKILL.md of <repo_root>:
- Step 1.7's introduction (from "### Step 1.7" to "**The sequence.**")
  says it: a sentence, read with the next, holding "nothing to decide",
  "no decision", "nothing to choose", "nothing to answer" or "asks
  nothing", plus "next", plus a negation (no, not, never, without);
- the "same shape" rule allows it: in that introduction, a clause (split
  at , ; : and brackets) that holds "next-step block" together with "then",
  "every", "always" or "ends on" (a requirement on every message) also
  holds one of "when", "only", "if", "decide", "ask", "question", "choice"
  or a negation;
- the messages that decide nothing carry none: the "### Phase 1 output"
  section (the files handover) and Part A of Phase 2 hold no "**Next" and
  no "Next:".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

NOTHING = re.compile(r"nothing to decide|no decision|nothing to choose|nothing to answer|asks? nothing")
REQUIRE = re.compile(r"\bthen\b|\bevery\b|\balways\b|\bends? on\b")
ALLOW = re.compile(r"\b(when|only|if|decide\w*|ask\w*|question\w*|choice\w*|choos\w*)\b")


def test(root):
    errors = []
    skill = c.read(root, c.SETUP)
    intro = c.need_section(skill, r"^### Step 1\.7", r"^\*\*The sequence", "Step 1.7's introduction")
    if not any(NOTHING.search(w) and "next" in w and c.negated(w) for w in c.windows(intro)):
        errors.append("Step 1.7 does not say a message with nothing to decide carries no next-step block "
                      "(a sentence holding 'nothing to decide' or 'no decision', 'next', and a negation)")
    for s in c.sentences(intro):
        for k in c.clauses(s):
            kl = k.lower()
            if "next-step block" in kl and REQUIRE.search(kl) and not ALLOW.search(kl) and not c.negated(k):
                errors.append(f"the same-shape rule still requires a next-step block on every message: {s[:140]!r}")
                break
    for name, start, end in (("Phase 1 output", r"^### Phase 1 output", r"^### "),
                             ("Part A", r"^### Part A", r"^### Part B")):
        sec = c.need_section(skill, start, end, name)
        if re.search(r"\*\*Next|\bNext:", sec):
            errors.append(f"{name} (a message with nothing to decide) still carries a next-step block")
    return errors


if __name__ == "__main__":
    c.main(test)
