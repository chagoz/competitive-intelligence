"""C1: every operator question in rules/operating-rules.md that offers
options holds a line on what silence does.

The criterion first named four blocks: `🔔 Who needs the short version?`,
`✅ Saved to your settings`, `✅ Your editions live in a [Claude Doc]` and
`📤 Change where your editions live`. The owner's decision in
setup-asks-only and first-digest-result-first (2.36.0, 2.37.0) replaced the
read-layer 🔔 question and the "✅ Your editions live in" blocks with the
where-it-lives question (A Claude Doc, B Notion, C Claude Artifact, D Only
here, E Not sure) and the result block, which asks nothing. The test now
checks the same rule on the questions the rules hold today.

Reads <pr_root>/rules/operating-rules.md only. A block is fenced; its title
is its first bold line (U+FE0F removed). An option line is `- **A.** ...`
(dash form) or `**Next:** **A.** ...` (inline form).
- Every fenced block holding an option line holds a line starting
  `*No answer` (after leading spaces), and there are at least three such
  blocks, so an empty file does not pass.
- A block titled `📤 Where should your digest live?` offers, in this order,
  A `Claude Doc`, B `Notion`, C `Claude Artifact`, D a label opening `Only
  here` and E a label opening `Not sure`.
- Exactly one block is titled `📤 Change where your editions live`, with an
  inline `**Next:** **A.** ...` option line.
- No block is titled `🔔 Who needs the short version?` or `✅ Saved to your
  settings`, and none is titled with `✅ Your editions live in`: the
  owner's decision removed them.
The wording after `*No answer` is not asserted.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

WHERE = "📤 Where should your digest live?"
CHANGE = "📤 Change where your editions live"
GONE = ["🔔 Who needs the short version?", "✅ Saved to your settings"]
GONE_START = "✅ Your editions live in"
WHERE_OPTIONS = [("A", "Claude Doc"), ("B", "Notion"), ("C", "Claude Artifact"), ("D", "Only here"), ("E", "Not sure")]
DASH = re.compile(r"^\s*-\s*\*\*([A-H])\.\*\*\s*(.+?)\s*$")
INLINE = re.compile(r"^\s*\*\*Next:\*\*\s*\*\*A\.\*\*")


def options(block):
    return [(m.group(1), m.group(2)) for m in (DASH.match(l) for l in block) if m]


def has_options(block):
    return bool(options(block)) or any(INLINE.match(l) for l in block)


def test(root):
    errors = []
    blocks = h.fenced_blocks(h.read(root, h.RULES))
    asking = [(lo, hi, b) for lo, hi, b in blocks if has_options(b)]
    if len(asking) < 3:
        errors.append(f"{h.RULES}: expected at least three fenced blocks that offer options, found {len(asking)}")
    for lo, hi, b in asking:
        if not any(l.lstrip().startswith("*No answer") for l in b):
            errors.append(f"{h.RULES}:{lo}-{hi}: the block titled {h.title(b)!r} offers options and has no line "
                          "starting '*No answer'")

    where = [(lo, hi, b) for lo, hi, b in blocks if h.title(b) == h.plain(WHERE)]
    if not where:
        errors.append(f"{h.RULES}: no fenced block titled {WHERE!r}")
    elif not any(len(options(b)) == len(WHERE_OPTIONS)
                 and all(k == wk and lab.startswith(wl) for (k, lab), (wk, wl) in zip(options(b), WHERE_OPTIONS))
                 for _, _, b in where):
        errors.append(f"{h.RULES}: no block titled {WHERE!r} offers "
                      + ", ".join(f"{k}. {lab}" for k, lab in WHERE_OPTIONS) + " in this order")

    change = [(lo, hi, b) for lo, hi, b in blocks if h.title(b) == h.plain(CHANGE)]
    if len(change) != 1:
        errors.append(f"{h.RULES}: expected exactly one fenced block titled {CHANGE!r}, found {len(change)}")
    elif not any(INLINE.match(l) for l in change[0][2]):
        errors.append(f"{h.RULES}:{change[0][0]}-{change[0][1]}: the block titled {CHANGE!r} has no option line "
                      "`**Next:** **A.** ...`")

    for lo, hi, b in blocks:
        t = h.title(b) or ""
        if t in [h.plain(g) for g in GONE] or t.startswith(h.plain(GONE_START)):
            errors.append(f"{h.RULES}:{lo}-{hi}: the block titled {t!r} is still there; the owner's decision "
                          "replaced it with the where-it-lives question and the result block")
    return errors


if __name__ == "__main__":
    h.main(test)
