#!/usr/bin/env python3
"""Check the data folder's shape without reading it into the conversation.

Usage: python3 scripts/check-data.py <data folder> [configuration.md] [--contract <data-contract.md>]

Runs the resolve-before-research check of operating-rules.md section 11 as a
script, so a run learns the shape of every store from a few lines of output
instead of opening each profile and tracker. Field names come from
docs/data-contract.md ("Fields per collection"), the file that owns them.
When configuration.md is given, each store's backend and location come from
its Data table. A store on another backend, or one this script cannot locate,
is listed as BY READING: the run checks that store by reading it.

It also checks what new-form stores hold (contract, Items in files, Checked
content): the new rows of a new-form Signal history table, every new-form
item's parts and its Dated form, and, in new content only (new editions, and a
new-form profile's new items and new rows), the words
rules/language-guidelines.md lists under Never stored. A fault there is a
TO FIX line in plain words (the file, the row or item, the fault, the fix),
printed once. It never makes a store misshaped and never changes the exit
code: a run lists it in its improvement matrix and never stops for it.
Old-form content and old lines of a profile are never read by these checks.

Prints one line per store and one line per problem. Exit code 0 when every
store resolves and is well shaped, 1 when something is missing or misshaped,
2 when the check itself cannot run (no contract, unreadable arguments): then
check the shape by reading, as operating-rules.md section 11 says.
"""
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# Collections kept as files, with their default location (contract, Files layout).
DEFAULT_LOCATIONS = {
    "Competitor Profiles": "profiles/",
    "Stories": "stories/",
    "Evidence Registry": "evidence-registry.csv",
    "Competitor Employee List": "employee-list.csv",
    "Digest Impact Tracker": "digest-impact.csv",
    "Digest Actions": "digest-actions.csv",
    "Read layer addresses": "read-layer-addresses.csv",
    "Topic log": "topic-log.csv",
    "Weekly digest": "outputs/weekly/",
    "Flash report": "outputs/flash/",
    "Monthly review": "outputs/monthly/",
    "Mission report": "outputs/missions/",
    "Slack post": "outputs/slack/",
}


# Collections a run creates on its first write when they are missing
# (operating-rules.md §11, Resolve before research):
# a folder set up before they existed is not misshaped for lacking them.
CREATED_BY_RUN = {"Topic log", "Stories", "Weekly digest", "Read layer addresses", "Flash report", "Monthly review", "Mission report", "Slack post"}


def cannot_run(message):
    print(f"CANNOT CHECK: {message}. Check the shape by reading, per operating-rules.md section 11.")
    sys.exit(2)


def find_contract(explicit):
    candidates = [explicit] if explicit else [
        os.path.join(HERE, "..", "docs", "data-contract.md"),
        os.path.join(HERE, "data-contract.md"),
        os.path.join(os.getcwd(), "data-contract.md"),
        os.path.join(os.getcwd(), "docs", "data-contract.md"),
    ]
    for c in candidates:
        if c and os.path.isfile(c):
            return c
    cannot_run("docs/data-contract.md not found next to this script")


def contract_fields(path):
    """Return {collection: [field, ...]} from the contract's Fields per collection."""
    text = open(path, encoding="utf-8").read()
    section = text.split("## Fields per collection", 1)
    if len(section) < 2:
        cannot_run("the data contract has no 'Fields per collection' section")
    fields = {}
    for line in section[1].split("\n## ", 1)[0].splitlines():
        m = re.match(r"- \*\*(.+?):\*\* (.+)", line)
        if m:
            listed = m.group(2).split(". ", 1)[0].rstrip(".")
            fields[m.group(1)] = [f.strip() for f in listed.split(",") if f.strip()]
    return fields


def renamed_fields(path):
    """Return {old name: new name} from the contract's Renamed fields table."""
    text = open(path, encoding="utf-8").read()
    part = text.split("**Renamed fields.**", 1)
    renamed = {}
    if len(part) == 2:
        for line in part[1].split("\n## ", 1)[0].splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if line.strip().startswith("|") and len(cells) == 2 and cells[0] not in ("Old name", "") and not set(cells[0]) <= set("-: "):
                renamed[cells[0]] = cells[1]
    return renamed


def signal_columns(path):
    """The Signal history columns, in order, from the contract's Fields per collection, or [] when unstated."""
    m = re.search(r"Signal history columns, in this order: ([^.]+)\.", open(path, encoding="utf-8").read())
    return [c.strip() for c in m.group(1).split(",")] if m else []


def new_editions_from(path):
    """The first date of a new edition (contract, Checked content), or None when unstated."""
    m = re.search(r"name starts with a date on or after (\d{4}-\d{2}-\d{2})", open(path, encoding="utf-8").read())
    return m.group(1) if m else None


def never_stored(contract):
    """The words rules/language-guidelines.md lists under Never stored, as [(word, kind, instead)].
    None when the file is not next to the contract's docs/ folder."""
    path = os.path.join(os.path.dirname(os.path.abspath(contract)), "..", "rules", "language-guidelines.md")
    if not os.path.isfile(path):
        return None
    part = re.split(r"(?m)^### Never stored\b.*$", open(path, encoding="utf-8").read(), maxsplit=1)
    words = []
    if len(part) == 2:
        for line in re.split(r"(?m)^#{2,3} ", part[1], maxsplit=1)[0].splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            m = re.fullmatch(r"`([^`]+)`", cells[0]) if line.strip().startswith("|") and len(cells) >= 3 else None
            if m and cells[1].lower() in ("phrase", "signature", "level", "date"):
                words.append((m.group(1), cells[1].lower(), cells[2]))
    return words


