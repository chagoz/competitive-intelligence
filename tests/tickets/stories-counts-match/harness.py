"""Shared helpers for the stories-counts-match ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. Files are read from <pr_root>; every data folder and page
a test builds is written to a temp folder outside <pr_root> and removed after.
The data folders are built here, in code, never copied from <pr_root>. The
only <pr_root> files copied are the example pages C2 names
(docs/examples/groundline-stories-page.html, -digest-page.html,
-profiles-page.html), copied at test time. Every name is invented (Groundline
world, docs/examples/).

What the tests rely on (stated in criteria.md, Reading chosen):
- check-data is run as `python3 -I -B <pr_root>/scripts/check-data.py <data>
  --contract <pr_root>/docs/data-contract.md`, from <pr_root>.
- check-pages is run as `python3 -I -B <pr_root>/scripts/check-pages.py
  <page.html>`, from <pr_root>.
- A data folder is built from a base that holds every file store with its
  header row, the five outputs folders and a stories/ folder, then the files
  the test names.
"""
import datetime
import os
import re
import shutil
import subprocess
import sys
import tempfile

CHECK_DATA = "scripts/check-data.py"
CHECK_PAGES = "scripts/check-pages.py"
CONTRACT = "docs/data-contract.md"
GUIDELINES = "rules/language-guidelines.md"
EXAMPLES = {
    "stories": "docs/examples/groundline-stories-page.html",
    "digest": "docs/examples/groundline-digest-page.html",
    "profiles": "docs/examples/groundline-profiles-page.html",
}
TIMEOUT = 120

# Header rows of the file stores, as docs/data-contract.md names them today.
CSV_HEADERS = {
    "evidence-registry.csv": "Source,Check frequency,Company,Last checked,Notes,Priority,Source URL,Source type",
    "employee-list.csv": "Name,Company,Role,Seniority score,LinkedIn activity score,Combined score,LinkedIn URL,Last reviewed",
    "digest-impact.csv": ("Digest,Actions,Actions logged,Age at read (days),All-time comment reactions (read layer),"
                          "All-time commenters,All-time distinct reactors,All-time page comments (read layer),"
                          "All-time page views (read layer),All-time reactions (Slack),All-time reactors,All-time read on,"
                          "All-time replies (Slack),All-time viewers (read layer),Channel,Commenters,Date posted,"
                          "Emoji breakdown,Link to digest,Measurement status,Read-layer views 1 week,Read-layer views 24h,"
                          "Page comments 1 week,Page comments 24h,Reactions 1 week,Reactions 24h,Reactors,"
                          "Slack message link,Thread replies,Total page comments,Total reactions"),
    "digest-actions.csv": "Action,Type,Surface,Section,Person,Raised,Link,Status,Outcome,Digest",
    "read-layer-addresses.csv": "Output,Edition,Read layer,Address,Published on",
    "topic-log.csv": "Run date,Topic,Results,Found,Signals,Picked,Sources,Cause,Operator choice",
}
OUTPUTS = ("weekly", "flash", "monthly", "missions", "slack")


class Fail(Exception):
    pass


def main(fn):
    if len(sys.argv) != 2:
        print("usage: python3 test_Cn.py <pr_root>")
        sys.exit(1)
    root = os.path.realpath(sys.argv[1])
    scratch = tempfile.mkdtemp(prefix="scm-")
    try:
        errors = fn(root, scratch) or []
    except Fail as e:
        errors = [str(e)]
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        sys.exit(1)
    print("PASS")
    sys.exit(0)


