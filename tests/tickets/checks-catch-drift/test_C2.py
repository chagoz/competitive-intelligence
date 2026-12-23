"""C2: every one-line worded message can be named in a capture, and the check
holds a capture to it.

The one-line worded messages (no bold title line) are found in <pr_root>'s
files by a phrase they hold, never by their whole wording:
 - rules/operating-rules.md, the one-off format hand-over ("one-time copy");
 - rules/operating-rules.md, the edition already on the page ("already on
   your page");
 - templates/slack-message-template.md, the Fixed shape of the short message
   (first line "Competitive Intelligence Digest #[N]");
 - skills/weekly-digest/SKILL.md, the share line kept when the page is already
   shared (first line "Your editions live in"), checked while it is there.
Each is named by the first-words form of criteria.md: `template: <path>,
<first words>`, the words of its first line before the first placeholder or
sentence end (at most six; three or more here).
Asserts, for each block:
 1. A capture naming it, holding the block with every placeholder filled with
    invented words, exits 0 with no FAIL line (M1 included: a message that
    names its template opens with the template's own first line).
 2. The same with one sentence added after its first line exits 1 with a
    FAIL line naming M18.
 3. The same with one paragraph of two sentences added at the end exits 1
    with a FAIL line naming M18. (Two sentences, because a template paragraph
    that is a lone placeholder, such as the short message's 💬 line, may
    stand for any one sentence.)
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

# (file, how the block is found, required)
WANTED = [
    ("rules/operating-rules.md", lambda b: "one-time copy" in " ".join(b), True),
    ("rules/operating-rules.md", lambda b: "already on your page" in " ".join(b), True),
    ("templates/slack-message-template.md",
     lambda b: re.search(r"Competitive Intelligence Digest #\[N\]", h.first_line(b)) is not None, True),
    ("skills/weekly-digest/SKILL.md",
     lambda b: h.plain(h.first_line(b)).startswith("your editions live in"), False),
]
SENTENCE = "It took two minutes to prepare."
PARAGRAPH = "The run also refreshed the Groundline profile page. It took two more minutes."


def test(root, scratch):
    errors, n = [], 0
    for rel, find, required in WANTED:
        found = [b for b in h.fenced_blocks(h.read(root, rel)) if find(b)]
        if not found:
            if required:
                errors.append(f"{rel}: the one-line worded message this test names is not found")
            continue
        block = [l for l in found[0]]
        while block and not block[-1].strip():
            block.pop()
        while block and not block[0].strip():
            block.pop(0)
        title = h.first_words(block[0])
        if len(title.split()) < 3:
            errors.append(f"{rel}: the first line {block[0].strip()!r} gives fewer than three opening words")
            continue
        head = f"## Message 1, template: {rel}, {title}\n\n"
        body = [h.fill(l) for l in block]
        cases = {
            "filled": body,
            "a sentence added": [body[0], SENTENCE] + body[1:],
            "a paragraph added": body + ["", PARAGRAPH],
        }
        for label, lines in cases.items():
            n += 1
            cap = h.write(os.path.join(scratch, f"c2-{n}.md"), head + "\n".join(lines) + "\n")
            what = f"{rel}, {title!r}, {label}"
            if label == "filled":
                errors += h.expect_pass(root, cap, what)
            else:
                errors += h.expect_fail(root, cap, what, ["M18"])
    return errors


if __name__ == "__main__":
    h.main(test)