# A person's name in a signature: one to four words, each capitalised or a name particle (van, de, ...).
NAME = r"[A-Z][\w.'’-]*(?:\s+(?:[A-Z][\w.'’-]*|van|von|de|da|di|du|le|la|del|der|den))*?"


FIX_VERB = re.compile(r"(?:Write|Remove|Add|Use|Replace|Delete|Drop|Keep|Leave)\b")


def fix_from(instead):
    """The Write instead cell from its first sentence that names a fix: "Medium is never a level. Write Moderate."
    gives "Write Moderate." The fault is already named on the line, so it is not said twice."""
    sentences = re.findall(r"[^.]+\.", instead.strip()) or [instead.strip()]
    first = next((i for i, x in enumerate(sentences) if FIX_VERB.match(x.strip())), 0)
    return " ".join(x.strip() for x in sentences[first:])


MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"


def word_faults(text, words, only=None):
    """Each place a Never stored word sits in a stored text, as one plain line per fault: where, what, then the
    fix from the Never stored table. With only, a set of line numbers, the other lines are not read."""
    out = []
    for i, line in enumerate(text.splitlines(), 1):
        if only is not None and i not in only:
            continue
        for word, kind, instead in words:
            if kind == "phrase":
                hit = re.search(r"(?i)(?<!\w)" + re.escape(word) + r"(?!\w)", line)
                what = f'"{word}"'
            elif kind == "signature":
                before, _, after = word.partition("[name]")
                # A signature line is only the signature (emphasis and a trailing " · <date>" allowed), or the old
                # "Last scan: ... · <name> x Claude" footer. " x Claude" inside a sentence is not one.
                sig = re.escape(before) + NAME + re.escape(after)
                hit = re.fullmatch(r"[\s*_>]*(?:Last scan:[^\n]*?·\s*)?" + sig + r"(?:\s*·[^\n]*?)?[\s*_]*", line)
                what = f'a signature line "{line.strip().strip("*_ ")[:60]}"'
            elif kind == "date":
                # The month-first form, such as October 20, 2026: each one found, with its day-first form as the fix.
                # A quotation keeps its words: a > line and the text inside quotation marks are not read.
                if line.lstrip().startswith(">"):
                    continue
                bare = re.sub(r'"[^"]*"|“[^”]*”', "", line)
                for d in re.finditer(r"(?<!\w)(" + MONTHS + r")\s+(\d{1,2}),\s*(\d{4})(?!\w)", bare):
                    out.append(f'line {i}: the date "{d.group(0)}" is written month first. Write {int(d.group(2))} {d.group(1)} {d.group(3)}.')
                continue
            else:
                w = re.escape(word)
                hit = re.search(r"(?<!\w)" + w + r"(?=\s*(?:threat\b|[1-5]\b))|(?i:threat)\s*:\s*" + w + r"(?!\w)", line)
                what = f'"{word}" as a level'
            if hit:
                out.append(f"line {i}: {what}. {fix_from(instead)}")
    return out


def data_table(config_path):
    """Return {object: (backend, location)} from the Data table of configuration.md."""
    rows = {}
    for line in open(config_path, encoding="utf-8").read().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 5 and cells[0] not in ("Object", "") and not set(cells[0]) <= set("-: "):
            m = re.search(r"`([^`]+)`", cells[4])
            rows[cells[0]] = (cells[3].lower(), (m.group(1) if m else cells[4]).strip())
    return rows


def frontmatter_keys(path):
    """Keys of a profile's frontmatter, or None when it has none."""
    with open(path, encoding="utf-8-sig") as f:
        lines = f.read().splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    keys = []
    for line in lines[1:]:
        if line.strip() == "---":
            return keys
        m = re.match(r'"?([^":\s][^":]*?)"?\s*:', line)
        if m:
            keys.append(m.group(1).strip())
    return None


def group_value(path):
    """The value of a profile's Group field, or of its old Tier field, or None when it has neither."""
    with open(path, encoding="utf-8-sig") as f:
        lines = f.read().splitlines()
    for line in lines[1:]:
        if line.strip() == "---":
            return None
        m = re.match(r'"?(group|tier)"?\s*:\s*(.*)$', line.strip(), re.I)
        if m:
            value = m.group(2).strip().strip('"\'')
            return value or None
    return None


TYPE_LABEL = re.compile(r"^(?:Signal|Event|Change|Claim)\s*[:.\-]\s", re.I)
ITEM_PARTS = {"Verdict", "Read", "Dated", "Threat", "Talk/Implement", "Story", "Status", "Sharpest", "Origin", "Certainty", "Sources", "Note"}
NOT_ITEMS = re.compile(r"Signal history|Working record|Bets reading|Stories|Open questions|What they are|At a glance", re.I)


DATED = re.compile(r"\d{4}-\d{2}(?:-\d{2})?|undated")
ISO = re.compile(r"\d{4}-\d{2}-\d{2}")
SCORED_TYPES = {"Signal", "Event"}


def table_rows(rest):
    """The rows of the first table in a section: (header cells, [row cells])."""
    header, rows, started = None, [], False
    for line in rest.splitlines():
        if not line.strip().startswith("|"):
            if started:
                break
            continue
        started = True
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if header is None:
            header = cells
        elif not all(set(c) <= set("-: ") for c in cells):
            rows.append(cells)
    return header or [], rows


