#!/usr/bin/env python3
"""Move competitor profiles stored in an older form to the current form.

Usage: python3 scripts/migrate-profiles.py <profiles folder> [--write]

Renames only what the Renamed fields table of docs/data-contract.md names:
frontmatter keys and the Group value, the old section headings, and the
Signal history column Grade in a table's header row. No other line changes,
no line is added or removed, quoting is kept, and a heading keeps its level
and emoji. A profile already in the current form is left byte for byte.

A run calls it at its start, before reading any profile, with --write and
without asking the operator (operating-rules.md section 9, Old names after
an update). Without --write it changes nothing and lists what it would
rename. Prints one line per file (RENAME or RENAMED, the file, the old
names) and a summary. Exit 0 when nothing is left to rename or --write
renamed it, 1 when old names remain without --write, 2 when the folder
cannot be read. Running it twice changes nothing the second time.
"""
import os
import re
import sys

KEYS = {
    "Tier": "Group",
    "Tier rationale": "Group rationale",
    "Latest move on": "Latest signal on",
    "Latest move": "Latest signal",
    "Latest move graded": "Latest signal graded",
}
HEADINGS = {
    "At a glance": "What they are",
    "Changelog since last scan": "What changed",
    "Latest moves": "What changed",
    "What's actually true": "What they actually do",
}
GROUPS = {
    "1": "1 · Direct",
    "2": "2 · Adjacent",
    "3": "3 · Partners and influencers",
    "4": "4 · Emerging and niche",
    "5": "5 · Alternatives",
}
def snake(k):
    return re.sub(r'[^a-z0-9]+', '_', k.lower()).strip('_')


SNAKE_KEYS = {snake(k): k for k in KEYS}
KEY_LINE = re.compile(r'^(\s*)(")?([^":]+?)(")?(\s*:\s*)(.*?)(\r?\n?)$')
HEADING = re.compile(r'^(#{1,6}\s+)((?:[^\w\s#][^\s]*\s+)?)(.+?)(\s*)(\r?\n?)$')


def group_value(value):
    """Return the Group value for an old Tier value, or None when unchanged."""
    q = '"' if value.startswith('"') and value.endswith('"') and len(value) >= 2 else ''
    v = value[1:-1] if q else value
    m = re.match(r'^(?:Tier\s+)?([1-5])(?:\s*(?:·|-|:)\s*(.*))?$', v.strip())
    if not m or (not v.strip().startswith("Tier") and m.group(2)):
        return None
    new = GROUPS[m.group(1)]
    if m.group(2):
        new = "%s · %s" % (m.group(1), m.group(2).strip())
    return q + new + q if new != v else None


def migrate(text):
    lines = text.splitlines(keepends=True)
    out, names = [], []
    in_front = bool(lines) and lines[0].strip() == "---"
    for i, line in enumerate(lines):
        new = line
        if in_front and i > 0 and line.strip() == "---":
            in_front = False
        elif in_front and i > 0:
            m = KEY_LINE.match(line)
            # A key is an old name as written, or the same name in snake_case (docs/data-contract.md), which stays snake_case.
            key = m and (m.group(3) if m.group(3) in KEYS else SNAKE_KEYS.get(m.group(3)))
            if key and (m.group(2) or '') == (m.group(4) or ''):
                value = m.group(6)
                if key == "Tier":
                    gv = group_value(value)
                    if gv is not None:
                        value = gv
                        if m.group(2) and not value.startswith('"'):
                            value = '"%s"' % value  # a quoted store keeps its values quoted once a number turns into a name
                q = m.group(2) or ''
                newkey = KEYS[key] if m.group(3) == key else snake(KEYS[key])
                new = m.group(1) + q + newkey + q + m.group(5) + value + m.group(7)
                names.append(key)
        else:
            h = HEADING.match(line)
            if h and h.group(3) in HEADINGS:
                new = h.group(1) + h.group(2) + HEADINGS[h.group(3)] + h.group(4) + h.group(5)
                names.append(h.group(3))
            elif line.lstrip().startswith("|") and i + 1 < len(lines) and re.match(r'^\s*\|[\s:|-]+\|\s*$', lines[i + 1]):
                cells = line.split("|")
                changed = False
                for j, c in enumerate(cells):
                    if c.strip() == "Grade":
                        cells[j] = c.replace("Grade", "Talk/Implement")
                        changed = True
                if changed:
                    new = "|".join(cells)
                    names.append("Grade")
        out.append(new)
    return "".join(out), names


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    write = "--write" in argv
    if len(args) != 1 or not os.path.isdir(args[0]):
        print("Usage: python3 scripts/migrate-profiles.py <profiles folder> [--write]")
        return 2
    folder = args[0]
    left = 0
    for fn in sorted(os.listdir(folder)):
        if not fn.endswith(".md"):
            continue
        path = os.path.join(folder, fn)
        try:
            with open(path, encoding="utf-8", newline="") as f:
                text = f.read()
        except OSError as e:
            print("CANNOT READ %s: %s" % (fn, e))
            return 2
        new, names = migrate(text)
        if new == text:
            continue
        uniq = ", ".join(dict.fromkeys(names))
        if write:
            with open(path, "w", encoding="utf-8", newline="") as f:
                f.write(new)
            print("RENAMED %s: %s" % (fn, uniq))
        else:
            print("RENAME %s: %s" % (fn, uniq))
            left += 1
    if write:
        print("Done: every profile is in the current form.")
        return 0
    print("%d profile(s) to rename. Run again with --write." % left if left else "Every profile is in the current form.")
    return 1 if left else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
