"""C3: the "four setup files are ready" handover is at most two lines.

Reads skills/ci-system-setup/SKILL.md of <repo_root>, "### Phase 1 output"
up to the next "### " heading:
- every example message in it (a fenced block or a blockquote) has at most
  two non-empty lines;
- no two lines in it each explain a file (a line holding "`name.md`:"
  followed by text);
- it holds an example of at most two lines, or a sentence holding "one line"
  or "two lines".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402


def test(root):
    errors = []
    skill = c.read(root, c.SETUP)
    sec = c.need_section(skill, r"^### Phase 1 output", r"^### ", "Phase 1 output")
    ex = [e for e in c.examples(sec) if e.strip()]
    for e in ex:
        n = len([l for l in e.splitlines() if l.strip()])
        if n > 2:
            errors.append(f"the handover example has {n} lines, at most 2: {c.flat(e)[:120]!r}")
    per_file = [l for l in sec.splitlines() if re.search(r"`[\w.-]+\.md`\s*:\s*\S", l)]
    if len(per_file) >= 2:
        errors.append(f"the handover still explains each file ({len(per_file)} lines like {per_file[0].strip()[:70]!r})")
    if not ex and not re.search(r"\b(one|two) lines?\b", c.flat(sec).lower()):
        errors.append("Phase 1 output shows no handover of at most two lines and no sentence saying 'one line' or 'two lines'")
    return errors


if __name__ == "__main__":
    c.main(test)