NEW_CELLS = (4, 7, 8)  # Threat, Read, Title: the cells an old row never filled


def is_new_row(r):
    """A row of a new-form Signal history table is new when any of Threat, Read or Title is filled. A row with all
    three empty was written before those columns existed (template, New columns on an old table). A Story cell alone
    does not make a row new: a run links an older row into its story by naming it there (weekly-digest, Step 7). Position
    does not decide: the table is ordered by the source's date, so a new row about an older source sits below old rows."""
    return any(i < len(r) and r[i].strip() for i in NEW_CELLS)


# What each fault in new content says on its TO FIX line: the fault, then the fix, one idea per sentence.
NO_TITLE = "a new row has no title. Write a short title that says what happened."
NO_GRADE = ("a new row has no Talk or Implement. Write Implement when it is in effect, "
            "or Talk when it is announced for later.")
TYPE_TITLE = "the title starts with a type word. Remove the word at the start."
FIX_READ = "Write the day it was read, in the form 2026-01-31."


def read_fault(value, what="a new row"):
    """The TO FIX text for a Read cell or part that is empty or not a day."""
    if not value:
        return f"{what} has no read date. {FIX_READ}"
    return f"the read date '{value[:30]}' is not a day. {FIX_READ}"


def check_new_rows(rows):
    """A new row needs a Title, a Read date that is a day, Talk or Implement whatever its type (analysis-rules.md
    §2.5), and a Threat on a Signal or Event row.
    Return its faults as TO FIX texts."""
    cell = lambda r, i: r[i].strip() if i < len(r) else ""
    fixes = []
    for r in filter(is_new_row, rows):
        date = cell(r, 0) or "(no date)"
        if not cell(r, 8):
            fixes.append(f"Signal history {date}: {NO_TITLE}")
        elif TYPE_LABEL.match(cell(r, 8) + " "):
            fixes.append(f"Signal history {date}: {TYPE_TITLE}")
        if not ISO.fullmatch(cell(r, 7)):
            fixes.append(f"Signal history {date}: {read_fault(cell(r, 7))}")
        if not cell(r, 3):
            fixes.append(f"Signal history {date}: {NO_GRADE}")
        if cell(r, 1) in SCORED_TYPES and not cell(r, 4):
            fixes.append(f"Signal history {date}: a new {cell(r, 1)} row has no threat. Write its threat, as Moderate 3/5.")
    return fixes


def new_content_lines(text, columns=(), renamed=None):
    """The line numbers (from 1) of a profile's new content: its new-form items, from the ### heading to the next
    heading or rule, and the new rows of a new-form Signal history table. Only these are checked for the Never
    stored words: an old line (a Last scan footer, old prose) was not written by a run that knew them."""
    renamed = {re.sub(r"\s*\(.*\)$", "", o): n for o, n in (renamed or {}).items()}
    lines = text.splitlines()
    start = 0
    if lines and lines[0].strip() == "---":
        start = next((i + 1 for i in range(1, len(lines)) if lines[i].strip() == "---"), 0)
    keep, head, header, item, table = set(), "", None, None, False

    def close(item):
        if item and any(re.match(r"- ([A-Za-z/ ]+): ", lines[i]) and re.match(r"- ([A-Za-z/ ]+): ", lines[i]).group(1)
                        in ITEM_PARTS for i in item):
            keep.update(i + 1 for i in item)

    for i in range(start, len(lines)):
        line = lines[i]
        if line.startswith("#") or line.strip() == "---":
            close(item)
            item = None
            if line.startswith("## "):
                head = line[3:]
            # The table sits under a ## heading, or under `### 📒 Signal history` inside the Working record.
            table, header = line.startswith(("## ", "### ")) and "Signal history" in line, None
            if line.startswith("### ") and not table and "Signal history" not in head and not NOT_ITEMS.search(head):
                item = [i]
            continue
        if item is not None:
            item.append(i)
        elif table and line.strip().startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if header is None:
                header = [renamed.get(h, h).lower() for h in cells]
            elif (columns and header == [c.lower() for c in columns] and not all(set(c) <= set("-: ") for c in cells)
                  and is_new_row(cells)):
                keep.add(i + 1)
    close(item)
    return keep


def check_signal_table(rest, columns=(), renamed=None):
    """Check the Signal history table that opens rest. Return (TO FIX texts, new form): new form when its header has the
    contract's columns, in order. An old column name still in use reads as its new name (contract, Renamed fields):
    Grade is Talk/Implement. An old-form table is never read for faults: it gets no TO FIX line."""
    renamed = renamed or {}
    header, rows = table_rows(rest)
    header = [renamed.get(h, h) for h in header]
    if columns and [h.lower() for h in header] == [c.lower() for c in columns]:
        return check_new_rows(rows), True
    return [], False


