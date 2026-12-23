"""Shared helpers for the reply-rule-in-system ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. Files are only read from <pr_root>; nothing is written.
How things are found is stated in criteria.md, Reading chosen.
"""
import os
import re
import sys

SKILL = "skills/reply-rule/SKILL.md"
OLD_TEMPLATE = "templates/claude-md-reply-rule.md"
OPS = "rules/operating-rules.md"
LANG = "rules/language-guidelines.md"
GUIDE = "docs/using-the-system.md"
HISTORY = "docs/history.md"

BOLD_TITLE = re.compile(r"^\*\*[^*\n]+\.\*\*")
# A sentence that tells something to be written (criteria.md, Reading chosen).
WRITE_VERB = re.compile(r"\b(writes?|writing|written|wrote|creates?|creating|created|updates?|updating|updated|"
                        r"up to date|in place|adds?|adding|added|puts?|replaces?|replacing|replaced)\b", re.I)
NEGATION = re.compile(r"\b(no|not|never|nothing|none|earlier|as it is)\b|n't\b", re.I)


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


def path(root, rel):
    return os.path.join(root, rel)


def read(root, rel):
    try:
        with open(path(root, rel), encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read {rel}: {e}")


def words(s):
    """Lowercase words for loose comparison: markdown, quotes and punctuation dropped."""
    s = s.replace("\u2019", "'").replace("\u2018", "'")
    s = re.sub(r"[*_`>\\\"]", " ", s)
    s = re.sub(r"[^\w']+", " ", s.lower())
    return " ".join(s.split())


def strip_lead(line):
    return re.sub(r"^[\s>\-*_\"']+", "", line)


def sentences(text):
    """Sentences: split at line ends and after . ! ? followed by space."""
    out = []
    for line in text.splitlines():
        for s in re.split(r"(?<=[.!?])\s+", line):
            if s.strip():
                out.append(s.strip())
    return out


def tells_to_write(sentence):
    """True when the sentence names a write verb and no negation (criteria.md)."""
    return bool(WRITE_VERB.search(sentence)) and not NEGATION.search(sentence)


def _unquote(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] == '"':
        inner = v[1:-1]
        return re.sub(r'\\(["\\/nt])', lambda m: {"n": "\n", "t": "\t"}.get(m.group(1), m.group(1)), inner)
    if len(v) >= 2 and v[0] == v[-1] == "'":
        return v[1:-1].replace("''", "'")
    return v


def frontmatter(text, rel):
    """(fields dict, body) from a leading --- block. Handles plain, quoted and > or | block values."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise Fail(f"{rel} does not open with a --- frontmatter block")
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        raise Fail(f"{rel}: the frontmatter block is not closed with ---")
    fields, i = {}, 1
    while i < end:
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", lines[i])
        if not m:
            i += 1
            continue
        key, val = m.group(1), m.group(2)
        if re.match(r"^[>|][+-]?\s*$", val):
            fold = val.startswith(">")
            j, parts = i + 1, []
            while j < end and (not lines[j].strip() or lines[j].startswith((" ", "\t"))):
                parts.append(lines[j].strip())
                j += 1
            fields[key] = (" " if fold else "\n").join(p for p in parts if p) if fold else "\n".join(parts).strip()
            i = j
            continue
        j = i + 1
        while j < end and lines[j].startswith((" ", "\t")) and not re.match(r"^[A-Za-z_][\w-]*:", lines[j]):
            val += " " + lines[j].strip()
            j += 1
        fields[key] = _unquote(val)
        i = j
    return fields, "\n".join(lines[end + 1:])


def section(text, start, rel):
    """Lines from the heading starting `start` to the next `## ` heading."""
    lines = text.splitlines()
    s = next((i for i, l in enumerate(lines) if l.startswith(start)), None)
    if s is None:
        raise Fail(f"{rel} has no heading starting '{start}'")
    e = next((i for i in range(s + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return lines[s:e]


def paragraph(lines, opener):
    """The paragraph opening with `opener`, up to the next bold-titled line or heading, or None."""
    for i, l in enumerate(lines):
        if l.strip().startswith(opener):
            out = [l]
            for m in lines[i + 1:]:
                if BOLD_TITLE.match(m.strip()) or m.startswith("#"):
                    break
                out.append(m)
            return "\n".join(out)
    return None


def text_files(root, dirs):
    """(rel path, text) of every readable text file under the given folders."""
    for d in dirs:
        base = path(root, d)
        for dp, dn, fn in os.walk(base):
            dn[:] = sorted(x for x in dn if not x.startswith(".") and x != "__pycache__")
            for name in sorted(fn):
                p = os.path.join(dp, name)
                try:
                    with open(p, encoding="utf-8") as f:
                        yield os.path.relpath(p, root), f.read()
                except (OSError, UnicodeDecodeError):
                    continue
