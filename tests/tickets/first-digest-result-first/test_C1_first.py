"""C1, first digest: the only question between the pick and the result is
where the digest lives, and that answer confirms the three.

Reads <repo_root>/skills/weekly-digest/SKILL.md (from "### Step 10" to the
end of Phase 3) and rules/operating-rules.md section 11 (from "**Choosing a
read layer.**" to "**Adding an edition on a Claude Artifact.**"):
- an example message (a fenced block or a run of blockquote lines) asks
  where the digest lives with answer options naming Claude Doc, Notion and
  Claude Artifact, and a fourth option keeping it only here ("here" or
  "conversation" on an option line);
- a sentence, read with the next, holds "three", "confirm" and the place
  ("read layer", or "where" with "live"): the answer to where it lives also
  confirms the three;
- a sentence, read with the next, holds "configuration.md", the place
  ("read layer", or "where" with "live") and that it is asked once ("once" but not "at once",
  "remember", "not asked again", "never asked again");
- no clause still says the read layer is asked the first time the operator
  chooses to share ("read layer" with "first time", "chooses to share" or
  "first share", not negated).
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

PLACE = r"(read layer|where\b.*\blives?\b)"


def test(root):
    errors = []
    text = c.after_pick(root) + "\n\n" + c.share_part(root)

    found = False
    for ex in c.examples(text):
        opts = c.option_lines(ex)
        joined = "\n".join(opts)
        if all(x in joined for x in ("Claude Doc", "Notion", "Claude Artifact")) and \
                any(re.search(r"\b(here|conversation)\b", o, re.I) for o in opts):
            found = True
    if not found:
        errors.append("no example message asks where the digest lives with options Claude Doc, Notion, "
                      "Claude Artifact and one keeping it only here (an option line naming 'here' or 'conversation')")

    prose = c.without_examples(text)
    if not c.any_window(prose, r"\bthree\b", r"confirm", PLACE):
        errors.append("no sentence (read with the next) says the answer to where the digest lives also confirms "
                      "the three ('three', 'confirm', and 'read layer' or 'where ... live')")
    if not c.any_window(prose, r"configuration\.md", PLACE,
                        r"((?<!at )\bonce\b|remember|not asked again|never asked again)"):
        errors.append("no sentence (read with the next) says where the digest lives is asked once and kept in "
                      "configuration.md ('configuration.md', the place, and 'once', 'remember' or 'not asked again')")
    late = c.unnegated_clauses(text, r"read layer", r"(first time|chooses? to share|first share)")
    if late:
        errors.append("a clause still asks the read layer only when the operator first chooses to share: "
                      + " | ".join(late[:3]))
    return errors


if __name__ == "__main__":
    c.main(test)
