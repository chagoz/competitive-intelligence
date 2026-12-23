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


# Collections the weekly digest creates on its first write when they are missing:
# a folder set up before they existed is not misshaped for lacking them.
CREATED_BY_RUN = {"Topic log", "Stories"}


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


def check_items(text):
    """Check a profile body's new items (contract, Items in files). Return (problems, old item count)."""
    body = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    problems, old = [], 0
    for sec in re.split(r"(?m)^## ", body)[1:]:
        head, _, rest = sec.partition("\n")
        if "Signal history" in head:
            # Columns by position: Date, Type, What happened, Talk/Implement, Threat, Source, Story, Read, Title.
            for line in rest.splitlines():
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if len(cells) >= 8 and re.fullmatch(r"\d{4}-\d{2}-\d{2}", cells[0]) and cells[7]:
                    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", cells[7]) or len(cells) < 9 or not cells[8]:
                        problems.append(f"Signal history {cells[0]}: a new row needs an ISO Read date and a Title")
                    elif TYPE_LABEL.match(cells[8] + " "):
                        problems.append(f"Signal history {cells[0]}: title starts with a type word")
            continue
        if NOT_ITEMS.search(head):
            continue
        changed, reality = bool(re.search(r"What changed|Latest moves|Changelog since last scan", head)), "Reality check" in head
        new_in_changed = 0
        lead = re.split(r"(?m)^### ", rest)[0]
        loose = [k for k in re.findall(r"(?m)^- ([A-Za-z/ ]+): ", lead) if k in ITEM_PARTS]
        if loose:
            problems.append(f"{head.strip()}: item parts ({', '.join(loose)}) with no title above them")
        for block in re.split(r"(?m)^### ", rest)[1:]:
            title, _, inner = block.partition("\n")
            title = title.strip()
            parts = dict(re.findall(r"(?m)^- ([A-Za-z/ ]+): (.*)$", inner))
            if "Read" not in parts:
                old += 1
                continue
            where = f"{head.strip()} / {title[:50]}"
            if len(re.findall(r"(?m)^- Read: ", inner)) > 1:
                problems.append(f"{where}: two items under one title, one has lost its title")
            text_lines = [l for l in inner.splitlines() if l.strip() and not l.startswith("- ")]
            if not title:
                problems.append(f"{where}: no title")
            if title.endswith(".") or TYPE_LABEL.match(title) or re.match(r"\d+[.)] ", title):
                problems.append(f"{where}: title ends with a period, starts with a number or a type word")
            if not text_lines:
                problems.append(f"{where}: no body")
            elif TYPE_LABEL.match(text_lines[0]):
                problems.append(f"{where}: body starts with a type word")
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", parts["Read"].strip()):
                problems.append(f"{where}: Read is not an ISO date")
            if reality:
                if not title.endswith("?"):
                    problems.append(f"{where}: a reality check title is a question ending with ?")
                if not re.match(r"(Talk|Implement)\b", parts.get("Verdict", "")):
                    problems.append(f"{where}: no Verdict starting with Talk or Implement")
            if changed and "Status" not in parts:
                new_in_changed += 1
        if new_in_changed > 3:
            problems.append(f"{head.strip()}: {new_in_changed} items, at most three")
    return problems, old


def check_profiles(path, want, renamed=None):
    renamed = renamed or {}
    norm = lambda x: re.sub(r"[^a-z0-9]+", "_", x.lower()).strip("_")
    old_to_new = {norm(o): n for o, n in renamed.items()}
    names = sorted(os.listdir(path))
    profiles = [n for n in names if n.endswith(".md") and os.path.isfile(os.path.join(path, n))]
    others = [n for n in names if n not in profiles and not n.startswith(".")]
    bad, renames, old_values, old_items = [], set(), {}, 0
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
        item_problems, old = check_items(open(os.path.join(path, n), encoding="utf-8-sig").read())
        bad += [f"{n} ({x})" for x in item_problems]
        old_items += old
        value = group_value(os.path.join(path, n))
        if value is not None and not re.match(r"[1-5] · ", value):
            old_values[value] = old_values.get(value, 0) + 1
    bad += [f"{n} (not a markdown profile)" for n in others]
    state = "OK       " if not bad else "MISSHAPED"
    note = " (empty)" if not profiles else ""
    print(f"{state} Competitor Profiles: {len(profiles)} profiles{note}")
    for b in bad:
        print(f"          - {b}")
    if old_items:
        print(f"OLD FORM  Competitor Profiles: {old_items} item(s) written before items kept their parts apart. They still read and stay as written; a run rewrites one only when it reads its source again.")
    for r in sorted(renames):
        print(f"RENAME    Competitor Profiles: an old field name is still in use, {r}. It still reads. Fix: rename the key in each profile's frontmatter. A digest offers once to do it for you.")
    for v, count in sorted(old_values.items()):
        print(f"RENAME    Competitor Profiles: an old group value is still in use, {v} ({count} profile(s)). It still reads. Fix: write it as its group, 1 · Direct to 5 · Alternatives. A digest offers once to do it for you.")
    return len(bad)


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


def check_stories(path, want, registry_path):
    """Stories (docs/data-contract.md, templates/story-template.md): each record's
    derived fields must match its Story: rows in the Evidence Registry, and every
    story with three steps on a company must have a record."""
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
    unlisted = sorted(k for k, v in by_story.items() if k not in seen and max(s for _, s, _ in v) >= 3)
    for k in unlisted:
        bad.append(f"{k}: a visible story with no record")
    state = "OK       " if not bad else "MISSHAPED"
    print(f"{state} Stories: {len(names)} stories" + (" (empty)" if not names else ""))
    for b in bad:
        print(f"          - {b}")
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
    names = sorted(n for n in os.listdir(runs) if n.endswith(".md"))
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


def check_outputs(name, path):
    editions = sorted(n for n in os.listdir(path) if n.endswith(".md"))
    latest = f", latest {editions[-1]}" if editions else " (empty)"
    print(f"OK        {name}: {len(editions)} files{latest}")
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
                print(f"NOT YET   {name}: {location} not found. The next weekly digest creates it.")
                continue
            print(f"MISSING   {name}: {location} not found")
            problems += 1
        elif name == "Competitor Profiles":
            problems += check_profiles(path, fields["Competitor Profiles"], renamed)
        elif name == "Stories":
            reg = table.get("Evidence Registry", ("files", "evidence-registry.csv"))
            problems += check_stories(path, fields["Stories"], os.path.join(data, reg[1]) if reg[0] == "files" else "")
        elif is_folder and name not in fields:
            problems += check_outputs(name, path)
        elif is_folder:
            print(f"BY READING {name}: a folder collection this script does not know")
            by_reading += 1
        else:
            problems += check_csv(name, path, fields[name])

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

    result = "well shaped" if problems == 0 else f"{problems} problem(s), see operating-rules.md section 11"
    if by_reading:
        result += f"; {by_reading} store(s) to check by reading"
    print(f"Result: {result}")
    return 0 if problems == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
