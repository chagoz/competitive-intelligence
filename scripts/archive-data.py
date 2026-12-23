#!/usr/bin/env python3
"""Move data older than the archive window to archive/, with a summary left behind.

Usage:
  python3 scripts/archive-data.py <data folder> [--months 6] [--today YYYY-MM-DD]
                                   [--apply | --out <folder>]

Applies docs/data-contract.md, Archive, on the files backend. Without --apply
or --out it only plans: it prints the one line shown to the operator and one
line per file, and changes nothing. With --out it writes every file it would change or
create under that folder, at the same relative path, so a run can write each
one back with the project's write tool. With --apply it changes the data
folder in place.

A moved output or run record leaves a one-line stub, so numbering holds. What
later runs remember lives in configuration.md, competitor-list.md and the
Evidence Registry, which never move.

What moves, when older than the window:
  - Signal history rows on a profile (by event date). The newest row stays.
  - Dated blocks of a profile's Working record (a #### block whose title
    carries a date). The newest note holding open questions stays.
  - Digest Impact Tracker rows (by Date posted, else by the digest's date).
  - Digest Actions rows that are Landed or Dropped (by Raised).
  - Past outputs in outputs/ (by the date that starts the file name). The
    newest file of each output stays. A moved output leaves a one-line stub.
  - Run records in runs/, the same way as outputs.

Nothing is ever deleted: each moved part is appended to its file under
archive/, in the same plain format. Each live file keeps one summary line.
Run it twice and the second run moves nothing.
"""
import csv
import io
import os
import re
import sys
from datetime import date

MONTHS = {m: i for i, m in enumerate(
    "january february march april may june july august september october november december".split(), 1)}
ISO = re.compile(r"\b(\d{4})-(\d{2})-(\d{2})\b")
MONTH = re.compile(r"\b(?:(\d{1,2})\s+)?(January|February|March|April|May|June|July|August|September|October|November|December)\b(?:\s+(\d{1,2})\b(?:\s+to\s+(\d{1,2})\b)?)?")
YEAR = re.compile(r"\b(19|20)\d{2}\b")
CLOSED_STATUSES = {"landed", "dropped"}
SUMMARY = re.compile(r"^\*Before \d{4}-\d{2}-\d{2}:.*\*\s*$", re.M)
STUB = "*Moved to archive"


def dates_in(text):
    """Every date written in a text: ISO, or long form with the year after it
    (October 22, 2026; 22 October 2026; October 5 to 19, 2026; September 2026, read as its last day)."""
    found = [date(int(y), int(m), int(d)) for y, m, d in ISO.findall(text)]
    for m in MONTH.finditer(text):
        year = YEAR.search(text, m.end())
        if not year:
            continue
        day = m.group(4) or m.group(1) or m.group(3)
        try:
            mo, y = MONTHS[m.group(2).lower()], int(year.group(0))
            found.append(date(y, mo, int(day)) if day else month_end(y, mo))
        except ValueError:
            pass
    return found


def month_end(y, m):
    return date(y, m, [31, 29 if y % 4 == 0 and (y % 100 or y % 400 == 0) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1])


def row_date(row):
    """The date in a Signal history row's first cell. A partial date counts as its last day; undated is None."""
    cell = row.strip().strip("|").split("|", 1)[0].strip()
    m = re.fullmatch(r"(\d{4})(?:-(\d{2})(?:-(\d{2}))?|-Q([1-4]))?", cell)
    if not m:
        return None
    y = int(m.group(1))
    if m.group(3):
        return date(y, int(m.group(2)), int(m.group(3)))
    if m.group(2):
        return month_end(y, int(m.group(2)))
    if m.group(4):
        return month_end(y, int(m.group(4)) * 3)
    return date(y, 12, 31)


def cutoff_for(today, months):
    y, m = today.year, today.month - months
    while m < 1:
        y, m = y - 1, m + 12
    day = min(today.day, [31, 29 if y % 4 == 0 and (y % 100 or y % 400 == 0) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1])
    return date(y, m, day)


# ---------- profiles ----------



