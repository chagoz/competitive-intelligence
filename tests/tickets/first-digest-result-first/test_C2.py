"""C2: the result message carries the link and how to share the page once;
for only here, it says the data stays the operator's and can be shared
later.

Reads the Phase 2 step of <repo_root>/skills/weekly-digest/SKILL.md whose
heading names the result (from "## Phase 2" to "## Phase 3"):
- an example message in it (a fenced block or a run of blockquote lines)
  holds "ready", the link (a "link" placeholder, a Markdown link or an
  address), and how to share the page: "•••" (or "three dots") and
  "Share";
- a sentence, read with the next, or an example message in it holds only
  here ("only here", "here in", "in this conversation" or "in the
  conversation"), that the data stays the operator's ("yours", "your own",
  "your data", "belongs to you", "stays with you"), "share" and "later";
- no line of the step asks to share with the team ("share", "team" and
  "?" on one line), the old share question of the result.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

HERE = r"(only here|here in|in (this|the) conversation)"
YOURS = r"(\byours\b|your own|your data|belongs to you|stays? with you)"


def test(root):
    errors = []
    step = c.result_step(root)
    exs = c.examples(step)
    if not any(re.search(r"ready", e, re.I) and re.search(r"(link|\]\(|https?://)", e, re.I)
               and re.search(r"(•••|three dots)", e, re.I) and re.search(r"\bshare\b", e, re.I) for e in exs):
        errors.append("the result step has no example message with 'ready', the link and how to share the page "
                      "once ('•••' or 'three dots', and 'Share')")
    texts = [step] + exs
    if not any(c.any_window(t, HERE, YOURS, r"\bshar", r"\blater\b") for t in texts):
        errors.append("the result step does not say, for only here, that the data stays the operator's and can be "
                      "shared later (only here, 'yours' or 'your data', 'share', 'later' in one sentence with the next)")
    asks = [l.strip() for l in step.splitlines()
            if re.search(r"\bshare\b", l, re.I) and re.search(r"\bteam\b", l, re.I) and "?" in l]
    if asks:
        errors.append("the result step still asks to share with the team: " + " | ".join(a[:160] for a in asks[:3]))
    return errors


if __name__ == "__main__":
    c.main(test)