def ungraded_rows(text, columns=(), renamed=None):
    """The dates of the older Signal history rows with no Talk or Implement yet, old-form tables included (TO GRADE).
    Every row carries one (analysis-rules.md §2.5). A new row with none is a TO FIX fault instead, so it is left out."""
    renamed = {re.sub(r"\s*\(.*\)$", "", o): n for o, n in (renamed or {}).items()}
    body = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    tables = []
    for sec in re.split(r"(?m)^## ", body)[1:]:
        head, _, rest = sec.partition("\n")
        if "Signal history" in head:
            tables.append(rest)
            continue
        for block in re.split(r"(?m)^### ", rest)[1:]:
            title, _, inner = block.partition("\n")
            if "Signal history" in title:
                tables.append(re.split(r"(?m)^#", inner, maxsplit=1)[0])
    dates = []
    for rest in tables:
        header, rows = table_rows(rest)
        header = [renamed.get(h, h) for h in header]
        names = [h.lower() for h in header]
        col = next((i for i, h in enumerate(names) if h in ("talk/implement", "grade")), None)
        if col is None:
            continue
        new_form = bool(columns) and names == [c.lower() for c in columns]
        for r in rows:
            if new_form and is_new_row(r):
                continue
            if not (r[col].strip() if col < len(r) else ""):
                what = (r[2].strip() if len(r) > 2 else "")
                what = (what[:40].rsplit(" ", 1)[0] + "...") if len(what) > 40 else what
                date = (r[0].strip() if r else "") or "no date"
                dates.append(f"{date} ({what})" if what else date)
    return dates


def plain_head(head):
    """A section heading as a TO FIX line names it: its words, without a leading marker such as an emoji."""
    return re.sub(r"^\W+", "", head.strip())


def check_items(text, columns=(), renamed=None):
    """Check a profile body's new items and new Signal history rows (contract, Items in files, Checked content).
    Return (TO FIX texts, old item count, new form): new form is True when the Signal history table has the
    contract's columns, in order. A fault in new content is a TO FIX line, never a misshaped store."""
    body = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    problems, old, new_form = [], 0, False
    renamed = {re.sub(r"\s*\(.*\)$", "", o): n for o, n in (renamed or {}).items()}
    for sec in re.split(r"(?m)^## ", body)[1:]:
        head, _, rest = sec.partition("\n")
        if "Signal history" in head:
            # Under ## as under ###: an old-form table is never read for faults (contract, Checked content).
            found, new = check_signal_table(rest, columns, renamed)
            if new:
                problems += found
                new_form = True
            continue
        # Seven real profiles keep the table as `### 📒 Signal history` inside the Working record: read it there too.
        for block in re.split(r"(?m)^### ", rest)[1:]:
            title, _, inner = block.partition("\n")
            if "Signal history" in title:
                found, new = check_signal_table(re.split(r"(?m)^#", inner, maxsplit=1)[0], columns, renamed)
                if new:
                    problems += found
                    new_form = True
        if NOT_ITEMS.search(head):
            continue
        changed, reality = bool(re.search(r"What changed|Latest moves|Changelog since last scan", head)), "Reality check" in head
        new_in_changed = 0
        lead = re.split(r"(?m)^### ", rest)[0]
        loose = [k for k in re.findall(r"(?m)^- ([A-Za-z/ ]+): ", lead) if k in ITEM_PARTS]
        if loose:
            problems.append(f"{plain_head(head)}: item parts ({', '.join(loose)}) have no title above them. Add a title above them.")
        for block in re.split(r"(?m)^### ", rest)[1:]:
            title, _, inner = block.partition("\n")
            title = title.strip()
            parts = dict(re.findall(r"(?m)^- ([A-Za-z/ ]+): (.*)$", inner))
            if not set(parts) & ITEM_PARTS:
                old += 1
                continue
            where = f'{plain_head(head)}, "{title[:60]}"' if title else plain_head(head)
            if len(re.findall(r"(?m)^- Read: ", inner)) > 1:
                problems.append(f"{where}: two items share one title. Split them and give each its own title.")
            text_lines = [l for l in inner.splitlines() if l.strip() and not l.startswith("- ")]
            if not title:
                problems.append(f"{where}: an item has no title. Write a short title above its parts.")
            if title.endswith(".") or TYPE_LABEL.match(title) or re.match(r"\d+[.)] ", title):
                problems.append(f"{where}: the title ends with a full stop, or opens with a list number such as \"1.\" or a type word such as \"Signal:\". "
                                "Rewrite it as a short plain title.")
            if not text_lines:
                problems.append(f"{where}: the item has no text under its title. Write what we found in one or two sentences.")
            elif TYPE_LABEL.match(text_lines[0]):
                problems.append(f"{where}: the text starts with a type word. Remove the word at the start.")
            if "Read" not in parts:
                problems.append(f"{where}: {read_fault('', 'the item')}")
            elif not ISO.fullmatch(parts["Read"].strip()):
                problems.append(f"{where}: {read_fault(parts['Read'].strip())}")
            if "Dated" in parts and parts["Dated"].strip() and not DATED.fullmatch(parts["Dated"].strip()):
                problems.append(f"{where}: Dated '{parts['Dated'].strip()[:30]}' must be a day, a month or undated. "
                                "Write it as 2026-10-19, 2026-10 or undated.")
            if reality:
                if not title.endswith("?"):
                    problems.append(f"{where}: the title is not a question. Write it as a question that ends with a question mark.")
                if not re.match(r"(Talk|Implement)\b", parts.get("Verdict", "")):
                    problems.append(f"{where}: the item has no Verdict. Add a Verdict line that starts with Talk or Implement.")
                for part, fix in (("Origin", "Add an Origin line that says who made the claim."),
                                  ("Certainty", "Add a Certainty line with Confirmed, Reported or Inferred."),
                                  ("Sources", "Add a Sources line with a link to each source."),
                                  ("Dated", "Add a Dated line with the day or month of the source, or undated.")):
                    if not parts.get(part, "").strip():
                        problems.append(f"{where}: the item has no {part}. {fix}")
            if changed and "Status" not in parts:
                new_in_changed += 1
        if new_in_changed > 3:
            problems.append(f"{plain_head(head)}: it holds {new_in_changed} new items. Three is the most it keeps. "
                            "Move the others to Earlier changes in the Working record.")
    return problems, old, new_form