def split_profile(text):
    """Return (before, header_lines, rows, after) around the Signal history table, or None."""
    m = re.search(r"^#{2,3} [^\n]*Signal history[^\n]*\n", text, re.M)
    if not m:
        return None
    lines = text[m.end():].split("\n")
    i = 0
    pre = []
    while i < len(lines) and not lines[i].startswith("|"):
        if lines[i].startswith("#"):
            return None
        pre.append(lines[i])
        i += 1
    header = lines[i:i + 2]
    i += 2
    rows = []
    while i < len(lines) and lines[i].startswith("|"):
        rows.append(lines[i])
        i += 1
    return text[:m.end()] + "\n".join(pre) + ("\n" if pre else ""), header, rows, "\n".join(lines[i:])


def split_blocks(after):
    """Split the text after the Signal history table into (lead, [blocks]) on #### headings."""
    parts = re.split(r"(?m)^(?=#### )", after)
    return parts[0], parts[1:]


def block_date(block):
    title = block.split("\n", 1)[0]
    ds = dates_in(title)
    return max(ds) if ds else None


def has_open_questions(block):
    """A note that holds an Open questions heading of its own."""
    return re.search(r"^\*\*Open questions\*\*\s*$|^#{2,5} [^\n]*Open questions", block, re.I | re.M) is not None


# Signal history types that are signals, not corporate events (analysis-rules.md §2.5).
NOT_CORPORATE = {"signal", "event", "change", "claim"}


def corporate_events(rows, limit=3):
    events = []
    for r in rows:
        cells = [c.strip() for c in r.strip().strip("|").split("|")]
        if len(cells) >= 3 and cells[1] and cells[1].lower() not in NOT_CORPORATE:
            what = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", cells[2])
            what = re.split(r"(?<=[a-z0-9)])\.\s", re.sub(r'["\u201c\u201d]', "", what), maxsplit=1)[0].strip()
            words = what.split()
            what = " ".join(words[:12]).rstrip(".,;:") + ("..." if len(words) > 12 else "")
            grade = re.search(r"\b(Implement|Talk)\b", cells[3], re.I) if len(cells) > 3 else None
            mark = grade.group(1).capitalize() if grade else ""
            events.append((cells[0], f"{cells[1]} {cells[0][:7]}{f' ({mark})' if mark else ''}, {what}"))
    events.sort(reverse=True)
    return [e[1] for e in events[:limit]]


def archive_profile(path, rel, archive_root, cutoff, today):
    text = open(path, encoding="utf-8").read()
    parts = split_profile(text)
    if not parts:
        return None
    before, header, rows, after = parts
    foot = re.search(r"\n---\n+(?:\*[^\n]*\*\s*\n?)+\s*\Z", after)
    footer = after[foot.start():] if foot else ""
    after = after[:foot.start()] + "\n" if foot else after
    lead, blocks = split_blocks(after)
    # The newest row, as the latest-signal fields read it: the latest full ISO date, the first listed on a tie;
    # with no full date, the first row of the table.
    # Rows and notes are chosen by position, so two identical rows are never confused.
    full = [i for i, r in enumerate(rows) if re.match(r"^\|\s*\d{4}-\d{2}-\d{2}\s*\|", r)]
    newest = max(full, key=lambda i: (row_date(rows[i]), -i)) if full else (0 if rows else None)
    move_r = {i for i, r in enumerate(rows) if i != newest and row_date(r) and row_date(r) < cutoff}
    with_questions = sorted((i for i, b in enumerate(blocks) if has_open_questions(b) and block_date(b)), key=lambda i: block_date(blocks[i]))
    current_questions = with_questions[-1] if with_questions else None
    move_b = {i for i, b in enumerate(blocks) if block_date(b) and block_date(b) < cutoff and i != current_questions}
    if not move_r and not move_b:
        return None
    old_rows = [r for i, r in enumerate(rows) if i in move_r]
    old_blocks = [b for i, b in enumerate(blocks) if i in move_b]
    kept_rows = [r for i, r in enumerate(rows) if i not in move_r]
    kept_blocks = [b for i, b in enumerate(blocks) if i not in move_b]

    apath = os.path.join(archive_root, rel)
    if os.path.exists(apath):
        atext = open(apath, encoding="utf-8").read()
        aparts = split_profile(atext)
        a_head, a_rows, a_after = (aparts[0], aparts[2], aparts[3]) if aparts else (atext, [], "")
        a_lead, a_blocks = split_blocks(a_after)
    else:
        name = re.search(r'^"?Name"?\s*:\s*"?([^"\n]+)"?', text, re.M)
        title = name.group(1) if name else os.path.splitext(os.path.basename(rel))[0]
        a_head = f"# {title}, archive\n\n*What left the live profile, in the same format. Nothing here is read by a weekly digest or a flash report.*\n\n## Signal history\n\n"
        a_rows, a_lead, a_blocks = [], "\n", []
    all_rows = sorted(a_rows + old_rows, key=row_date, reverse=True)
    all_blocks = a_blocks + [b if b.endswith("\n") else b + "\n" for b in old_blocks]
    hdr = header
    archive_text = a_head + "\n".join(hdr + all_rows) + "\n" + (a_lead if a_lead.strip() == "" else a_lead) + "".join(all_blocks)
    archive_text = re.sub(r"\n{3,}", "\n\n", archive_text)

    events = corporate_events(all_rows)
    line = (f"*Before {cutoff.isoformat()}: {len(all_rows)} signal{'' if len(all_rows) == 1 else 's'}"
            + (f" and {len(all_blocks)} working record note{'' if len(all_blocks) == 1 else 's'}" if all_blocks else "")
            + f" in archive/{rel}."
            + (f" Corporate events: {'; '.join(events)}" + ("" if events[-1].endswith(("...", "?", "!")) else ".") if events else "")
            + "*")
    lead_clean = SUMMARY.sub("", lead).strip("\n")
    new_after = "\n" + line + "\n" + ("\n" + lead_clean + "\n" if lead_clean else "") + "\n" + "".join(kept_blocks) + footer
    live_text = before + "\n".join(header + kept_rows) + "\n" + new_after
    live_text = re.sub(r"\n{3,}", "\n\n", live_text)
    detail = f"{len(old_rows)} signal{'' if len(old_rows) == 1 else 's'}, {len(old_blocks)} working record note{'' if len(old_blocks) == 1 else 's'}"
    return live_text, archive_text, detail


