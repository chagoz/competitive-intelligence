"""C10: skills/weekly-digest/digest_check.py in payload mode exits 1 on a
digest that breaks any of the forms in C2 to C9, and exits 0 on the example
digest. The SKILL.md copy and the .py file are identical.

- The copy in skills/weekly-digest/SKILL.md is the ```python block under the
  "## Check script" heading. It must equal digest_check.py, trailing
  whitespace at the very end ignored.
- `python3 digest_check.py payload <example>` (no other flag) exits 0 on
  docs/examples/groundline-weekly-digest.md.
- Broken fixtures are built in a temp folder from the pull request's example
  digest, one change each, and each must exit 1 under the same command:
    C2  an emoji added to the opening subtitle
    C3  a number added to the first Three things title
    C3  a closing full stop added to the first Three things title
    C4  the first tracker row's status word replaced with "Still open"
    C4  a Closed row placed before an Open row
    C5  the "Other competitors" label line removed
    C5  the first such row's Quiet or Unconfirmed replaced with "Silent"
    C6  a gap line not in the fixed form added at the end of Regulation
        watch: "*Sorrel's careers page could not be read this week.*"
    C7  the first opportunity's kind line removed
    C7  the first opportunity's kind replaced with "Market angle"
    C8  the first watch list title joined with its watch line on one line
    C8  the first watch list title written without bold
    C9  a date added to the page title: ", 30 November 2026"
  A fixture that cannot be built (the example lacks the part it changes)
  is a failure too.
The script runs as `python3 -I -B digest_check.py payload <file>` from the
temp folder, 60 seconds at most each.
Exit 0 pass, 1 fail.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

KINDS = ["Sales point", "Content angle", "Product signal"]


def bounds(lines, name):
    start = None
    for i, l in enumerate(lines):
        lvl, n = h.heading_name(l)
        if start is None and lvl == 2 and name in n:
            start = i + 1
        elif start is not None and lvl is not None and lvl <= 2:
            return start, i
        elif start is not None and name == "next week watch list" and (h.is_divider(l) or l.strip().startswith("\U0001F31F")):
            return start, i
    if start is None:
        raise h.Fail(f"no section '{name}' in the example digest")
    return start, len(lines)


def first(lines, a, b, pred, what):
    for i in range(a, b):
        if pred(lines[i]):
            return i
    raise h.Fail(f"cannot build the fixture: the example digest has no {what}")


def is_title(l):
    s = l.strip()
    return bool(s) and not s.startswith(">") and not h.is_grey(s) and bool(
        re.match(r"^(#{3,6}\s|\d+[.)]\s|(?:[-+*]\s+)?\*\*)", s))


def kind_of(l):
    s = h.strip(re.sub(r"^#{1,6}\s+", "", l.strip())).rstrip(":").strip()
    return s if s in KINDS else None


def row_start(word):
    return lambda l: bool(re.match(r"^" + word + r"\b", h.strip(l)))


def f_subtitle(L):
    t = h.title_line("\n".join(L))
    i = L.index(t) + 1
    while not L[i].strip() or h.is_divider(L[i]):
        i += 1
    s = L[i]
    L[i] = (s[0] + "\U0001F33F " + s[1:]) if s[:1] in "*_" else "\U0001F33F " + s


def three_title(L):
    a, b = bounds(L, "three things to remember")
    return first(L, a, b, is_title, "title in Three things to remember")


def f_number(L):
    i = three_title(L)
    s = L[i]
    m = re.match(r"^(\s*(?:#{3,6}\s+|[-+*]\s+)?(?:\*\*)?)(.*)$", s)
    L[i] = m.group(1) + "1. " + m.group(2)


def f_stop(L):
    i = three_title(L)
    s = L[i]
    if re.match(r"^\s*#{3,6}\s", s):
        L[i] = s.rstrip() + "."
    else:
        L[i] = re.sub(r"\*\*(.+?)\*\*", lambda m: "**" + m.group(1).rstrip(".") + ".**", s, count=1)


def tracker_rows(L):
    a, b = bounds(L, "follow-up tracker")
    return a, b


def f_still_open(L):
    a, b = tracker_rows(L)
    i = first(L, a, b, lambda l: row_start("Open")(l) or row_start("Closed")(l), "Follow-up tracker row opening with Open or Closed")
    L[i] = re.sub(r"\b(Open|Closed)\b", "Still open", L[i], count=1)


def f_order(L):
    a, b = tracker_rows(L)
    opens = [i for i in range(a, b) if row_start("Open")(L[i])]
    closed = [i for i in range(a, b) if row_start("Closed")(L[i])]
    if opens:
        i = opens[0]
        L.insert(i, re.sub(r"\bOpen\b", "Closed", L[i], count=1))
    elif closed:
        i = closed[-1]
        L.insert(i + 1, re.sub(r"\bClosed\b", "Open", L[i], count=1))
    else:
        raise h.Fail("cannot build the fixture: the Follow-up tracker has no Open or Closed row")


def other_label(L):
    a, b = bounds(L, "competitor pulse")
    return first(L, a, b, lambda l: h.strip(re.sub(r"^#{1,6}\s+", "", l.strip())).rstrip(":").strip() == "Other competitors",
                 "'Other competitors' label in Competitor pulse"), b


def f_no_label(L):
    i, _ = other_label(L)
    del L[i]


def f_silent(L):
    i, b = other_label(L)
    j = first(L, i + 1, b, lambda l: re.search(r"\b(Quiet|Unconfirmed)\b", l), "row under 'Other competitors'")
    L[j] = re.sub(r"\b(Quiet|Unconfirmed)\b", "Silent", L[j], count=1)


def f_gap(L):
    a, b = bounds(L, "regulation watch")
    while b > a and (not L[b - 1].strip() or h.is_divider(L[b - 1])):
        b -= 1
    L[b:b] = ["", "*Sorrel's careers page could not be read this week.*"]


def kind_line(L):
    a, b = bounds(L, "opportunities")
    return first(L, a, b, kind_of, "opportunity kind line")


def f_no_kind(L):
    del L[kind_line(L)]


def f_bad_kind(L):
    i = kind_line(L)
    L[i] = L[i].replace(kind_of(L[i]), "Market angle", 1)


def watch_title(L):
    a, b = bounds(L, "next week watch list")
    i = first(L, a, b, lambda l: re.match(r"^(?:[-+*]\s+)?\*\*[^*]+?\*\*:?\s*\\?\s*$", l.strip()), "bold title in the watch list")
    j = first(L, i + 1, b, lambda l: l.strip(), "watch line under a watch list title")
    return i, j


def f_join(L):
    i, j = watch_title(L)
    L[i] = L[i].rstrip().rstrip("\\").rstrip() + " " + L[j].strip()
    del L[j]


def f_unbold(L):
    i, _ = watch_title(L)
    L[i] = L[i].replace("**", "")


def f_date(L):
    t = h.title_line("\n".join(L))
    L[L.index(t)] = t.rstrip() + ", 30 November 2026"


FIXTURES = [
    ("C2 emoji in the opening subtitle", f_subtitle),
    ("C3 number in an item title", f_number),
    ("C3 closing full stop on an item title", f_stop),
    ("C4 'Still open' as a tracker status", f_still_open),
    ("C4 a Closed row before an Open row", f_order),
    ("C5 no 'Other competitors' label", f_no_label),
    ("C5 a quiet row without Quiet or Unconfirmed", f_silent),
    ("C6 a gap line not in the fixed form", f_gap),
    ("C7 an opportunity without its kind line", f_no_kind),
    ("C7 an opportunity with an unknown kind", f_bad_kind),
    ("C8 watch list title and watch line on one line", f_join),
    ("C8 watch list title not bold", f_unbold),
    ("C9 a date in the page title", f_date),
]


def check(tmp, script, path):
    try:
        r = subprocess.run([sys.executable, "-I", "-B", script, "payload", path], cwd=tmp,
                           capture_output=True, text=True, timeout=60)
    except subprocess.TimeoutExpired:
        return None, "timed out"
    return r.returncode, (r.stdout + r.stderr).strip()


def run(root):
    errors = []
    script_src = os.path.join(root, h.SCRIPT)
    py = h.read(root, h.SCRIPT)
    skill = h.read(root, h.SKILL)
    m = re.search(r"^## Check script\b.*?^```python\n(.*?)^```", skill, re.S | re.M)
    if not m:
        errors.append(f"{h.SKILL} has no ```python block under '## Check script'")
    elif m.group(1).rstrip() != py.rstrip():
        errors.append(f"{h.SKILL}'s check script and {h.SCRIPT} are not identical")
    text = h.example(root)
    tmp = tempfile.mkdtemp(prefix="digest-store-format-")
    try:
        script = os.path.join(tmp, "digest_check.py")
        shutil.copyfile(script_src, script)
        ex = os.path.join(tmp, "example.md")
        with open(ex, "w", encoding="utf-8") as f:
            f.write(text)
        code, out = check(tmp, script, ex)
        if code != 0:
            errors.append(f"payload mode on the example digest exits {code}, not 0: {out[-300:]}")
        for n, (label, fn) in enumerate(FIXTURES, 1):
            L = text.splitlines()
            try:
                fn(L)
            except h.Fail as e:
                errors.append(f"{label}: {e}")
                continue
            p = os.path.join(tmp, f"fixture-{n}.md")
            with open(p, "w", encoding="utf-8") as f:
                f.write("\n".join(L) + "\n")
            code, out = check(tmp, script, p)
            if code != 1:
                errors.append(f"{label}: payload mode exits {code}, not 1")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return errors


if __name__ == "__main__":
    h.main(run)