def read(root, rel):
    try:
        with open(os.path.join(root, rel), encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read {rel}: {e}")


def short(out, n=900):
    out = (out or "").strip()
    return out if len(out) <= n else out[:n] + " ..."


def run(cmd, cwd):
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=TIMEOUT,
                           stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return None, "timed out"
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def check_data(root, data):
    script = os.path.join(root, CHECK_DATA)
    if not os.path.isfile(script):
        raise Fail(f"{CHECK_DATA} is missing")
    return run([sys.executable, "-I", "-B", script, data, "--contract", os.path.join(root, CONTRACT)], root)


def check_pages(root, page):
    script = os.path.join(root, CHECK_PAGES)
    if not os.path.isfile(script):
        raise Fail(f"{CHECK_PAGES} is missing")
    return run([sys.executable, "-I", "-B", script, page], root)


# ------------------------------------------------------------ data folders

_count = [0]


def data_folder(scratch, files):
    """Build a data folder in scratch: the base stores, then files, a dict of
    {path inside the data folder: text}. Returns its path."""
    _count[0] += 1
    d = os.path.join(scratch, f"data{_count[0]}")
    os.makedirs(os.path.join(d, "profiles"))
    os.makedirs(os.path.join(d, "stories"))
    for o in OUTPUTS:
        os.makedirs(os.path.join(d, "outputs", o))
    for name, header in CSV_HEADERS.items():
        with open(os.path.join(d, name), "w", encoding="utf-8") as f:
            f.write(header + "\n")
    for rel, text in files.items():
        p = os.path.join(d, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        mode = "a" if rel == "evidence-registry.csv" else "w"
        with open(p, mode, encoding="utf-8") as f:
            f.write(text)
    return d


def frontmatter(cid, name):
    return f"""---
Name: {name}
AI-native: No
Category: Claim evidence portal
Evidence sources: Release notes, help centre
Last updated: 2026-12-12
LinkedIn: none
Talk/Implement: Implement
Threat score: 4
Group: 1 · Direct
Group rationale: Same buyer, same review moment
Tracked Employees: none
Website: https://{cid}.example
---

## 🧭 What they are

{name} sells claim checks to the marketing leads we sell to.

"""


NEW_HEADER = ("| Date | Type | What happened | Talk/Implement | Threat | Source | Story | Read | Title |\n"
              "|---|---|---|---|---|---|---|---|---|\n")


def row(date, story, title):
    """A complete new-form Signal history row (nine cells) whose Story cell is story ('' for none)."""
    return (f"| {date} | Signal | They {title.lower()} | 🔧 Implement | 🔴 High 4/5 | "
            f"`Self-declared` `✅ Confirmed` release notes | {story} | 2026-12-12 | {title} |\n")


def new_profile(cid, name, rows, archived_note=""):
    """A new-form profile: the contract's nine Signal history columns, rows newest first."""
    body = frontmatter(cid, name) + "## 📈 Signal history\n\n" + NEW_HEADER + "".join(rows)
    if archived_note:
        body += "\n" + archived_note + "\n"
    return body


def old_profile(cid, name):
    """An old-form profile: its Signal history has no Story column."""
    return frontmatter(cid, name) + f"""## 📈 Signal history

| Date | Type | What happened | Talk/Implement | Source |
|---|---|---|---|---|
| 2026-10-28 | Signal | They listed 12 national transpositions | 🔧 Implement | `Self-declared` release notes |
| 2026-09-15 | Funding | They raised a seed round | | `Self-declared` newsroom |
| 2026-08-04 | Signal | They promised national coverage | 🗣️ Talk | `Self-declared` blog |
"""


def archive_profile(name, rows):
    """archive/profiles/<id>.md as scripts/archive-data.py writes it: same table header, moved rows."""
    return (f"# {name}, archive\n\n*What left the live profile, in the same format. Nothing here is read by a "
            "weekly digest or a flash report.*\n\n## Signal history\n\n" + NEW_HEADER + "".join(rows))


def story_row(company, story, steps, first, last):
    """A `Story: [name]` row of the Evidence Registry (Source type System check)."""
    return f"Story: {story},,{company},{last},\"Steps {steps}, first {first}\",,,System check\n"


def story_record(story, competitors, steps, first, latest):
    """stories/<slug>.md whose derived fields match the registry rows given."""
    return f"""---
Name: {story}
One line: Competitors build towards this, so buyers ask us about it.
Status: Growing
Competitors: {', '.join(competitors)}
Steps: {steps}
First step: {first}
Latest step: {latest}
Last updated: 2026-12-12
---

## Lede

Two steps so far, both shipped.

## Open question

Whether a second competitor follows.

## What it means for us

Buyers will ask where we stand.
"""


def slug(x):
    return re.sub(r"[^a-z0-9]+", "-", x.lower()).strip("-")


# ------------------------------------------------------------ reading check-data's output

def stories_line(out):
    """The store line for Stories ('<STATE> Stories: ...'), or None."""
    for line in (out or "").splitlines():
        if re.match(r"\s*[A-Z][A-Z ]*?\s+Stories:", line):
            return line.strip()
    return None


def count_lines(out, story, company):
    """The output lines that name the story and the company id (case aside)."""
    return [l.strip() for l in (out or "").splitlines()
            if story.lower() in l.lower() and re.search(r"(?<![\w-])" + re.escape(company) + r"(?![\w-])", l, re.I)]


def numbers(line):
    """The whole numbers standing alone in a line (not inside a date or a word)."""
    return set(re.findall(r"(?<![\w.-])(\d+)(?![\w-]|\.\d)", line))


def to_link_lines(out, story, company):
    """The TO LINK lines naming the story and the company id (case aside). A TO LINK line has the state word
    TO LINK at its start, or at the start of a detail line ('- TO LINK ...')."""
    return [l for l in count_lines(out, story, company) if re.match(r"(?:-\s*)?TO LINK\b", l)]


def to_link_errors(label, code, out, story, company, steps, counted):
    """Fewer linked rows than steps: one TO LINK line naming story, company, steps and counted; this is not a
    stop, so the Stories line is not MISSHAPED and a well-shaped folder exits 0."""
    errs = []
    lines = to_link_lines(out, story, company)
    if not lines:
        errs.append(f"{label}: no TO LINK line names the story '{story}' and the company {company}. "
                    f"Output: {short(out, 500)}")
    elif len(lines) > 1:
        errs.append(f"{label}: {len(lines)} TO LINK lines name '{story}' and {company}, not one: {lines}")
    elif not {str(steps), str(counted)} <= numbers(lines[0]):
        errs.append(f"{label}: the TO LINK line does not hold the step count {steps} and the row count {counted}, "
                    f"each standing alone: {lines[0]}")
    sl = stories_line(out)
    if sl is None:
        errs.append(f"{label}: no Stories line in the output: {short(out)}")
    elif sl.startswith("MISSHAPED"):
        errs.append(f"{label}: the Stories line reads MISSHAPED, but fewer linked rows than steps is a TO LINK, "
                    f"not a stop: {sl}")
    if code != 0:
        errs.append(f"{label}: check-data exits {code}, not 0: fewer linked rows than steps is not a stop. "
                    f"Output: {short(out)}")
    return errs


def no_link_errors(label, code, out, checks):
    """As many linked rows as steps, or more: the Stories line reads OK, exit 0, and no TO LINK line names a
    (story, company) of checks."""
    errs = []
    sl = stories_line(out)
    if sl is None or not sl.startswith("OK"):
        errs.append(f"{label}: the Stories line does not read OK although no story claims more steps than its "
                    f"rows: {sl!r}. Output: {short(out)}")
    for story, company in checks:
        bad = to_link_lines(out, story, company)
        if bad:
            errs.append(f"{label}: a TO LINK line names '{story}' and {company} although its rows cover its "
                        f"steps: {bad[0]}")
    if code != 0:
        errs.append(f"{label}: check-data exits {code}, not 0, on a well-shaped folder. Output: {short(out)}")
    return errs


# ------------------------------------------------------------ contract values

def new_editions_from(root):
    """The first date of a new edition, as the contract (Checked content) writes it."""
    m = re.search(r"name starts with a date on or after (\d{4}-\d{2}-\d{2})", read(root, CONTRACT))
    if not m:
        raise Fail(f"{CONTRACT} states no new-editions date ('name starts with a date on or after YYYY-MM-DD')")
    return datetime.date.fromisoformat(m.group(1))


def guideline_table(root, heading):
    """The rows under '### <heading>' in rules/language-guidelines.md as [(phrase, kind, instead)], or None
    when the heading is missing. A row's first cell is a backticked phrase."""
    text = read(root, GUIDELINES)
    part = re.split(r"(?m)^### " + re.escape(heading) + r"\b.*$", text, maxsplit=1)
    if len(part) < 2:
        return None
    rows = []
    for line in re.split(r"(?m)^#{1,3} |^---\s*$", part[1], maxsplit=1)[0].splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        m = re.fullmatch(r"`([^`]+)`", cells[0]) if len(cells) >= 3 else None
        if m:
            rows.append((m.group(1), cells[1].strip().lower(), cells[2]))
    return rows