# ---------- collections ----------

def read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    return (rows[0], rows[1:]) if rows else ([], [])


def write_csv(header, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    w.writerow(header)
    w.writerows(rows)
    return buf.getvalue()


def archive_csv(path, rel, archive_root, cutoff, kind):
    header, rows = read_csv(path)
    if not header:
        return None
    col = {h.strip(): i for i, h in enumerate(header)}
    key = "Digest" if kind == "impact" else "Action"
    note = "Measurement status" if kind == "impact" else "Status"

    def is_summary(r):
        return len(r) > col[note] and r[col[note]].strip().lower() == "archived"

    def old(r):
        if is_summary(r):
            return False
        if kind == "actions":
            if r[col["Status"]].strip().lower() not in CLOSED_STATUSES:
                return False
            ds = dates_in(r[col["Raised"]])
        else:
            ds = dates_in(r[col["Date posted"]]) or dates_in(r[col["Digest"]])
        return bool(ds) and max(ds) < cutoff

    moving = [r for r in rows if old(r)]
    if not moving:
        return None
    apath = os.path.join(archive_root, rel)
    a_rows = read_csv(apath)[1] if os.path.exists(apath) else []
    a_rows += moving
    summary = [""] * len(header)
    if kind == "impact":
        summary[col["Digest"]] = f"before {cutoff.isoformat()}"
        summary[col["Measurement status"]] = "archived"
        summary[col["Link to digest"]] = f"archive/{rel}, {len(a_rows)} rows"
    else:
        summary[col["Action"]] = f"{len(a_rows)} closed actions raised before {cutoff.isoformat()}, in archive/{rel}"
        summary[col["Status"]] = "archived"
    kept = [r for r in rows if r not in moving and not is_summary(r)]
    return write_csv(header, [summary] + kept), write_csv(header, a_rows), f"{len(moving)} rows"


# ---------- outputs ----------

def archive_outputs(folder, rel, archive_root, cutoff, today):
    names = sorted(n for n in os.listdir(folder) if n.endswith(".md") and ISO.match(n))
    live = [n for n in names if not open(os.path.join(folder, n), encoding="utf-8").read().startswith(STUB)]
    newest = live[-1] if live else None
    moving = [n for n in live if n != newest and date.fromisoformat(n[:10]) < cutoff]
    changes = []
    for n in moving:
        body = open(os.path.join(folder, n), encoding="utf-8").read()
        target = f"archive/{rel}{n}"
        stub = f"{STUB}/{rel}{n} on {today.isoformat()}.*\n"
        changes.append((f"{rel}{n}", stub))
        changes.append((target, body))
    return changes, len(moving)


# ---------- main ----------

def main():
    args = sys.argv[1:]
    if not args or args[0].startswith("-"):
        print(__doc__.strip())
        return 2
    data = os.path.abspath(args[0])
    months, today, mode, out = 6, date.today(), "plan", None
    i = 1
    while i < len(args):
        if args[i] == "--months":
            months = int(args[i + 1]); i += 2
        elif args[i] == "--today":
            today = date.fromisoformat(args[i + 1]); i += 2
        elif args[i] == "--apply":
            mode = "apply"; i += 1
        elif args[i] == "--out":
            mode, out = "out", os.path.abspath(args[i + 1]); i += 2
        else:
            print(f"Unknown argument: {args[i]}"); return 2
    if not os.path.isdir(data):
        print(f"STOP: data folder not found: {data}")
        return 1
    cutoff = cutoff_for(today, months)
    archive_root = os.path.join(data, "archive")
    writes, lines = [], []
    totals = {"signals": 0, "blocks": 0, "rows": 0, "editions": 0, "runs": 0}

    pdir = os.path.join(data, "profiles")
    if os.path.isdir(pdir):
        for n in sorted(os.listdir(pdir)):
            if not n.endswith(".md"):
                continue
            rel = f"profiles/{n}"
            r = archive_profile(os.path.join(pdir, n), rel, archive_root, cutoff, today)
            if r:
                live, arch, detail = r
                writes += [(rel, live), (f"archive/{rel}", arch)]
                s, b = re.findall(r"\d+", detail)
                totals["signals"] += int(s); totals["blocks"] += int(b)
                lines.append(f"{rel}: {detail}")
    for rel, kind in (("digest-impact.csv", "impact"), ("digest-actions.csv", "actions")):
        p = os.path.join(data, rel)
        if os.path.isfile(p):
            r = archive_csv(p, rel, archive_root, cutoff, kind)
            if r:
                live, arch, detail = r
                writes += [(rel, live), (f"archive/{rel}", arch)]
                totals["rows"] += int(detail.split()[0])
                lines.append(f"{rel}: {detail}")
    odir = os.path.join(data, "outputs")
    if os.path.isdir(odir):
        for kind in sorted(os.listdir(odir)):
            folder = os.path.join(odir, kind)
            if os.path.isdir(folder):
                changes, count = archive_outputs(folder, f"outputs/{kind}/", archive_root, cutoff, today)
                if count:
                    writes += changes
                    totals["editions"] += count
                    lines.append(f"outputs/{kind}/: {count} editions")

    rdir = os.path.join(data, "runs")
    if os.path.isdir(rdir):
        changes, count = archive_outputs(rdir, "runs/", archive_root, cutoff, today)
        if count:
            writes += changes
            totals["runs"] += count
            lines.append(f"runs/: {count} run records")

    if not writes:
        print(f"Nothing older than {cutoff.isoformat()} to archive.")
        return 0
    def n(count, one, many):
        return f"{count} {one if count == 1 else many}"
    parts = []
    if totals["editions"]:
        parts.append(n(totals["editions"], "past edition", "past editions"))
    if totals["signals"]:
        parts.append(n(totals["signals"], "profile signal", "profile signals"))
    if totals["blocks"]:
        parts.append(n(totals["blocks"], "profile note", "profile notes"))
    if totals["rows"]:
        parts.append(n(totals["rows"], "tracker row", "tracker rows"))
    if totals["runs"]:
        parts.append(n(totals["runs"], "run record", "run records"))
    listed = ", ".join(parts[:-1]) + " and " + parts[-1] if len(parts) > 1 else parts[0]
    when = f"{cutoff.day} {cutoff.strftime('%B')} {cutoff.year}"
    print("📦 **Move old history to the archive?**")
    print(f"{listed[0].upper() + listed[1:]}, all from before {when}. They go to the archive folder. Nothing is deleted.")
    for l in lines:
        print(f"  - {l}")
    if mode == "plan":
        return 0
    root = data if mode == "apply" else out
    for rel, content in writes:
        p = os.path.join(root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8", newline="") as f:
            f.write(content)
    print(f"{'Applied' if mode == 'apply' else 'Written to ' + root}: {len(writes)} files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
