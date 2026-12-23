"""C2: the profiles page has its own worded Share this page once message.

Asserts:
 1. rules/operating-rules.md, section 11, holds at least two fenced blocks
    whose first line is "**📤 Share this page once**".
 2. One of them contains "edition" (the editions version).
 3. Another contains "competitor profile" and "select ••• next to its name,
    then Share", its last non-blank line starts with "ℹ️" and contains "You
    never share it again.", and it holds no word "edition" or "editions".
 4. `python3 -I -B scripts/check-messages.py --skills <pr_root>` exits 0.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

TITLE = "**📤 Share this page once**"
EDITION = re.compile(r"\beditions?\b", re.I)


def profile_ok(b):
    body = "\n".join(b)
    return ("competitor profile" in body.lower()
            and "select ••• next to its name, then Share" in body
            and b[-1].strip().startswith("ℹ️") and "You never share it again." in b[-1]
            and not EDITION.search(body))


def run(root):
    errors = []
    s11 = "\n".join(h.section(h.read(root, h.OPS), "## 11.", h.OPS))
    shares = [b for b in (h.nonblank(x) for x in h.fenced_blocks(s11)) if b and b[0].strip() == TITLE]
    if len(shares) < 2:
        errors.append(f"{h.OPS}: section 11 holds {len(shares)} '{TITLE}' block(s); it needs two, "
                      "one for editions and one for the profiles page")
    editions = [b for b in shares if EDITION.search("\n".join(b))]
    if not editions:
        errors.append(f"{h.OPS}: no '{TITLE}' block is the editions one (contains 'edition')")
    profiles = [b for b in shares if profile_ok(b)]
    if not profiles:
        errors.append(f"{h.OPS}: no '{TITLE}' block is the profiles one: it must contain 'competitor profile' and "
                      "'select ••• next to its name, then Share', end with an 'ℹ️' line holding 'You never share "
                      "it again.', and never say 'edition'")
    code, out = h.run_check(root, ["--skills", root])
    if code != 0:
        errors.append("scripts/check-messages.py --skills does not pass:\n" + h.short(out))
    return errors


if __name__ == "__main__":
    h.main(run)
