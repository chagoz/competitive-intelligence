"""Shared helpers for the every-row-talk-implement ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. Files are read from <pr_root>; every data folder a test
builds is written to a temp folder outside <pr_root> and removed after. The
data folders are built here, in code, never copied from <pr_root> or from any
real data. Every name is invented (Groundline world, as in the other ticket
tests: Inkhaus, Claimwise, Sorrel, Cyclometric).

What the tests rely on (stated in criteria.md, Reading chosen):
- check-data is run as `python3 -I -B <pr_root>/scripts/check-data.py <data>
  --contract <pr_root>/docs/data-contract.md`, from <pr_root>.
- render-profiles is run as `python3 -I -B <pr_root>/scripts/render-profiles.py
  <profiles folder> <out.html>`, from <pr_root>.
- A data folder holds every file store with its header row, the five outputs
  folders and stories/, then the profiles the test names.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

CHECK_DATA = "scripts/check-data.py"
MIGRATE = "scripts/migrate-profiles.py"
RENDER = "scripts/render-profiles.py"
CONTRACT = "docs/data-contract.md"
TIMEOUT = 120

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
COMPANY_EVENTS = ("Funding", "Acquisition", "Partnership", "Integration", "Senior hire", "Ownership change",
                  "Positioning")


class Fail(Exception):
    pass


def main(fn):
    if len(sys.argv) != 2:
        print("usage: python3 test_Cn.py <pr_root>")
        sys.exit(1)
    root = os.path.realpath(sys.argv[1])
    scratch = tempfile.mkdtemp(prefix="erti-")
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


def script(root, rel):
    p = os.path.join(root, rel)
    if not os.path.isfile(p):
        raise Fail(f"{rel} is missing")
    return p


def check_data(root, data):
    return run([sys.executable, "-I", "-B", script(root, CHECK_DATA), data, "--contract",
                os.path.join(root, CONTRACT)], root)


def migrate(root, profiles):
    return run([sys.executable, "-I", "-B", script(root, MIGRATE), profiles, "--write"], root)


def render(root, profiles, out):
    return run([sys.executable, "-I", "-B", script(root, RENDER), profiles, out], root)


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
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
    return d


def frontmatter(cid, name, extra=""):
    return f"""---
Name: {name}
AI-native: No
Category: Claim evidence portal
Evidence sources: Release notes, newsroom
Last updated: 2026-12-12
LinkedIn: none
Talk/Implement: Implement
Threat score: 3
Group: 1 · Direct
Group rationale: Same buyer, same review moment
Tracked Employees: none
Website: https://{cid}.example
{extra}---

## 🧭 What they are

{name} sells claim checks to the marketing leads we sell to.

"""


NEW_HEADER = ("| Date | Type | What happened | Talk/Implement | Threat | Source | Story | Read | Title |\n"
              "|---|---|---|---|---|---|---|---|---|\n")
OLD_HEADER_GRADE = ("| Date | Type | What happened | Grade | Source |\n"
                    "|---|---|---|---|---|\n")
OLD_HEADER_TI = ("| Date | Type | What happened | Talk/Implement | Source |\n"
                 "|---|---|---|---|---|\n")

SRC = "`Self-declared` `✅ Confirmed` newsroom"


def mark(ti):
    return {"Talk": "🗣️ Talk", "Implement": "🔧 Implement", "": ""}[ti]


def new_row(date, typ, what, ti, threat, title, read="2026-12-12"):
    """A new row of a new-form table: Read and Title filled (is_new_row)."""
    return f"| {date} | {typ} | {what} | {mark(ti)} | {threat} | {SRC} |  | {read} | {title} |\n"


def old_new_form_row(date, typ, what, ti):
    """An old row of a new-form table: Threat, Story, Read and Title empty."""
    return f"| {date} | {typ} | {what} | {mark(ti)} |  | {SRC} |  |  |  |\n"


def old_row(date, typ, what, ti):
    """A row of an old five-column table."""
    return f"| {date} | {typ} | {what} | {mark(ti)} | {SRC} |\n"


def profile(cid, name, header, rows, extra="", working_record=False):
    """A profile whose Signal history holds header and rows. working_record puts the table under
    `### 📒 Signal history` inside the Working record, as seven real profiles keep it."""
    body = frontmatter(cid, name, extra)
    if working_record:
        body += ("## 🗂️ Working record\n\n#### **Working record: signal history and older detail**\n\n"
                 "### 📒 Signal history\n\n")
    else:
        body += "## 📈 Signal history\n\n"
    return body + header + "".join(rows) + "\n"


# ------------------------------------------------------------ reading check-data's output

def state_lines(out, word):
    """Lines whose state word is `word` (at the start of the line, or of a detail line '- WORD ...')."""
    return [l.strip() for l in (out or "").splitlines() if re.match(r"\s*(?:-\s*)?" + re.escape(word) + r"\b", l)]


def names_file(line, cid):
    return re.search(r"(?<![\w-])" + re.escape(cid) + r"(?:\.md)?(?![\w-])", line, re.I) is not None


def names_date(line, date):
    return re.search(r"(?<![\d-])" + re.escape(date) + r"(?![\d-])", line) is not None


def profiles_line(out):
    for line in (out or "").splitlines():
        if re.match(r"\s*[A-Z][A-Z ]*?\s+Competitor Profiles:", line):
            return line.strip()
    return None
