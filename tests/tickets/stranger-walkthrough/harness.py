"""Shared helpers for the stranger-walkthrough tests. Not a test.

Standard library only, no network. Every helper reads files under the
pull request root given as argv[1].
"""
import os
import re
import sys


def root():
    if len(sys.argv) < 2 or not os.path.isdir(sys.argv[1]):
        print("FAIL usage: test_Cn.py <pr_root>")
        sys.exit(1)
    return sys.argv[1]


def read(rel):
    path = os.path.join(root(), rel)
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if rel.endswith(".md"):
        text = strip_comments(text)
    return text


def strip_comments(text):
    """Markdown without its HTML comments, which a reader never sees."""
    return re.sub(r"<!--.*?(-->|$)", "", text, flags=re.S)


NEG = re.compile(r"(\bnot\b|n['’]t\b|\bnever\b|\bno longer\b|\bcannot\b|\bno need to\b)")


def negated(low, start, words=3):
    """True when one of the few words just before position start, inside
    the same clause, negates what starts there ("does not ask", "never
    asks", "cannot resume", "no longer proposes")."""
    before = re.split(r"[,;:.()\[\]]", low[:start])[-1]
    tail = " ".join(before.split()[-words:])
    return bool(NEG.search(tail))


def all_negated(low, pattern):
    """True when pattern occurs in low and every occurrence is negated."""
    hits = list(re.finditer(pattern, low))
    return bool(hits) and all(negated(low, m.start()) for m in hits)


def plain(text):
    """Text without bold, italics markers and link targets, spaces folded."""
    text = re.sub(r"\]\([^)]*\)", "]", text)
    text = text.replace("**", "").replace("__", "")
    return re.sub(r"[ \t]+", " ", text)


def paragraphs(text):
    """Blocks split on blank lines, list items and table rows each their own."""
    out = []
    for block in re.split(r"\n\s*\n", text):
        cur = []
        for line in block.splitlines():
            s = line.strip()
            if re.match(r"^([-*+]|\d+\.)\s|^\||^#", s) and cur:
                out.append(" ".join(cur))
                cur = []
            cur.append(s)
        if cur:
            out.append(" ".join(cur))
    return [p for p in out if p.strip()]


def sentences(text):
    """Sentences: paragraphs split after . ! ? and on table cell bars."""
    out = []
    for p in paragraphs(plain(text)):
        for cell in p.split("|"):
            for s in re.split(r"(?<=[.!?])\s+(?=[A-Z`*_(\[])", cell):
                if s.strip():
                    out.append(s.strip())
    return out


def section(text, heading_re):
    """The body under the first markdown heading matching heading_re, up to
    the next heading of the same or a higher level. None when absent."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        m = re.match(r"^(#+)\s+(.*)$", line)
        if m and re.search(heading_re, m.group(2), re.I):
            level = len(m.group(1))
            body = []
            for nxt in lines[i + 1:]:
                n = re.match(r"^(#+)\s", nxt)
                if n and len(n.group(1)) <= level:
                    break
                body.append(nxt)
            return "\n".join(body)
    return None


def finish(problems, ok_msg):
    if problems:
        for p in problems:
            print("FAIL " + p)
        sys.exit(1)
    print("PASS " + ok_msg)
    sys.exit(0)