PRINTED = []  # TO FIX lines printed this run, each once


def to_fix(lines):
    """Print each fault in new content once, as a TO FIX line: the file, the row or item, the fault and the fix.
    It never makes a store misshaped and never changes the exit code; a run lists each in its improvement matrix."""
    for line in lines:
        if line not in PRINTED:
            PRINTED.append(line)
            print(f"TO FIX {line}")


def check_profiles(path, want, renamed=None, columns=(), words=None):
    renamed = renamed or {}
    norm = lambda x: re.sub(r"[^a-z0-9]+", "_", x.lower()).strip("_")
    old_to_new = {norm(o): n for o, n in renamed.items()}
    names = sorted(n for n in os.listdir(path) if n.lower() != "readme.md")  # folder marker, never a record
    profiles = [n for n in names if n.endswith(".md") and os.path.isfile(os.path.join(path, n))]
    others = [n for n in names if n not in profiles and not n.startswith(".")]
    bad, fixes, renames, old_values, old_items, grade = [], [], set(), {}, 0, []
    for n in profiles:
        keys = frontmatter_keys(os.path.join(path, n))
        if keys is None:
            bad.append(f"{n} (no frontmatter)")
            continue
        have = {norm(k) for k in keys}
        old = sorted({k for k in keys if norm(k) in old_to_new and norm(old_to_new[norm(k)]) not in have})
        have |= {norm(old_to_new[norm(k)]) for k in old}
        lacking = [k for k in want if norm(k) not in have]
        if lacking:
            bad.append(f"{n} (missing: {', '.join(lacking)})")
        for k in old:
            renames.add(f"{k} -> {old_to_new[norm(k)]}")
        text = open(os.path.join(path, n), encoding="utf-8-sig").read()
        item_fixes, old, new_form = check_items(text, columns, renamed)
        ungraded = ungraded_rows(text, columns, renamed)
        if ungraded:
            grade.append(f"{n}: {len(ungraded)} older Signal history row(s) with no Talk or Implement yet, dated "
                         f"{'; '.join(ungraded)}. The next monthly check or full profile update grades each once, "
                         f"with a one-line reason.")
        fixes += [f"{n}, {x}" for x in item_fixes]
        if new_form and words:
            fixes += [f"{n}, {x}" for x in word_faults(text, words, new_content_lines(text, columns, renamed))]
        old_items += old
        value = group_value(os.path.join(path, n))
        if value is not None and not re.match(r"[1-5] · |To sort$", value):
            old_values[value] = old_values.get(value, 0) + 1
    bad += [f"{n} (not a markdown profile)" for n in others]
    starters = []
    for n in profiles:
        text = open(os.path.join(path, n), encoding="utf-8-sig").read()
        if "holds only the basics for now" in text:
            m = re.search(r'(?mi)^["\']?name["\']?\s*:\s*["\']?(.*?)["\']?\s*$', text)
            starters.append(m.group(1) if m else n[:-3])
    state = "OK       " if not bad else "MISSHAPED"
    note = " (empty)" if not profiles else ""
    print(f"{state} Competitor Profiles: {len(profiles)} profiles{note}")
    for b in bad:
        print(f"          - {b}")
    to_fix(fixes)
    # TO GRADE: upkeep, never a fault and never a stop (analysis-rules.md §2.5). The next profile write grades each.
    for g in grade:
        print(f"TO GRADE  {g}")
    if starters:
        print(f"STARTER   Competitor Profiles: {len(starters)} starter profile(s), filled in by the next weekly runs: {', '.join(starters)}.")
    if old_items:
        print(f"OLD FORM  Competitor Profiles: {old_items} item(s) written before items kept their parts apart. They still read and stay as written; a run rewrites one only when it reads its source again.")
    for r in sorted(renames):
        print(f"RENAME    Competitor Profiles: an old field name is still in use, {r}. It still reads. Fix: rename the key in each profile's frontmatter. A digest offers once to do it for you.")
    for v, count in sorted(old_values.items()):
        print(f"RENAME    Competitor Profiles: an old group value is still in use, {v} ({count} profile(s)). It still reads. Fix: write it as its group, 1 · Direct to 5 · Alternatives. A digest offers once to do it for you.")
    return len(bad)


def listed_competitors(text):
    # The names under the group headings of the competitor list: 1 to 5, To sort, or an older Tier heading.
    # A bullet under any other heading (AI-native flag, Not competitors, Corrections log, What to capture) is not listed.
    names, under = [], False
    for line in text.splitlines():
        h = re.match(r"^#{2,4} +(.*)$", line)
        if h:
            under = bool(re.match(r"(?:[1-5] · |To sort\b|Tier \d\b)", h.group(1).strip()))
            continue
        m = re.match(r"^[-*] +(.+?)\s*$", line) if under else None
        if m:
            name = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", m.group(1))  # a link reads as its text
            name = re.sub(r"\s*\([^)]*\)", "", name)
            # A note after the name is not the name. The bullet is tried whole, then cut before a note, then at a comma.
            tries = [x.strip().strip("*").strip() for x in (name, re.split(r":| - | – ", name)[0], re.split(r":|,| - | – ", name)[0])]
            if tries[1] and tries[1].lower() not in (n[1].lower() for n in names):
                names.append(tries)
    return names


