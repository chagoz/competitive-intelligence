"""C3: the short version comes after the result, ready to paste with the link,
with a choice of angles and no question about the tool.

Reads <repo_root>/skills/weekly-digest/SKILL.md from "## Phase 2" to the end
of Phase 3, by its "## " and "### " headings:
- the first heading naming the short version ("short version", "post" or
  "hook") comes after the heading naming the result, and none comes before
  it;
- no clause of Phase 2 still says the first message is the hook ("first
  message" with "hook", "post option" or "short version", not negated);
- that short-version step holds a sentence, read with the next, with
  "paste" and "link" (or "Read more"), and one with "three" and "angle".
Reads the weekly skill (before its check script), rules/operating-rules.md
section 11 (from "**Choosing a read layer.**" to "**Adding an edition on a
Claude Artifact.**"), templates/slack-message-template.md and
templates/operator-message-blocks.md:
- no example message has answer options naming Slack with another tool or
  nowhere ("another tool", "other tool", "nowhere", "teams");
- no clause, outside the examples and not negated, asks where the short
  version goes: "ask" or "question", with "short message", "short
  version" or "ping", and "where", "which tool" or "who needs".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

SHORT = re.compile(r"(short version|\bpost\b|\bhook\b)", re.I)


def test(root):
    errors = []
    text = c.need(c.weekly(root), r"^## Phase 2", r"^## (Analytics|Gotchas|Check script)", c.WEEKLY,
                  "Phase 2 to the end of Phase 3")
    hs = c.steps(text)
    res = next((i for i, (h, _, _) in enumerate(hs) if "result" in h.lower()), None)
    if res is None:
        raise c.Fail(f"{c.WEEKLY}: Phase 2 has no step whose heading names the result")
    before = [h for h, _, _ in hs[:res] if SHORT.search(h)]
    after = [(h, b) for h, _, b in hs[res + 1:] if SHORT.search(h)]
    if before:
        errors.append("the short version still comes before the result: " + " | ".join(before))
    if not after:
        errors.append("no step after the result names the short version (a heading with 'short version', "
                      "'post' or 'hook')")
    first = c.unnegated_clauses(c.phase2(root), r"first message", r"(hook|post option|short version)")
    if first:
        errors.append("Phase 2 still opens on the hook: " + " | ".join(first[:2]))
    if after:
        body = after[0][1]
        if not c.any_window(body, r"paste", r"(link|read more)"):
            errors.append(f"the short-version step ({after[0][0]}) does not say it is ready to paste with the link")
        if not c.any_window(body, r"\bthree\b", r"angle"):
            errors.append(f"the short-version step ({after[0][0]}) does not offer a choice of up to three angles")

    sources = [(c.WEEKLY, c.method_text(root)), (c.RULES, c.share_part(root)),
               (c.SLACK, c.read(root, c.SLACK)), (c.BLOCKS, c.read(root, c.BLOCKS))]
    for rel, t in sources:
        for ex in c.examples(t):
            opts = "\n".join(c.option_lines(ex)).lower()
            if "slack" in opts and re.search(r"(another tool|other tool|nowhere|teams)", opts):
                errors.append(f"{rel}: a message still asks which tool gets the short version: "
                              + c.flat(ex)[:160])
        asks = c.unnegated_clauses(t, r"(\bask|question)", r"(short message|short version|\bping)",
                                   r"(where|which tool|who needs)")
        if asks:
            errors.append(f"{rel}: an instruction still asks where the short version goes: " + " | ".join(asks[:2]))
    return errors


if __name__ == "__main__":
    c.main(test)
