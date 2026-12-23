"""Shared helpers for the digest-builds-folder tests. Not a test.

Standard library only, no network. Every helper reads files under the pull
request root given as argv[1]; nothing is written.

How the tests find things (stated in criteria.md, Reading chosen):
- A block is a paragraph (split on blank lines), a list item or a table row.
  Headings are their own block.
- The build passage of the weekly digest is a block of
  skills/weekly-digest/SKILL.md holding a build word (build, builds,
  building, create, creates, creating) and the data folder,
  configuration.md or "what is missing". A build word counts only when it
  is not negated ("never builds" is no build). Its region is that block plus
  the next four blocks of the same section (up to the next heading). A rule
  may be written anywhere in the region, so the builder phrases it freely.
"""
import os
import re
import sys

WEEKLY = "skills/weekly-digest/SKILL.md"
SETUP = "skills/ci-system-setup/SKILL.md"
GUIDE = "docs/setup-guide.md"
CONTRACT = "docs/data-contract.md"
FAQ = "docs/faq.md"

# The paths setup Phase 2 Part A shows in its plan (the folder list).
PLAN_NAMES = ["profiles/", "stories/", "outputs/weekly/", "outputs/flash/", "outputs/monthly/",
              "outputs/missions/", "outputs/slack/", "evidence-registry.csv", "employee-list.csv",
              "digest-impact.csv", "digest-actions.csv", "read-layer-addresses.csv", "topic-log.csv"]

BUILD = re.compile(r"\b(build|builds|building|create|creates|creating)\b", re.I)
FOLDER = re.compile(r"data folder|configuration\.md|what is missing|the missing (parts|files|stores)", re.I)
DOCS = {
    "about-us": re.compile(r"about-us(\.md)?|\babout us\b", re.I),
    "competitor-list": re.compile(r"competitor-list(\.md)?|\bcompetitor list\b", re.I),
    "watch-list": re.compile(r"watch-list(\.md)?|\bwatch list\b", re.I),
    "voice": re.compile(r"voice\.md|\bvoice\b", re.I),
}
FOUR = re.compile(r"\b(four|4|all)\b[^.\n]{0,40}\b(documents|docs|files|setup files|content documents)\b"
                  r"|\bsetup['’]s\s+(four\s+|content\s+)?(documents|docs|files)\b"
                  r"|\bsetup\s+(documents|docs|files)\b", re.I)
# The three documents setup Step 0 checks; voice.md may be empty or missing
# (weekly-digest Phase 2 Step 1), so it is never required.
CORE = ("about-us", "competitor-list", "watch-list")

NEG = re.compile(r"(\bnot\b|n['’]t\b|\bnever\b|\bno longer\b|\bcannot\b|\bno need to\b|\bwithout\b)")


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
    if rel.endswith(".md"):
        text = strip_comments(text)
    return text


def strip_comments(text):
    """Markdown without its HTML comments, which a reader never sees."""
    return re.sub(r"<!--.*?(-->|$)", "", text, flags=re.S)


def flat(s):
    s = re.sub(r"\]\([^)]*\)", "]", s)
    s = s.replace("**", "").replace("__", "")
    return " ".join(s.split())


def blocks(text):
    """[(heading, block)] in order: paragraphs, list items and table rows,
    each with the nearest heading above it. Fenced code is kept with its
    block."""
    out = []
    heading = ""
    for para in re.split(r"\n\s*\n", text):
        cur = []
        for line in para.splitlines():
            s = line.strip()
            if re.match(r"^#+\s", s):
                if cur:
                    out.append((heading, flat(" ".join(cur))))
                    cur = []
                heading = s.lstrip("#").strip()
                out.append((heading, flat(s)))
                continue
            if re.match(r"^([-*+]|\d+\.)\s|^\|", s) and cur:
                out.append((heading, flat(" ".join(cur))))
                cur = []
            cur.append(s)
        if cur:
            out.append((heading, flat(" ".join(cur))))
    return [b for b in out if b[1].strip()]


def build_regions(text):
    """Each build passage of the weekly digest with its region (see module doc)."""
    bl = blocks(text)
    out = []
    for i, (head, b) in enumerate(bl):
        if b.startswith("#"):
            continue
        low = b.lower()
        if FOLDER.search(b) and any(not negated(low, m.start()) for m in BUILD.finditer(low)):
            region = [b]
            for h2, nb in bl[i + 1:i + 5]:
                if nb.startswith("#") or h2 != head:
                    break
                region.append(nb)
            out.append((head, " ".join(region)))
    return out


def names_four(text):
    """True when text names setup's documents: the word four (or all) next to
    documents or files, setup's documents or setup documents, or
    about-us, competitor-list and watch-list each by name (voice optional)."""
    return bool(FOUR.search(text)) or all(DOCS[k].search(text) for k in CORE)


def negated(low, start, words=4):
    """True when one of the few words just before position start, inside the
    same clause, negates what starts there."""
    before = re.split(r"[,;:.()\[\]|]", low[:start])[-1]
    tail = " ".join(before.split()[-words:])
    return bool(NEG.search(tail))


def sentences(block):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z`*_(\[])", block) if s.strip()]


def section(text, heading_re):
    """The body under the first heading matching heading_re, up to the next
    heading of the same or a higher level. None when absent."""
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


def plan_owners():
    """(file, block) for every block under skills/, rules/ and templates/,
    and in docs/data-contract.md, that lists seven or more of the plan's
    paths: a copy of the folder list."""
    r = root()
    out = []
    for _, b in blocks(read(CONTRACT, required=False) or ""):
        if sum(1 for n in PLAN_NAMES if n in b) >= 7:
            out.append((CONTRACT, b))
    for top in ("skills", "rules", "templates"):
        for dirpath, _, files in os.walk(os.path.join(r, top)):
            for fn in sorted(files):
                if not fn.endswith(".md"):
                    continue
                rel = os.path.relpath(os.path.join(dirpath, fn), r)
                text = read(rel, required=False) or ""
                for _, b in blocks(text):
                    if sum(1 for n in PLAN_NAMES if n in b) >= 7:
                        out.append((rel, b))
    return out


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