def without_profile(list_path, profiles_path):
    # A listed competitor has a profile when a file's frontmatter Name is its name, or the file is named after it.
    names = listed_competitors(open(list_path, encoding="utf-8-sig").read())
    slug = lambda x: re.sub(r"[^a-z0-9]+", "-", x.lower()).strip("-")
    have_files, have_names = set(), set()
    if os.path.isdir(profiles_path):
        for n in os.listdir(profiles_path):
            if n.endswith(".md") and n.lower() != "readme.md":
                have_files.add(n[:-3].lower())
                for line in open(os.path.join(profiles_path, n), encoding="utf-8-sig").read().split("\n---", 1)[0].splitlines():
                    m = re.match(r'^["\']?name["\']?\s*:\s*["\']?(.*?)["\']?\s*$', line, re.I)
                    if m:
                        have_names.add(m.group(1).strip().lower())
    has = lambda x: x.lower() in have_names or slug(x) in have_files
    # The whole bullet is tried first, so a name holding a comma ("Acme, Inc.") still finds its profile.
    return [t[1] for t in names if not any(has(x) for x in t if x)]


def check_csv(name, path, want):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    header = [h.strip() for h in rows[0]] if rows else []
    lacking = [k for k in want if k not in header]
    # A row whose status is "archived" points to archive/ (docs/data-contract.md, Archive): not a record.
    status = [i for i, h in enumerate(header) if h in ("Status", "Measurement status")]
    pointer = lambda r: any(i < len(r) and r[i].strip().lower() == "archived" for i in status)
    records = sum(1 for r in rows[1:] if not pointer(r))
    label = os.path.basename(path)
    if lacking:
        print(f"MISSHAPED {name}: {label}, {records} records, missing fields: {', '.join(lacking)}")
        return 1
    note = " (empty)" if records == 0 else ""
    print(f"OK        {name}: {label}, {records} records{note}")
    return 0


def frontmatter(path):
    """A markdown record's frontmatter as {key: value}, or None when it has none."""
    with open(path, encoding="utf-8-sig") as f:
        lines = f.read().splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    out = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return out
        m = re.match(r'"?([^":\s][^":]*?)"?\s*:\s*(.*)$', line)
        if m:
            out[m.group(1).strip()] = m.group(2).strip().strip('"\'')
    return None


def story_rows(profile_path, story):
    """How many Signal history rows in one profile file carry story in their Story cell, exactly. The table sits
    under a ## heading or as `### 📒 Signal history` inside the Working record; a table with no Story column
    (old form) counts 0, and so does a missing file."""
    if not os.path.isfile(profile_path):
        return 0
    text = open(profile_path, encoding="utf-8-sig").read()
    count = 0
    for m in re.finditer(r"(?m)^#{2,3} [^\n]*Signal history[^\n]*$", text):
        header, rows = table_rows(text[m.end():].split("\n#", 1)[0])
        idx = [i for i, h in enumerate(header) if h.strip().lower() == "story"]
        if idx:
            count += sum(1 for r in rows if idx[0] < len(r) and r[idx[0]].strip() == story)
    return count


def check_stories(path, want, registry_path, profiles_path="", archive_path=""):
    """Stories (docs/data-contract.md, templates/story-template.md): each record's
    derived fields must match its Story: rows in the Evidence Registry, and every
    story with three steps on a company must have a record. Each Story: row's step
    count must equal the Signal history rows on that company's profile, archived
    ones included, whose Story cell carries the name: the Stories page counts the
    one and draws the other, so the two must agree. A company with no profile
    file is not judged here."""
    names = sorted(n for n in os.listdir(path) if n.endswith(".md") and n.lower() != "readme.md")
    rows = []
    if registry_path and os.path.isfile(registry_path):
        with open(registry_path, encoding="utf-8-sig", newline="") as f:
            rows = [r for r in csv.DictReader(f)
                    if (r.get("Source type") or "").strip() == "System check"
                    and (r.get("Source") or "").strip().startswith("Story: ")]
    by_story = {}
    for r in rows:
        m = re.match(r"Steps (\d+)", (r.get("Notes") or "").strip())
        by_story.setdefault(r["Source"].strip()[7:], []).append(
            ((r.get("Company") or "").strip(), int(m.group(1)) if m else 0, (r.get("Last checked") or "").strip()))
    bad, seen = [], set()
    for n in names:
        fm = frontmatter(os.path.join(path, n))
        if fm is None:
            bad.append(f"{n} (no frontmatter)")
            continue
        lacking = [k for k in want if k not in fm]
        if lacking:
            bad.append(f"{n} (missing: {', '.join(lacking)})")
            continue
        name = fm["Name"]
        seen.add(name)
        if fm["Status"] not in ("Growing", "Quiet", "Hidden"):
            bad.append(f"{n}: Status must be Growing, Quiet or Hidden")
        story = by_story.get(name)
        if not story:
            bad.append(f"{n}: no Story: {name} row in the Evidence Registry")
            continue
        comps = sorted(c.strip() for c in fm["Competitors"].split(",") if c.strip())
        if comps != sorted(c for c, _, _ in story):
            bad.append(f"{n}: Competitors differ from the registry ({', '.join(sorted(c for c, _, _ in story))})")
        if fm["Steps"] != str(sum(s for _, s, _ in story)):
            bad.append(f"{n}: Steps {fm['Steps']} differs from the registry ({sum(s for _, s, _ in story)})")
        firsts = [re.search(r"first (\S+)", r.get("Notes") or "") for r in rows if r["Source"].strip()[7:] == name]
        firsts = sorted(m.group(1) for m in firsts if m)
        if firsts and fm["First step"] != firsts[0]:
            bad.append(f"{n}: First step differs from the registry ({firsts[0]})")
        if fm["Latest step"] != max(d for _, _, d in story):
            bad.append(f"{n}: Latest step differs from the registry ({max(d for _, _, d in story)})")
    link = []
    if profiles_path and os.path.isdir(profiles_path):
        files = {f.lower(): f for f in os.listdir(profiles_path) if f.endswith(".md")}
        arch = {f.lower(): f for f in os.listdir(archive_path) if f.endswith(".md")} \
            if archive_path and os.path.isdir(archive_path) else {}
        for name, story in sorted(by_story.items()):
            for company, steps, _ in story:
                key = company.lower() + ".md"
                if not company or key not in files:
                    continue
                linked = story_rows(os.path.join(profiles_path, files[key]), name)
                if key in arch:
                    linked += story_rows(os.path.join(archive_path, arch[key]), name)
                # Several rows about one happening carry the name and count one step (analysis-rules.md §2.10), so
                # more rows than steps is correct. Fewer is a story that claims steps the page cannot show.
                if linked < steps:
                    link.append(f"Story: {name} on {company}: the registry counts {steps} steps, and {linked} "
                                f"Signal history rows carry the name. In the write plan, write the name in the Story "
                                f"cell of each older row that is a step, or lower the step count to the steps found")
    unlisted = sorted(k for k, v in by_story.items() if k not in seen and max(s for _, s, _ in v) >= 3)
    for k in unlisted:
        bad.append(f"{k}: a visible story with no record")
    state = "OK       " if not bad else "MISSHAPED"
    print(f"{state} Stories: {len(names)} stories" + (" (empty)" if not names else ""))
    for b in bad:
        print(f"          - {b}")
    # TO LINK: never a stop and never asked; the write pass fixes each in its plan (weekly-digest, Step 7).
    for b in link:
        print(f"          - TO LINK {b}")
    return 1 if bad else 0


