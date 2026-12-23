"""Shared helpers for the digest-store-format ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network. Every file is read from <pr_root>; a test that needs to write
(test_C10.py) writes only into a temp folder it makes itself.

How the tests read a stored digest (stated in criteria.md):
- A section is the text under a level-2 heading (`## `) up to the next level
  1 or 2 heading. Its name is the heading with emoji, `*` and spaces trimmed,
  compared case-insensitively, so "## 🔍 Follow-up tracker" is "follow-up
  tracker". Divider lines (`---`) are ignored inside a section. The Next week
  watch list also ends at the first divider, or at the What's for us line
  (a line opening with the star emoji), since the closing lines follow it.
- A line "stripped" has its list or table markers, quote markers, bold and
  italic markers, backticks and emoji taken off, then its spaces trimmed.
- A table header row (a table row followed by a `|---|` row) and the `|---|`
  row itself are never content rows.
- A grey line is a line wholly in italic (`*...*` or `_..._`, not bold).
"""
import os
import re
import sys

TEMPLATE = "templates/digest-template-structure.md"
GUIDELINES = "rules/language-guidelines.md"
SKILL = "skills/weekly-digest/SKILL.md"
SCRIPT = "skills/weekly-digest/digest_check.py"
EXAMPLE = "docs/examples/groundline-weekly-digest.md"


class Fail(Exception):
    pass


def main(fn):
    if len(sys.argv) != 2:
        print("usage: python3 test_Cn.py <pr_root>")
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


def read(root, relpath):
    path = os.path.join(root, relpath)
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read {relpath}: {e}")


# ---------------------------------------------------------------- text helpers

EMOJI = re.compile(
    "[\U0001F000-\U0001FAFF☀-➿⬀-⯿←-⇿⌀-⏿"
    "〰〽㊗㊙️‍⃣™ℹⓂ▪-◾]"
)


def has_emoji(s):
    return bool(EMOJI.search(s))


def strip(line):
    """List, table and quote markers, bold, italic, backticks and emoji off."""
    s = EMOJI.sub("", line)
    s = s.strip()
    s = re.sub(r"^(?:>\s*)+", "", s)
    s = re.sub(r"^\|", "", s).strip()
    s = re.sub(r"^[-+*]\s+", "", s)
    s = s.replace("**", "").replace("`", "")
    s = re.sub(r"(?<![A-Za-z0-9])[*_]|[*_](?![A-Za-z0-9])", "", s)
    s = s.strip().strip("|").strip()
    s = s.rstrip("\\").strip()
    return " ".join(s.split())


def is_divider(line):
    return bool(re.fullmatch(r"\s*(?:-{3,}|\*{3,}|_{3,})\s*", line))


def is_table_sep(line):
    return bool(re.fullmatch(r"\s*\|?[\s:|-]*-[\s:|-]*\|?\s*", line)) and "|" in line


def is_grey(line):
    s = line.strip().rstrip("\\").strip()
    return bool(re.fullmatch(r"\*(?!\*)[^*].*[^*]\*|\*[^*]\*|_(?!_).+_", s)) and not s.startswith("**")


def content_lines(lines):
    """Drop blank lines, dividers, table separators and table header rows."""
    out = []
    for i, l in enumerate(lines):
        if not l.strip() or is_divider(l) or is_table_sep(l):
            continue
        nxt = next((x for x in lines[i + 1:] if x.strip()), "")
        if l.strip().startswith("|") and is_table_sep(nxt):
            continue
        out.append(l)
    return out


def heading_name(line):
    m = re.match(r"^(#{1,6})\s+(.*)$", line)
    if not m:
        return None, None
    return len(m.group(1)), " ".join(EMOJI.sub("", m.group(2)).replace("*", "").split()).lower()


def section(text, name, required=True):
    """Lines of the level-2 section whose name holds `name` (lower case)."""
    lines = text.splitlines()
    start = None
    for i, l in enumerate(lines):
        lvl, n = heading_name(l)
        if lvl == 2 and name in n:
            start = i + 1
            break
    if start is None:
        if required:
            raise Fail(f"the example digest has no section '{name}'")
        return None
    out = []
    for l in lines[start:]:
        lvl, _ = heading_name(l)
        if lvl is not None and lvl <= 2:
            break
        if name == "next week watch list" and (is_divider(l) or l.strip().startswith("\U0001F31F")):
            break
        out.append(l)
    return out


def paragraphs(text):
    return [p for p in re.split(r"\n\s*\n", text) if p.strip()]


NEG = re.compile(r"\b(no|not|never|without|none|nor)\b|n't\b", re.I)


# ------------------------------------------------------------- example digest

def example(root):
    return read(root, EXAMPLE)


def title_line(text):
    """The H1 line of the stored digest (the page title)."""
    for l in text.splitlines():
        if re.match(r"^#\s+", l) and "Competitive Intelligence Digest" in l:
            return l
    raise Fail("the example digest has no '# Competitive Intelligence Digest' title line")


def opening_subtitle(text):
    """The first line under the title that is not blank and not a divider."""
    lines = text.splitlines()
    t = title_line(text)
    i = lines.index(t)
    for l in lines[i + 1:]:
        if l.strip() and not is_divider(l):
            return l
    raise Fail("the example digest has no line under its title")


def item_titles(lines):
    """Item titles in a section: a heading (### or deeper), a line opening
    with bold (its first bold span), or a numbered list line. Quote lines
    (callouts) and grey lines are not titles. Returns (raw line, title)."""
    out = []
    for l in lines:
        s = l.strip()
        if not s or s.startswith(">") or is_divider(s) or is_grey(s):
            continue
        m = re.match(r"^#{3,6}\s+(.*)$", s)
        if m:
            out.append((l, m.group(1).strip()))
            continue
        m = re.match(r"^(\d+[.)])\s+(.*)$", s)
        if m:
            out.append((l, s))
            continue
        m = re.match(r"^(?:[-+*]\s+)?\*\*(.+?)\*\*", s)
        if m:
            out.append((l, m.group(1).strip()))
    return out
