"""C5: an operator reading docs/using-the-system.md learns what happens in a
thin week and an empty week, and the docs no longer say the weekly run
opens with the update line or that the system logs reactions after you post.

- <pr_root>/docs/using-the-system.md: one heading-to-heading section names
  the thin week ("one or two", "1 or 2", "fewer than three" or "only two"),
  the short edition ("short edition"), the empty week ("no signal", "zero
  signals", "no edition" or "nothing passed") and skipping ("skip").
- The same file: every sentence that says the system logs reactions also
  says "automated" (it waits until posting is automated).
- <pr_root>/docs/setup-guide.md, section "Getting updates": a paragraph
  names the weekly digest ("weekly"), "after", and the improvements message
  ("improvements" or "suggestions").
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def test(root):
    errors = []
    using = h.read(root, h.USING)
    one = [s for s in h.sections(using)
           if re.search(r"one or two|1 or 2|fewer than three|only two", s, re.I)
           and re.search(r"short edition", s, re.I)
           and re.search(r"no signal|zero signals|no edition|nothing passed", s, re.I)
           and re.search(r"\bskip", s, re.I)]
    if not one:
        errors.append(f"{h.USING}: no one section says what happens in a thin week (short edition) and an empty week (skip)")
    for sent in re.split(r"(?<=[.!?\]])\s+", " ".join(using.split())):
        if re.search(r"\blogs? (the )?reactions", sent, re.I) and "automated" not in sent.lower():
            errors.append(f"{h.USING} still says the system logs reactions: '{sent[:120]}'")
    setup = h.read(root, h.SETUP)
    gu = h.between(setup, r"^## Getting updates", [r"^## "])
    if not gu:
        errors.append(f"{h.SETUP}: no '## Getting updates' section")
    else:
        _, prose = h.blocks(gu)
        if not any(re.search(r"weekly", p, re.I) and re.search(r"\bafter\b", p, re.I)
                   and re.search(r"improvements|suggestions", p, re.I) for p in prose):
            errors.append(f"{h.SETUP}, Getting updates: no paragraph says the weekly digest shows the update line after the digest, in the improvements message")
    return errors


if __name__ == "__main__":
    h.main(test)
