"""C2: no run or setup writes CLAUDE.md any more.

Asserts:
 1. templates/claude-md-reply-rule.md is gone, and no file under rules/,
    skills/, templates/ or docs/ (other than docs/history.md) names
    "claude-md-reply-rule".
 2. No sentence in a file under skills/ or rules/ tells something to be
    written: a sentence naming "CLAUDE.md" with a write verb, or a sentence
    holding no negation word, or any sentence naming "reply rule" with "in
    place" (criteria.md, Reading chosen).
 3. rules/operating-rules.md section 11 has a "**Reply rule.**" paragraph
    that names "skills/reply-rule", says the system writes no file for it,
    and has a sentence naming "CLAUDE.md" with "earlier" and "as it is".
 4. Section 12's "**Which runs check.**" paragraph does not mention the
    reply rule.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

NO_FILE = re.compile(r"\bno files?\b", re.I)
IN_PLACE = re.compile(r"\bin place\b", re.I)
REPLY_RULE = re.compile(r"\breply rule\b", re.I)


def run(root):
    errors = []
    if os.path.exists(h.path(root, h.OLD_TEMPLATE)):
        errors.append(f"{h.OLD_TEMPLATE} still exists")
    for rel, text in h.text_files(root, ["rules", "skills", "templates", "docs"]):
        if os.path.normpath(rel) != os.path.normpath(h.HISTORY) and "claude-md-reply-rule" in text:
            errors.append(f"{rel} names claude-md-reply-rule")
    for rel, text in h.text_files(root, ["skills", "rules"]):
        for s in h.sentences(text):
            if ("CLAUDE.md" in s and h.tells_to_write(s)) or (
                    REPLY_RULE.search(s) and IN_PLACE.search(s)):
                errors.append(f"{rel} still tells a run or setup to write CLAUDE.md: {s[:160]!r}")
    ops = h.read(root, h.OPS)
    p = h.paragraph(h.section(ops, "## 11.", h.OPS), "**Reply rule.**")
    if p is None:
        errors.append(f"{h.OPS}: section 11 has no paragraph starting '**Reply rule.**'")
    else:
        if "skills/reply-rule" not in p:
            errors.append(f"{h.OPS}: the Reply rule paragraph does not name skills/reply-rule")
        if not NO_FILE.search(p):
            errors.append(f"{h.OPS}: the Reply rule paragraph does not say the system writes no file for it")
        if not any("CLAUDE.md" in s and re.search(r"\bearlier\b", s, re.I) and re.search(r"\bas it is\b", s, re.I)
                   for s in h.sentences(p)):
            errors.append(f"{h.OPS}: the Reply rule paragraph does not say a CLAUDE.md an earlier version wrote "
                          "is left as it is (one sentence with 'CLAUDE.md', 'earlier' and 'as it is')")
    w = h.paragraph(h.section(ops, "## 12.", h.OPS), "**Which runs check.**")
    if w is None:
        errors.append(f"{h.OPS}: section 12 has no '**Which runs check.**' paragraph")
    elif REPLY_RULE.search(w):
        errors.append(f"{h.OPS}: section 12's Which runs check paragraph still mentions the reply rule")
    return errors


if __name__ == "__main__":
    h.main(run)
