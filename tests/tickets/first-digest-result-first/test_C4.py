"""C4: the three set-up-today items follow the short version, and sorting the
other competitors sits inside the inputs item.

Reads Phase 3 of <repo_root>/skills/weekly-digest/SKILL.md (from "## Phase
3" to "## Analytics", "## Gotchas" or "## Check script"):
- an example message in it (a fenced block or a run of blockquote lines)
  holds "today" and three item lines in this order: one naming the
  schedule ("schedul"), one naming the inputs ("input"), one naming
  digging deeper ("deeper" or "dig") on the competitors ("competitor");
- sorting the other competitors sits inside the inputs item: the inputs
  line of that example holds "sort", or a sentence of Phase 3, read with
  the next, holds "sort", "competitor" and "input";
- a sentence of Phase 3, read with the next, says the message follows the
  short version ("after", "once" or "follow", with "short version" or
  "the post").
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402


def item_lines(ex):
    lines = [l for l in ex.splitlines() if l.strip()]
    sched = next((i for i, l in enumerate(lines) if re.search(r"schedul", l, re.I)), None)
    inp = next((i for i, l in enumerate(lines) if re.search(r"\binputs?\b", l, re.I)), None)
    deep = next((i for i, l in enumerate(lines)
                 if re.search(r"(deeper|\bdig\b)", l, re.I) and re.search(r"competitor", l, re.I)), None)
    return lines, sched, inp, deep


def test(root):
    errors = []
    p3 = c.phase3(root)
    hit = None
    for ex in c.examples(p3):
        lines, sched, inp, deep = item_lines(ex)
        if re.search(r"\btoday\b", ex, re.I) and None not in (sched, inp, deep) and sched < inp < deep:
            hit = (lines, inp)
            break
    if not hit:
        errors.append("Phase 3 has no example message with 'today' and the three items in order: schedule the "
                      "weekly run, improve your inputs, dig deeper on the competitors")
    sort_in_line = bool(hit) and re.search(r"\bsort", hit[0][hit[1]], re.I)
    if not sort_in_line and not c.any_window(p3, r"\bsort", r"competitor", r"\binputs?\b"):
        errors.append("sorting the other competitors does not sit inside the inputs item ('sort' on the inputs "
                      "line, or 'sort', 'competitor' and 'input' in one sentence with the next)")
    if not c.any_window(p3, r"\b(after|once|follows?)\b", r"(short version|the post\b)"):
        errors.append("Phase 3 does not say the set-up-today message follows the short version")
    return errors


if __name__ == "__main__":
    c.main(test)
