"""C3: both "Share this page once" messages of rules/operating-rules.md §11
tell the operator to select ••• next to the page name, then Share, and link
to the guide's "How do I share my page?".

Read: rules/operating-rules.md, its fenced message blocks (``` ... ```).
- The "📤 Share this page once" message: every fenced block holding "Share
  this page once" (at least one).
- The "✅ Your editions live in a [Claude Doc]" message: every fenced block
  holding "Your editions live in a" (at least one); its share sentence is
  the sentence holding "Share it once".
- In each: a sentence holds "•••" (or "⋯", "three dots") with "next to the
  page name" or "next to its name", and "Share" after the dots; and the
  block holds a markdown link to exactly
  [System repository]/blob/main/docs/using-the-system.md#how-do-i-share-my-page.
  No sentence of the block still says "then Share" (or "select Share")
  without the dots before it.
- The link resolves: docs/using-the-system.md has the heading "How do I
  share my page?" (GitHub's anchor how-do-i-share-my-page).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def dots_then_share(s):
    d = h.DOTS.search(s)
    return bool(d and h.names_claude_menu(s, need=()) and re.search(r"\bShare\b", s[d.end():]))


def check(block, name):
    errors = []
    sents = [s for s in h.sentences(block)]
    if name == "Your editions live in":
        target = [s for s in sents if re.search(r"share it once", s, re.I)]
        # the share instruction may run on in the sentences after "Share it once"
        idx = [i for i, s in enumerate(sents) if re.search(r"share it once", s, re.I)]
        scope = [s for i in idx for s in sents[i:i + 3]]
        if not target:
            errors.append(f"{h.RULES}: the \"{name}\" message has no \"Share it once\" sentence")
    else:
        scope = sents
    if not any(dots_then_share(s) for s in scope):
        errors.append(f"{h.RULES}: the \"{name}\" message does not tell the operator to select ••• next to the "
                      "page name, then Share")
    for s in sents:
        m = re.search(r"\b(then|select) Share\b", s)
        if m and not h.DOTS.search(s[:m.start()]):
            errors.append(f"{h.RULES}: the \"{name}\" message still says {s[:120]!r} without Claude's ••• menu")
    if "](" + h.SHARE_ANCHOR + ")" not in block:
        errors.append(f"{h.RULES}: the \"{name}\" message has no link to {h.SHARE_ANCHOR}")
    return errors


def run(root):
    errors = []
    rules = h.read(root, h.RULES)
    blocks = h.code_blocks(rules)
    for name in ("Share this page once", "Your editions live in"):
        found = [b for b in blocks if name in b]
        if not found:
            errors.append(f"{h.RULES}: no \"{name}\" message block")
        for b in found:
            errors += check(b, name)
    try:
        h.section(h.read(root, h.USING), h.SHARE_HEADING, h.USING)
    except h.Fail as e:
        errors.append(f"the link's anchor does not resolve: {e}")
    return errors


if __name__ == "__main__":
    h.main(run)
