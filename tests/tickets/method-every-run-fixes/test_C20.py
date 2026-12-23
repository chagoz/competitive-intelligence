"""C20 (S14): engagement analytics is out of the weekly run until posting is
automated. SKILL.md has no step that searches the channel and logs
reactions after the post; it may keep a one-line note that analytics waits
for automated posting.

Reads <pr_root>/skills/weekly-digest/SKILL.md:
- no sentence or list item searches the channel for the post: "search"
  with "channel" or "slack", and "post";
- no sentence or list item pulls or logs reactions: "reaction" with
  "pull", "log", "count" or "tracker";
- no sentence logs to the Digest Impact Tracker ("impact tracker" with
  "log");
- under a heading that names analytics, no numbered step;
- no sentence, the frontmatter description included, says the skill logs
  analytics after posting ("log" with "analytics" and "post"), unless it
  says analytics waits ("wait", "until", "automat", "not", "no longer").
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

WAITS = re.compile(r"\bwait|\buntil\b|automat|\bnot\b|no longer|n't")


def sentences(s):
    out = []
    for line in s.splitlines():
        out += [x.lower() for x in re.split(r"(?<=[.!?])\s+", " ".join(line.split())) if x]
    return out


def main():
    if len(sys.argv) != 2:
        print("usage: test_C20.py <pr_root>")
        return 1
    path = os.path.join(sys.argv[1], "skills", "weekly-digest", "SKILL.md")
    try:
        text = open(path, encoding="utf-8").read()
    except OSError as e:
        print(f"FAIL: cannot read {path}: {e}")
        return 1
    errors = []
    for s in sentences(text):
        if "search" in s and re.search(r"channel|slack", s) and "post" in s and not WAITS.search(s):
            errors.append(f"SKILL.md still searches the channel for the post: '{s[:160]}'")
        if "reaction" in s and re.search(r"\bpull|\blog|\bcount|tracker", s) and not WAITS.search(s):
            errors.append(f"SKILL.md still pulls or logs reactions: '{s[:160]}'")
        if "impact tracker" in s and re.search(r"\blog", s) and not WAITS.search(s):
            errors.append(f"SKILL.md still logs to the Digest Impact Tracker: '{s[:160]}'")
        m = re.search(r"\blogs? analytics|\blogging analytics|analytics (is |are )?logged", s)
        if m and "post" in s and not WAITS.search(s):
            errors.append(f"SKILL.md still says the skill logs analytics after posting: '...{s[max(0, m.start() - 60):m.end() + 40]}...'")
    for m in re.finditer(r"(?m)^(#{2,4}) [^\n]*analytics[^\n]*\n", text, re.I):
        level = len(m.group(1))
        rest = text[m.end():]
        end = re.search(r"(?m)^#{1,%d} |^---\s*$" % level, rest)
        body = rest[:end.start()] if end else rest
        if re.search(r"(?m)^\s*\d+\.\s", body):
            errors.append(f"SKILL.md still has numbered analytics steps under '{m.group(0).strip()}'")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
