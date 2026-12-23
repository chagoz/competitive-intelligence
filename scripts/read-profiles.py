#!/usr/bin/env python3
"""Print the parts of each competitor profile that a run reads, and nothing else.

Usage: python3 scripts/read-profiles.py <profiles folder> --run weekly|flash|monthly|mission
           [--only <identifier>[,<identifier>...]] [--rules <operating-rules.md>]

Every run reads competitor profiles the same way: the parts named for its run
and the competitor's group in the profile reading map, `operating-rules.md`
section 11, Reading profiles. That table owns the map. This script reads it
from the rules file, so a change to the map needs no change here.

The profiles folder is the Competitor Profiles location from the Data table in
configuration.md (by default `profiles/` in the data folder). A mission names
the competitors it touches with --only; the other runs read every profile.

Output, in a fixed order: profiles by group, then threat score high to low, then
identifier. Under each profile, its parts in the map's order, then one line
naming the parts the map asks for that the profile does not have, so no gap
is silent. The last line counts profiles, parts and characters printed.

Exit code 0 when it printed, 2 when it cannot run (no map, no folder, unknown
run): then read the same parts by their headings, as the map says.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RUN_COLUMNS = {"weekly": "Weekly and flash", "flash": "Weekly and flash", "monthly": "Monthly", "mission": "Mission"}


def fail(msg):
    print(f"CANNOT READ: {msg}. Read the parts of the profile reading map by their headings instead.")
    sys.exit(2)


def norm(text):
    """Heading text without markup, emoji or case: '## 🔧 What's actually true' -> 'whats actually true'."""
    text = re.sub(r"[*_`#]", "", text)
    text = text.replace("’", "'")
    return re.sub(r"[^a-z0-9 ]", "", text.lower()).strip()


def read_map(rules_path):
    """Return [(part, [(kind, name)], {column: value})] from the Reading profiles table."""
    try:
        text = open(rules_path, encoding="utf-8").read()
    except OSError:
        fail(f"no rules file at {rules_path}")
    part = text.split("**Reading profiles.**", 1)
    if len(part) < 2:
        fail("no Reading profiles section in the rules file")
    rows, header = [], None
    for line in part[1].splitlines():
        s = line.strip()
        if not s.startswith("|"):
            if header and rows:
                break
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if set("".join(cells)) <= set("-: "):
            continue
        if header is None:
            header = cells
            continue
        found = []
        for alt in cells[1].split(" or "):
            alt = alt.strip().strip("`")
            m = re.match(r"(heading marked|heading|callout|bold line|frontmatter|opening)\s*(.*)$", alt)
            if not m:
                fail(f"the map row {cells[0]!r} has a Found as value the script does not know: {alt!r}")
            name = m.group(2).strip() if m.group(1) == "heading marked" else norm(m.group(2))
            found.append((m.group(1), name))
        rows.append((cells[0], found, dict(zip(header, cells))))
    if not header or not rows:
        fail("the Reading profiles table is empty")
    for col in set(RUN_COLUMNS.values()):
        if col not in header:
            fail(f"the Reading profiles table has no {col} column")
    return rows


def split_frontmatter(text):
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end != -1:
            return text[4:end].strip("\n"), text[end + 4:].lstrip("\n")
    return "", text


def field(front, *names):
    for line in front.splitlines():
        m = re.match(r'\s*"?([^":]+)"?\s*:\s*(.*)$', line)
        if m and re.sub(r"[ _]", "", m.group(1).lower()) in names:
            return m.group(2).strip().strip('"')
    return ""


def group_of(front):
    """The Group field, or the old Tier field (data contract, Renamed fields). None when it has neither."""
    v = field(front, "group", "tier")
    m = re.search(r"\d", v)
    return int(m.group()) if m else None


def threat_of(front):
    m = re.search(r"\d", field(front, "threatscore"))
    return int(m.group()) if m else 0


HEADING = re.compile(r"^(#{1,6})\s+(.*)$")
BOLD = re.compile(r"^\*\*[^*]+\*\*\s*$")


