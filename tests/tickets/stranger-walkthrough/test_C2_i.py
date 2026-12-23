"""C2 (i), round 4 B9: the docs say the system runs only in the Claude app.

The setup guide's Step 1 offers "In Claude Code (the terminal app)" as one
equal way to add the plugin. Everything after it needs the Claude app:
Step 2 opens Projects, Step 3 uses the Scheduled menu, and setup stops
unless the conversation is inside a Claude project. Nothing says so, so a
stranger who installs in Claude Code is stuck at Step 2.

The Claude Code install commands may stay (test_C2_f asks for them). What
counts is that the reader is told, before or at them, that the system has
to run in the Claude app.

Asserts, for README.md and docs/setup-guide.md (HTML comments removed):
 1. in each of them that gives a Claude Code command (`/plugin install`
    or `/plugin marketplace add`), the text from the top of the file to
    the end of the paragraph just after the code block holding the first
    such command has a sentence saying the system needs the Claude app:
    a) "Claude app" (or desktop app, claude.ai) with "only", "need",
       "require", "must", "has to" or "have to", that word not negated
       ("runs only in the Claude app", "setup needs the Claude app"); or
    b) "Claude Code" with a negated run, work, support or have verb
       ("does not run in Claude Code", "Claude Code has no projects"),
       the sentence also naming projects, setup, the system, the digest
       or schedules; or
    c) "Claude Code" with a Claude project (or Projects) and one of the
       words in a), not negated;
 2. when neither file gives a Claude Code command, one of them still has
    such a sentence somewhere.
A Claude project listed as a requirement, or "works from the desktop app",
does not count: neither tells a Claude Code user the route stops there.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

FILES = ("README.md", "docs/setup-guide.md")
CMD = re.compile(r"/plugin (install|marketplace add)\b")
APP = re.compile(r"\bclaude (desktop )?app\b|\bdesktop app\b|\bclaude\.ai\b")
NEED = re.compile(r"\bonly\b|\bneed|\brequir|\bmust\b|\bha(s|ve) to\b")
CC = re.compile(r"\bclaude code\b")
CC_NOT = re.compile(r"(\bnot|n['’]t|\bnever|\bcannot|\bno)\s+(\w+\s+){0,2}?"
                    r"(run|work|support|ha(s|ve)|hold|offer|create|open)\w*\b")
SCOPE = re.compile(r"project|setup|system|digest|schedul")
PROJECT = re.compile(r"\bclaude projects?\b|\bprojects\b")


def need_hit(low):
    return any(not h.negated(low, m.start()) for m in NEED.finditer(low))


def says_app_only(sentence):
    low = sentence.lower()
    if APP.search(low) and need_hit(low):
        return True
    if CC.search(low) and CC_NOT.search(low) and SCOPE.search(low):
        return True
    if CC.search(low) and PROJECT.search(low) and need_hit(low):
        return True
    return False


def region(text):
    """Text from the top to the end of the paragraph after the code block
    holding the first Claude Code command. None when there is no command."""
    m = CMD.search(text)
    if not m:
        return None
    end = m.end()
    lines_after = text[end:].split("\n")
    pos = end
    fence_seen = False
    in_par = False
    # Skip to the code fence that closes the block (when the command sits
    # in one), then through the next paragraph.
    before = text[:m.start()]
    inside_fence = before.count("```") % 2 == 1
    for line in lines_after:
        pos += len(line) + 1
        s = line.strip()
        if inside_fence and not fence_seen:
            if s.startswith("```"):
                fence_seen = True
            continue
        if not in_par:
            if s:
                in_par = True
            continue
        if not s or re.match(r"^(#|---)", s):
            break
    return text[:pos]


problems = []
found_cmd = False
any_sentence = False
for rel in FILES:
    text = h.read(rel)
    if text is None:
        continue
    if any(says_app_only(s) for s in h.sentences(text)):
        any_sentence = True
    reg = region(text)
    if reg is None:
        continue
    found_cmd = True
    if not any(says_app_only(s) for s in h.sentences(reg)):
        problems.append(f"{rel} gives the Claude Code install commands but does not say, before or at them, "
                        "that the system runs only in the Claude app (it needs a Claude project)")
if not found_cmd and not any_sentence:
    problems.append("neither README.md nor docs/setup-guide.md says the system runs only in the Claude app")
h.finish(problems, "the docs say the system runs in the Claude app, before or at the Claude Code commands")
