"""Shared helpers for the run-after-pick-docs tests. Not a test.

Standard library only, no network. Every helper only reads files under the
pull request root given as argv[1].

How the tests find things (stated in criteria.md, Reading chosen):
- A unit is a paragraph, a list item, a table row, a heading or a whole
  fenced block, with the heading it sits under. HTML comments are removed
  and Markdown emphasis and link targets are flattened before reading.
- The docs are README.md and every docs/*.md except docs/history.md (the
  change history, which quotes old claims on purpose) and docs/checks.md
  (how the repository gate works, not how a run works).
"""
import glob
import os
import re
import sys

NEG = re.compile(r"(\bnot\b|n['’]t\b|\bnever\b|\bno\b|\bno longer\b|\bcannot\b|\bwithout\b|\binstead of\b)")
SKIP_DOCS = {"docs/history.md", "docs/checks.md"}


class Fail(Exception):
    pass


def root():
    if len(sys.argv) != 2 or not os.path.isdir(sys.argv[1]):
        print("FAIL usage: test_Cn.py <pr_root>")
        sys.exit(1)
    return os.path.realpath(sys.argv[1])


def read(rel, required=True):
    path = os.path.join(root(), rel)
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError) as e:
        if required:
            raise Fail(f"cannot read {rel}: {e}")
        return None
    return re.sub(r"<!--.*?(-->|$)", "", text, flags=re.S)


def docs():
    """[(rel, text)] for README.md and docs/*.md, minus SKIP_DOCS."""
    base = root()
    rels = ["README.md"] + sorted(
        os.path.relpath(p, base) for p in glob.glob(os.path.join(base, "docs", "*.md")))
    out = []
    for rel in rels:
        if rel in SKIP_DOCS:
            continue
        text = read(rel, required=(rel == "README.md"))
        if text is not None:
            out.append((rel, text))
    return out


def flat(s):
    s = re.sub(r"\]\([^)]*\)", "]", s)
    s = s.replace("**", "").replace("__", "")
    return " ".join(s.split())


def units(text):
    """[(heading, kind, text)]: kind is 'heading', 'fence' (raw) or 'text'
    (flattened)."""
    out, heading, cur, fence = [], "", [], None

    def close():
        if cur:
            out.append((heading, "text", flat(" ".join(cur))))
            cur.clear()

    for line in text.splitlines():
        s = line.strip()
        if fence is not None:
            if s.startswith("```"):
                out.append((heading, "fence", "\n".join(fence)))
                fence = None
            else:
                fence.append(line)
            continue
        if s.startswith("```"):
            close()
            fence = []
            continue
        if not s or re.fullmatch(r"-{3,}|\*{3,}", s):
            close()
            continue
        m = re.match(r"^#+\s+(.*)$", s)
        if m:
            close()
            heading = flat(m.group(1).strip())
            out.append((heading, "heading", heading))
            continue
        if re.match(r"^([-*+]|\d+\.)\s|^\|", s):
            close()
        cur.append(s)
    close()
    return out


def text_units(text):
    return [(h, t) for h, k, t in units(text) if k == "text"]


def sentences(block):
    return [s.strip() for s in re.split(r"(?<=[.!?:;])\s+(?=[A-Z`*_(\[\"“])", block) if s.strip()]


def negated(low, start, words=4):
    """True when one of the few words just before position start negates."""
    before = re.split(r"[,;:.()\[\]|]", low[:start])[-1]
    tail = " ".join(before.split()[-words:])
    return bool(NEG.search(tail))


def cells(row):
    """The cells of a Markdown table row, flattened."""
    return [c.strip() for c in row.strip().strip("|").split("|")]


def finish(fn):
    try:
        problems = fn() or []
    except Fail as e:
        problems = [str(e)]
    if problems:
        print("FAIL\n- " + "\n- ".join(problems))
        sys.exit(1)
    print("PASS")
    sys.exit(0)