def check_run_memory(data, registry_path):
    """Run memory (docs/data-contract.md): System check rows and run records."""
    problems = 0
    if registry_path and os.path.isfile(registry_path):
        with open(registry_path, encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
        system = [r for r in rows if (r.get("Source type") or "").strip() == "System check"]
        bad = []
        for r in system:
            src = (r.get("Source") or "").strip()
            if src not in ("Identity look-back", "Radar") and not re.fullmatch(r"Story: \S.*", src):
                bad.append(f"{src or '(no Source)'}: not a known system check")
            elif src == "Radar" and not re.fullmatch(r"Seen \d+ times?", (r.get("Notes") or "").strip()):
                bad.append(f"Radar {r.get('Company', '').strip()}: Notes must read Seen N times")
            elif src.startswith("Story: ") and not re.fullmatch(r"Steps ([2-9]|\d{2,}), first \d{4}(-\d{2}(-\d{2})?|-Q[1-4])?", (r.get("Notes") or "").strip()):
                bad.append(f"{src} {r.get('Company', '').strip()}: Notes must read Steps N, first [date]")
            if (r.get("Priority") or "").strip() or (r.get("Check frequency") or "").strip():
                bad.append(f"{src} {r.get('Company', '').strip()}: Priority and Check frequency stay empty")
        looks = sum(1 for r in system if (r.get("Source") or "").strip() == "Identity look-back")
        radar = sum(1 for r in system if (r.get("Source") or "").strip() == "Radar")
        stories = sum(1 for r in system if (r.get("Source") or "").strip().startswith("Story: "))
        if bad:
            print(f"MISSHAPED Run memory: {len(bad)} System check row(s): " + "; ".join(bad[:5]))
            problems += 1
        else:
            print(f"OK        Run memory: {looks} identity look-backs, {radar} radar names, {stories} stories in the Evidence Registry")
    runs = os.path.join(data, "runs")
    if not os.path.isdir(runs):
        print("NOT YET   Run records: runs/ not found. The next run creates it.")
        return problems
    first = re.compile(r"^Run: (weekly-\d+|flash|monthly|mission)(-\d+)?, \d{4}-\d{2}-\d{2}\. Window: .+\.$")
    names = sorted(n for n in os.listdir(runs) if n.endswith(".md") and n.lower() != "readme.md")
    wrong = []
    for n in names:
        text = open(os.path.join(runs, n), encoding="utf-8").read().lstrip()
        line = text.split("\n", 1)[0].strip()
        if line.startswith("*Moved to archive"):
            continue
        m = first.match(line)
        stem = n[:-3]
        if not m or not re.match(r"^\d{4}-\d{2}-\d{2}-", n) or stem[:10] != line.split(", ")[1][:10] or not re.fullmatch(re.escape(m.group(1)) + r"(-\d+)?", stem[11:]):
            wrong.append(n)
    if wrong:
        print(f"MISSHAPED Run records: {', '.join(wrong[:5])}: the file name starts with its date and the first line reads Run: [kind], [date]. Window: [window].")
        problems += 1
    else:
        print(f"OK        Run records: {len(names)} files" + (f", latest {names[-1]}" if names else " (empty)"))
    return problems


def check_outputs(name, path, since=None, words=None):
    """An output folder. A new edition (its file name starts with a date on or after since, contract,
    Checked content) that holds a Never stored word gets a TO FIX line; an older edition is never read for them."""
    editions = sorted(n for n in os.listdir(path) if n.endswith(".md") and n.lower() != "readme.md")
    latest = f", latest {editions[-1]}" if editions else " (empty)"
    fixes = []
    for n in editions:
        if since and words and re.match(r"\d{4}-\d{2}-\d{2}", n) and n[:10] >= since:
            with open(os.path.join(path, n), encoding="utf-8-sig") as f:
                fixes += [f"{n}, {x}" for x in word_faults(f.read(), words)]
    print(f"OK        {name}: {len(editions)} files{latest}")
    to_fix(fixes)
    return 0


def main():
    args = sys.argv[1:]
    contract = None
    if "--contract" in args:
        i = args.index("--contract")
        if i + 1 >= len(args):
            cannot_run("--contract needs a path")
        contract = args[i + 1]
        del args[i:i + 2]
    if len(args) not in (1, 2):
        print(__doc__.strip())
        sys.exit(2)
    data = os.path.abspath(os.path.expanduser(args[0]))
    cpath = find_contract(contract)
    fields, renamed = contract_fields(cpath), renamed_fields(cpath)
    columns, since, words = signal_columns(cpath), new_editions_from(cpath), never_stored(cpath)
    for name in DEFAULT_LOCATIONS:
        if name not in fields and not name.endswith(("digest", "report", "review", "post")):
            cannot_run(f"the contract defines no collection named '{name}'")

    table = {}
    if len(args) == 2:
        if not os.path.isfile(args[1]):
            cannot_run(f"configuration file not found: {args[1]}")
        table = data_table(args[1])

    if not os.path.isdir(data):
        print(f"STOP: data folder not found: {data}")
        return 1
    print(f"Data folder: {data}")
    problems = 0
    by_reading = 0
    objects = list(DEFAULT_LOCATIONS) + [n for n in fields if n not in DEFAULT_LOCATIONS]
    for name in objects:
        if name in table:
            backend, location = table[name]
        elif name in DEFAULT_LOCATIONS:
            backend, location = "files", DEFAULT_LOCATIONS[name]
        else:
            print(f"BY READING {name}: in the contract but not located by this script")
            by_reading += 1
            continue
        if backend != "files":
            print(f"BY READING {name}: backend {backend}")
            by_reading += 1
            continue
        path = os.path.join(data, location)
        is_folder = location.endswith("/")
        if not (os.path.isdir(path) if is_folder else os.path.isfile(path)):
            if name in CREATED_BY_RUN:
                print(f"NOT YET   {name}: {location} not found. The run that first writes it creates it.")
                continue
            print(f"MISSING   {name}: {location} not found")
            problems += 1
        elif name == "Competitor Profiles":
            problems += check_profiles(path, fields["Competitor Profiles"], renamed, columns, words)
        elif name == "Stories":
            reg = table.get("Evidence Registry", ("files", "evidence-registry.csv"))
            prof = table.get("Competitor Profiles", ("files", "profiles"))
            problems += check_stories(path, fields["Stories"], os.path.join(data, reg[1]) if reg[0] == "files" else "",
                                      os.path.join(data, prof[1]) if prof[0] == "files" else "",
                                      os.path.join(data, "archive", "profiles"))
        elif is_folder and name not in fields:
            problems += check_outputs(name, path, since, words)
        elif is_folder:
            print(f"BY READING {name}: a folder collection this script does not know")
            by_reading += 1
        else:
            problems += check_csv(name, path, fields[name])

    if words is None:
        print("BY READING Never stored words: rules/language-guidelines.md is not next to the contract, so new editions and profiles are checked for them by reading")
        by_reading += 1

    reg = table.get("Evidence Registry", ("files", "evidence-registry.csv"))
    if reg[0] != "files":
        print(f"BY READING Run memory: the Evidence Registry is on {reg[0]}, so its System check rows are checked by reading")
    problems += check_run_memory(data, os.path.join(data, reg[1]) if reg[0] == "files" else "")

    # The competitor list is a content document; its group headings are a renamed field too (contract, Renamed fields).
    clist = table.get("Competitor List", ("files", "competitor-list.md"))
    cpath_list = os.path.join(data, clist[1]) if clist[0] == "files" else ""
    if cpath_list and os.path.isfile(cpath_list):
        old = re.findall(r"(?m)^(?:#{2,4} +|\*\*)(?:Tier \d\b|Your tiers\b|What each tier means\b)", open(cpath_list, encoding="utf-8").read())
        if old:
            print(f"RENAME    Competitor List: {len(old)} group heading(s) or title(s) still say tier. It still reads. Fix: rename each, for example Tier 1 to 1 · Direct competitors and Your tiers to Your groups. A digest offers once to do it for you.")
        # A listed competitor with no profile is not a fault: the run writes its starter profile (weekly-digest Step 7).
        prof = table.get("Competitor Profiles", ("files", "profiles/"))
        if prof[0] == "files":
            missing = without_profile(cpath_list, os.path.join(data, prof[1]))
            if missing:
                print(f"NO PROFILE Competitor Profiles: {len(missing)} listed competitor(s) without a profile: {', '.join(missing)}. The run writes a starter profile for each.")

    result = "well shaped" if problems == 0 else f"{problems} problem(s), see operating-rules.md section 11"
    if by_reading:
        result += f"; {by_reading} store(s) to check by reading"
    if PRINTED:
        result += f". {len(PRINTED)} thing(s) to fix in new content, each on a TO FIX line. The run lists them at its end."
    print(f"Result: {result}")
    return 0 if problems == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
