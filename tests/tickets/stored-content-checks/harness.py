"""Shared helpers for the stored-content-checks ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. Files are read from <pr_root>; every data folder a test
builds is written to a temp folder outside <pr_root> and removed after.
Fixtures are read from fixtures/ beside the tests, never from <pr_root>.

What the tests rely on (stated in criteria.md, Reading chosen):
- check-data is run as `python3 -I -B <pr_root>/scripts/check-data.py <data>
  --contract <pr_root>/docs/data-contract.md`, from <pr_root>, as CI runs it.
- A data folder is built from a base that holds every file store with its
  header row (the fields below) and the five outputs folders, then the
  fixture files the test names.
- A problem line is reported for something when one output line holds every
  needle given, compared in lower case.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FIXTURES = os.path.join(HERE, "fixtures")
DATA = os.path.join(FIXTURES, "data")
PAGES = os.path.join(FIXTURES, "pages")
MAIN_SCRIPT = os.path.join(FIXTURES, "main", "check-data.py")
MAIN_CONTRACT = os.path.join(FIXTURES, "main", "data-contract.txt")
CHECK_DATA = "scripts/check-data.py"
CHECK_PAGES = "scripts/check-pages.py"
CONTRACT = "docs/data-contract.md"
TIMEOUT = 120

# Header rows of the file stores, as docs/data-contract.md names them today
# (the same as tests/checks/check-data/pass/sample on main).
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
    scratch = tempfile.mkdtemp(prefix="scc-")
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


def fixture(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return f.read()


def short(out, n=700):
    out = (out or "").strip()
    return out if len(out) <= n else out[:n] + " ..."


_count = [0]


def data_folder(scratch, files):
    """Build a data folder in scratch: the base stores, then files, a dict of
    {path inside the data folder: text}. Returns its path."""
    _count[0] += 1
    d = os.path.join(scratch, f"data{_count[0]}")
    os.makedirs(os.path.join(d, "profiles"))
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


def run(cmd, cwd):
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=TIMEOUT,
                           stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return None, "timed out"
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def check_data(root, data, script=None, contract=None):
    script = script or os.path.join(root, CHECK_DATA)
    contract = contract or os.path.join(root, CONTRACT)
    if not os.path.isfile(script):
        raise Fail(f"{CHECK_DATA} is missing")
    return run([sys.executable, "-I", "-B", script, data, "--contract", contract], root)


def check_pages(root, args):
    script = os.path.join(root, CHECK_PAGES)
    if not os.path.isfile(script):
        raise Fail(f"{CHECK_PAGES} is missing")
    return run([sys.executable, "-I", "-B", script] + list(args), root)


def has_line(out, *needles):
    """True when one output line holds every needle (lower case)."""
    for line in (out or "").splitlines():
        low = line.lower()
        if all(n.lower() in low for n in needles):
            return True
    return False


def has_line_any(out, first, alternatives):
    """True when one output line holds first and at least one of alternatives."""
    for line in (out or "").splitlines():
        low = line.lower()
        if first.lower() in low and any(a.lower() in low for a in alternatives):
            return True
    return False


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise Fail(f"fixture edit: '{old[:60]}' is not found exactly once; the fixture is wrong")
    return text.replace(old, new)


SIGNAL_HEADER = "|---|---|---|---|---|---|---|---|---|\n"


def add_row(profile, row):
    """Insert a Signal history row at the top of the new-form table (newest first)."""
    return replace_once(profile, SIGNAL_HEADER, SIGNAL_HEADER + row + "\n")


def add_reality_item(profile, item):
    """Append an item at the end of the Reality check section."""
    return replace_once(profile, "\n## 🔧 What they actually do", "\n" + item.strip("\n") + "\n\n## 🔧 What they actually do")


def problem_lines(out):
    """The lines that compare between main's script and the pull request's:
    MISSHAPED, MISSING, STOP and RENAME lines and the '- ' detail lines."""
    keep = []
    for line in (out or "").splitlines():
        s = line.strip()
        if re.match(r"(MISSHAPED|MISSING|STOP|RENAME)\b", s) or s.startswith("- "):
            keep.append(" ".join(s.split()))
    return keep


# New content: faults are TO FIX lines, never a misshaped store (criteria.md, Reading chosen).
LABEL = "TO FIX"
FIX_WORDS = re.compile(r"\b(write|remove|add|replace|must|use|delete|drop|fill|put|split|change|move|rewrite)\b",
                       re.I)
GLUED = re.compile(r",\s*(write|remove|use|add|delete|drop|keep|say|leave|put)\b", re.I)
_QUOTED = re.compile(r"'[^']*'|\"[^\"]*\"|`[^`]*`|“[^”]*”|‘[^’]*’")


def to_fix_lines(out):
    """The lines that start with the TO FIX label (leading spaces allowed)."""
    return [l.strip() for l in (out or "").splitlines() if l.strip().startswith(LABEL)]


def to_fix(out, *needles):
    """True when one TO FIX line holds every needle (lower case)."""
    return any(all(n.lower() in l.lower() for n in needles) for l in to_fix_lines(out))


def to_fix_any(out, first, alternatives):
    """True when one TO FIX line holds first and at least one of alternatives."""
    return any(first.lower() in l.lower() and any(a.lower() in l.lower() for a in alternatives)
               for l in to_fix_lines(out))


def misshaped_lines(out):
    """Lines that make the store misshaped or stop it: MISSHAPED, MISSING, STOP."""
    return [l.strip() for l in (out or "").splitlines() if re.match(r"\s*(MISSHAPED|MISSING|STOP)\b", l)]


def not_misshaped(out, code, what):
    """Errors when new-content faults changed the exit code or made the store misshaped."""
    errors = []
    if code != 0:
        errors.append(f"check-data.py on {what} exits {code}; faults in new content are TO FIX lines and leave "
                      "the exit code at 0:\n" + short(out, 500))
    bad = misshaped_lines(out)
    if bad:
        errors.append(f"check-data.py on {what} prints a MISSHAPED, MISSING or STOP line; faults in new content "
                      f"never make the store misshaped: {bad[0]}")
    return errors


def plain_faults(line):
    """What makes a TO FIX line not plain words: ISO, a semicolon joining sentences, a second idea glued on
    after a comma, no full stop, no fix.
    Text in quotes (a value copied from the file) is not judged."""
    text = _QUOTED.sub("''", line[len(LABEL):] if line.startswith(LABEL) else line)
    faults = []
    if re.search(r"\bISO\b", text, re.I):
        faults.append("says ISO")
    if ";" in text:
        faults.append("joins sentences with a semicolon")
    if GLUED.search(text):
        faults.append("glues a second idea on after a comma (as \", write Moderate\")")
    if not line.rstrip().endswith("."):
        faults.append("does not end with a full stop")
    if not FIX_WORDS.search(text):
        faults.append("names no fix (no word such as Write, Remove, Add, Use or must)")
    return faults