def find_parts(body):
    """Return {(kind, name): text} for every part this profile has."""
    lines = body.splitlines()
    found = {}
    first = next((i for i, l in enumerate(lines) if HEADING.match(l) and not l.startswith("# ")), len(lines))
    opening = "\n".join(lines[:first]).strip()
    if opening.strip("-").strip():
        found[("opening", "")] = opening
    i, in_record = 0, False
    while i < len(lines):
        line = lines[i]
        h = HEADING.match(line)
        if h and len(h.group(1)) > 1:
            level = len(h.group(1))
            if "working record" in norm(h.group(2)):
                in_record = True
            # A part ends at the next heading at its level or above, or at a divider,
            # so the gaps of a Reality check and the callouts inside a section stay in
            # it. Inside the Working record, a part (Signal history, Older signals) ends
            # at the next heading of any kind: what follows is the audit trail.
            # Older claims and Older evidence hold the items moved there one level down
            # (docs/data-contract.md, Items in files), so those stay in the part.
            holds_items = in_record and norm(h.group(2)) in ("older claims", "older evidence")
            j = i + 1
            while j < len(lines):
                n = HEADING.match(lines[j])
                if n and (len(n.group(1)) <= level or (in_record and not (holds_items and len(n.group(1)) == level + 1)) or "working record" in norm(n.group(2))):
                    break
                if lines[j].strip() == "---":
                    # A divider ends the part when a heading or a callout comes next, not
                    # when plain text does (the two paragraphs of a group 5 profile).
                    nxt = next((l.strip() for l in lines[j + 1:] if l.strip()), "")
                    if not nxt or HEADING.match(nxt) or nxt == "<aside>":
                        break
                j += 1
            text = "\n".join(lines[i:j]).strip()
            found.setdefault(("heading", norm(h.group(2))), text)
            for mark in re.findall(r"[^\w\s*#'\".,:;()\-]", h.group(2)):
                found.setdefault(("heading marked", mark), text)
            i = j
            continue
        i += 1
    # A callout is a part of its own wherever it sits, and stays inside the section that holds it.
    for i, line in enumerate(lines):
        if line.strip() == "<aside>":
            j = i + 1
            while j < len(lines) and lines[j].strip() != "</aside>":
                j += 1
            title = next((norm(l) for l in lines[i + 1:j] if l.strip().startswith("**")), "")
            if title:
                found.setdefault(("callout", title), "\n".join(lines[i:j + 1]).strip())
    # A bold line on its own (Open questions) is a part wherever it sits, the
    # Working record included. It ends at the next heading, divider or callout.
    for i, line in enumerate(lines):
        if BOLD.match(line.strip()):
            j = i + 1
            while j < len(lines) and not HEADING.match(lines[j]) and lines[j].strip() not in ("---", "<aside>"):
                j += 1
            found.setdefault(("bold line", norm(line)), "\n".join(lines[i:j]).strip())
    return found


def wanted(value, group):
    v = value.lower()
    if v.startswith("every group"):
        return True
    if v.startswith("group 1"):
        return group == 1
    return False


def main(argv):
    args, opts, k = [], {}, 0
    while k < len(argv):
        if argv[k].startswith("--"):
            if k + 1 >= len(argv):
                fail(f"{argv[k]} needs a value")
            opts[argv[k][2:]] = argv[k + 1]
            k += 2
        else:
            args.append(argv[k])
            k += 1
    if len(args) != 1:
        print(__doc__.strip().splitlines()[2])
        sys.exit(2)
    run = opts.get("run", "")
    if run not in RUN_COLUMNS:
        fail(f"--run must be one of {', '.join(RUN_COLUMNS)}")
    rules = opts.get("rules") or os.path.join(HERE, "..", "rules", "operating-rules.md")
    rows = read_map(rules)
    folder = args[0]
    if not os.path.isdir(folder):
        fail(f"no profiles folder at {folder}")
    only = [o.strip() for o in opts.get("only", "").split(",") if o.strip()]
    if run == "mission" and not only:
        fail("a mission names the competitors it touches with --only")
    files = sorted(f for f in os.listdir(folder) if f.endswith(".md") and f.lower() != "readme.md")
    if only:
        missing = [o for o in only if f"{o}.md" not in files]
        if missing:
            fail(f"no profile for {', '.join(missing)} in {folder}")
        files = [f"{o}.md" for o in only]
    profiles = []
    for f in files:
        text = open(os.path.join(folder, f), encoding="utf-8").read()
        front, body = split_frontmatter(text)
        g = group_of(front)
        profiles.append((g if g is not None else 9, -threat_of(front), f[:-3], g, front, body))
    profiles.sort(key=lambda p: p[:3])
    col = RUN_COLUMNS[run]
    out, nparts, chars = [], 0, 0
    for _, neg_threat, ident, g, front, body in profiles:
        parts, absent = find_parts(body), []
        out.append(f"=== {ident} · group {g if g is not None else 'not set'} · threat {-neg_threat or 'not set'}")
        for name, found, cells in rows:
            if not wanted(cells[col], g):
                continue
            if found[0][0] == "frontmatter":
                text = front or None
            else:
                texts = list(dict.fromkeys(parts[key] for key in found if key in parts))
                text = "\n\n".join(texts) if texts else None
            if text is None:
                absent.append(name)
                continue
            out.append(f"--- {name}")
            text = re.sub(r"(\n\s*---\s*)+$", "", text.strip())
            out.append(text)
            nparts += 1
            chars += len(text)
        if absent:
            out.append(f"--- Not on this profile: {', '.join(absent)}")
        out.append("")
    print("\n".join(out))
    print(f"Read {len(profiles)} profiles, {nparts} parts, {chars} characters, for a {run} run.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
