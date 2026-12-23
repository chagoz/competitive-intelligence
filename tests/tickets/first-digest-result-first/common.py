"""Shared helpers for the first-digest-result-first ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, read only: every file is read from <repo_root>, nothing is
written. Every company name used is invented (Claimwise, Example Pay).
"""
import os
import re
import sys

WEEKLY = "skills/weekly-digest/SKILL.md"
RULES = "rules/operating-rules.md"
SETUP = "skills/ci-system-setup/SKILL.md"
SLACK = "templates/slack-message-template.md"
BLOCKS = "templates/operator-message-blocks.md"

NEG = re.compile(r"\b(no|not|never|none|nothing|without|nor|cannot|instead of)\b|n't\b", re.I)


class Fail(Exception):
    pass


def main(fn):
    if len(sys.argv) != 2:
        print("usage: python3 test_Cn.py <repo_root>")
        sys.exit(1)
    root = os.path.realpath(sys.argv[1])
    try:
        errors = fn(root) or []
    except Fail as e:
        errors = [str(e)]
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        sys.exit(1)
    print("PASS")
    sys.exit(0)


def read(root, rel):
    try:
        with open(os.path.join(root, rel), encoding="utf-8") as f:
            return f.read().replace("\u2019", "'").replace("\ufe0f", "")
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read {rel}: {e}")


def flat(s):
    return " ".join(s.split())


def sentences(s):
    """Sentences of s, markdown kept, split at . ! ? followed by a space, and at a
    line break between list items or paragraphs."""
    out = []
    for para in re.split(r"\n\s*\n|\n(?=\s*(?:[-*>]|\d+\.)\s)", s):
        out += [x for x in re.split(r"(?<=[.!?])\s+", flat(para)) if x.strip()]
    return out


def windows(s, n=2):
    """Each sentence with the n-1 sentences after it, lower-cased, markdown
    emphasis removed."""
    ss = [re.sub(r"[*_`]", "", x) for x in sentences(s)]
    return [" ".join(ss[i:i + n]).lower() for i in range(len(ss))]


def negated(text):
    return bool(NEG.search(text))


def clauses(sentence):
    """The clauses of a sentence, split at , ; : ( ) and dashes."""
    return [k for k in re.split(r"[,;:()\u2014]|\s-\s", sentence) if k.strip()]


def section(text, start, end=None):
    """Text from the first line matching regex start up to (not including) the first
    later line matching regex end, or the end of text. None when start is missing."""
    m = re.search(start, text, re.M)
    if not m:
        return None
    rest = text[m.start():]
    first = rest.find("\n") + 1 if "\n" in rest else len(rest)
    if end:
        e = re.search(end, rest[first:], re.M)
        if e:
            return rest[:first + e.start()]
    return rest


def need(text, start, end, rel, what):
    s = section(text, start, end)
    if s is None:
        raise Fail(f"{rel}: cannot find {what} (a line matching {start!r})")
    return s


def without_examples(s):
    """s with its fenced blocks removed, so prose alone is read."""
    return re.sub(r"^\s*```.*?^\s*```[ \t]*$", "", s, flags=re.M | re.S)


def examples(s):
    """Example messages in s: each fenced block (not code in a named language) and each
    run of blockquote lines, as text with the markers removed."""
    out = []
    for m in re.finditer(r"^\s*```(\w*)[ \t]*\n(.*?)^\s*```", s, re.M | re.S):
        if m.group(1).lower() in ("", "markdown", "md", "text"):
            out.append(m.group(2))
    cur = []
    for line in s.splitlines() + [""]:
        if line.lstrip().startswith(">"):
            cur.append(re.sub(r"^\s*>\s?", "", line))
        elif cur:
            out.append("\n".join(cur))
            cur = []
    return out


# ---- the parts of the files the ticket changes ----------------------------

def weekly(root):
    return read(root, WEEKLY)


def method_text(root):
    """The weekly skill's text before its check script."""
    w = weekly(root)
    m = re.search(r"^## Check script", w, re.M)
    return w[:m.start()] if m else w


def step10(root):
    return need(weekly(root), r"^### Step 10\b", r"^## Phase 2", WEEKLY, "Phase 1 Step 10")


def phase2(root):
    return need(weekly(root), r"^## Phase 2", r"^## Phase 3", WEEKLY, "Phase 2")


def phase3(root):
    return need(weekly(root), r"^## Phase 3", r"^## (Analytics|Gotchas|Check script)", WEEKLY, "Phase 3")


def after_pick(root):
    """Phase 1 Step 10 to the end of Phase 3: everything between the pick and the
    set-up-today message."""
    return need(weekly(root), r"^### Step 10\b", r"^## (Analytics|Gotchas|Check script)", WEEKLY,
                "Phase 1 Step 10 to the end of Phase 3")


def share_part(root):
    """operating-rules.md section 11 from Choosing a read layer to Adding an edition on a
    Claude Artifact: Choosing a read layer, After the pick, Sharing a Claude page."""
    r = read(root, RULES)
    return need(r, r"^\*\*Choosing a read layer\.\*\*", r"^\*\*Adding an edition on a Claude Artifact\.\*\*",
                RULES, "Choosing a read layer in section 11")


def steps(text):
    """[(heading line, start offset, body)] for each '## ' or '### ' heading of text."""
    fences = [(m.start(), m.end()) for m in re.finditer(r"^\s*```.*?^\s*```[ \t]*$", text, re.M | re.S)]
    hs = [(m.group(0), m.start()) for m in re.finditer(r"^#{2,3}\s.*$", text, re.M)
          if not any(a <= m.start() < b for a, b in fences)]
    out = []
    for i, (h, s) in enumerate(hs):
        e = hs[i + 1][1] if i + 1 < len(hs) else len(text)
        out.append((h, s, text[s:e]))
    return out


def result_step(root):
    """The Phase 2 step whose heading names the result."""
    for h, _, body in steps(phase2(root)):
        if "result" in h.lower():
            return body
    raise Fail(f"{WEEKLY}: Phase 2 has no step whose heading names the result")


def any_window(text, *groups, n=2):
    """The first window (a sentence with the next) holding at least one term of each
    group (each group a regex), or None."""
    for w in windows(text, n):
        if all(re.search(g, w) for g in groups):
            return w
    return None


def unnegated_clauses(text, *groups):
    """Clauses of text that hold one term of each group (regexes, lower case) and no
    negation: an instruction still given."""
    hits = []
    for s in sentences(without_examples(text)):
        s2 = re.sub(r"[*_`]", "", s)
        for k in clauses(s2):
            kl = k.lower()
            if all(re.search(g, kl) for g in groups) and not negated(k):
                hits.append(s2.strip()[:200])
    return hits


def option_lines(block):
    """Lines of an example message that hold an answer option: '**A.** label', '- **A.** label',
    '**A. label**', or a Next line with letters."""
    return [l for l in block.splitlines()
            if re.search(r"\*\*[A-H]\.\*\*|\*\*[A-H]\.\s|^\s*-?\s*[A-H]\.\s|\bNext\b", l)]
