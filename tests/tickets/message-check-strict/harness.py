"""Shared helpers for the message-check-strict ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network. Every planted file is written to a copy of <pr_root> in a temp
folder outside <pr_root>, which is removed at the end. Every name used is
invented (Groundline world: Claimwise, Example Pay).
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

CHECK = "scripts/check-messages.py"
RUN_CHECKS = "scripts/run-checks.py"
GUIDE = "rules/language-guidelines.md"
METHOD_LINE = "Method names allowed as labels:"
EMOJI_HEAD = "THE EMOJI SYSTEM"
CHANGELOG = "CHANGELOG.md"
TIMEOUT = 300
SKIP_DIRS = {".git", "media", "node_modules", "__pycache__"}
SKIP_EXT = (".gif", ".png", ".jpg", ".jpeg", ".mp4", ".mov", ".webm", ".pdf", ".zip")

PLANT_SKILL = "skills/x/SKILL.md"
PLANT_TEMPLATE = "templates/x.md"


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


def read(root, rel):
    try:
        with open(os.path.join(root, rel), encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise Fail(f"cannot read {rel}: {e}")


def write(root, rel, text):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def workdir():
    return tempfile.mkdtemp(prefix="message-check-strict-")


def copy_root(root, dst, wipe=True):
    """A copy of root at dst. With wipe, every skills/*/SKILL.md and
    templates/*.md is removed, so only planted blocks are checked."""
    def ignore(d, names):
        return [n for n in names if n in SKIP_DIRS or n.lower().endswith(SKIP_EXT)]
    shutil.copytree(root, dst, ignore=ignore, symlinks=True)
    if wipe:
        sk = os.path.join(dst, "skills")
        if os.path.isdir(sk):
            for d in os.listdir(sk):
                p = os.path.join(sk, d, "SKILL.md")
                if os.path.isfile(p):
                    os.remove(p)
        tp = os.path.join(dst, "templates")
        if os.path.isdir(tp):
            for f in os.listdir(tp):
                p = os.path.join(tp, f)
                if f.endswith(".md") and os.path.isfile(p):
                    os.remove(p)
    return dst


def env():
    e = {k: v for k, v in os.environ.items() if not k.startswith("PYTHON")}
    e.update(PYTHONDONTWRITEBYTECODE="1", PYTHONNOUSERSITE="1")
    return e


def run_py(script, args, cwd):
    if not os.path.isfile(script):
        raise Fail(f"{script} does not exist")
    try:
        p = subprocess.run([sys.executable, "-I", "-B", script] + args, cwd=cwd,
                           capture_output=True, text=True, timeout=TIMEOUT, env=env(),
                           stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return None, f"timeout after {TIMEOUT}s"
    return p.returncode, p.stdout + p.stderr


def skills_mode(copy):
    """`python3 <copy>/scripts/check-messages.py --skills <copy>`."""
    return run_py(os.path.join(copy, CHECK), ["--skills", copy], copy)


def capture_mode(copy, text, name="planted-capture.md"):
    """`python3 <copy>/scripts/check-messages.py <capture>` on a planted capture."""
    path = write(copy, "tests/captures/" + name, text)
    return run_py(os.path.join(copy, CHECK), [path], copy)


def fail_lines(out):
    return [l for l in out.splitlines() if "FAIL" in l]


def tail(out, n=12):
    return "\n".join(out.strip().splitlines()[-n:])


def has_num(line, n):
    return re.search(rf"(?<!\d){n}(?!\d)", line) is not None


def located(lines, rel, rule, lo, hi):
    """FAIL lines that name rel, the rule, and a line number from lo to hi."""
    return [l for l in lines if rel in l and re.search(rf"\b{rule}\b", l)
            and any(has_num(l, k) for k in range(lo, hi + 1))]


# ---- planted text --------------------------------------------------------

HEAD = ("---\nname: x\ndescription: A planted skill for the message-check-strict tests.\n---\n\n"
        "# Planted skill\n\nOne planted question for Claimwise.\n\n")


def block(options, question="**🧭 Which plan goes to Claimwise?**", silence="*No answer: the run waits.*",
          extra=(), dash=True):
    """The lines of one fenced decision block."""
    lines = ["```", question, ""]
    for k, label in enumerate(options):
        lines.append(("- " if dash else "") + f"**{'ABCDEFGH'[k]}.** {label}")
    lines += list(extra)
    if silence:
        lines += ["", silence]
    lines.append("```")
    return lines


def doc(*blocks):
    """(text, [(open line, close line, [option line numbers])]) of a planted file
    holding the given blocks; line numbers count from 1."""
    lines = HEAD.rstrip("\n").split("\n") + [""]
    spans = []
    for b in blocks:
        start = len(lines) + 1
        opts = [start + i for i, l in enumerate(b) if re.match(r"^(- )?\*\*[A-H]\.\*\*", l)]
        lines += b
        spans.append((start, len(lines), opts))
        lines += ["", "Some prose after the block.", ""]
    return "\n".join(lines) + "\n", spans


GOOD = ["Keep the plan *(suggested)*", "Change it"]


def capture(options, silence="*No answer: the run waits.*", extra=()):
    lines = ["## Message 1", "", "**🧭 Which plan goes to Claimwise?**", ""]
    for k, label in enumerate(options):
        lines.append(f"- **{'ABCDEFGH'[k]}.** {label}")
    lines += list(extra)
    if silence:
        lines += ["", silence]
    return "\n".join(lines) + "\n"


def add_method_name(copy, name):
    """Add name to the 'Method names allowed as labels:' line of the copy's
    language guidelines, in front of the line's first name and in its form."""
    path = os.path.join(copy, GUIDE)
    lines = read(copy, GUIDE).split("\n")
    idx = next((i for i, l in enumerate(lines) if METHOD_LINE in l.replace("*", "")), None)
    if idx is None:
        raise Fail(f"{GUIDE} has no line '{METHOD_LINE} ...'")
    line = lines[idx]
    m = re.search(re.escape(METHOD_LINE) + r"[*_]*\s*", line)
    if not m:
        raise Fail(f"{GUIDE}: cannot read the line {line.strip()!r}")
    start = m.end()
    rest = line[start:]
    sep = "; " if ";" in rest else ", "
    first = re.split(r"[;,]", rest)[0].rstrip()
    core = re.search(r"[A-Za-z0-9\[].*[A-Za-z0-9\]]", first)
    if not core:
        raise Fail(f"{GUIDE}: cannot read a name on the line {line.strip()!r}")
    item = first[:core.start()] + name + first[core.end():].rstrip(".")
    lines[idx] = line[:start] + item + sep + line[start:]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    return lines[idx]


def method_names(root):
    """The names on the 'Method names allowed as labels:' line, wrapping marks removed."""
    for l in read(root, GUIDE).splitlines():
        if METHOD_LINE in l.replace("*", ""):
            rest = l.replace("*", "").split(METHOD_LINE, 1)[1]
            return [re.sub(r"^[\s\"'`_]+|[\s\"'`_.]+$", "", x) for x in re.split(r"[;,]", rest) if x.strip()]
    return None


# ---- the emoji list ------------------------------------------------------

def base_emoji(s):
    """An emoji without its variation selector, for comparing."""
    return s.replace("\ufe0f", "").strip()


def emoji_section(root):
    """The lines of the THE EMOJI SYSTEM section of the language guidelines,
    from its heading to the next heading of the same or a higher level."""
    lines = read(root, GUIDE).split("\n")
    idx = next((i for i, l in enumerate(lines) if l.lstrip().startswith("#") and EMOJI_HEAD in l), None)
    if idx is None:
        raise Fail(f"{GUIDE} has no heading '{EMOJI_HEAD}'")
    level = len(lines[idx]) - len(lines[idx].lstrip("#"))
    end = next((j for j in range(idx + 1, len(lines))
                if re.match(r"^#{1,%d}\s" % level, lines[j])), len(lines))
    return idx, end, lines


def emoji_rows(root):
    """{emoji without variation selector: Means cell} of every table row in the
    THE EMOJI SYSTEM section whose first cell is an emoji."""
    start, end, lines = emoji_section(root)
    rows = {}
    for l in lines[start:end]:
        cells = [c.strip() for c in l.strip().strip("|").split("|")]
        if l.strip().startswith("|") and len(cells) >= 2 and cells[0] and not re.search(r"[A-Za-z0-9-]", cells[0]):
            rows.setdefault(base_emoji(cells[0]), []).append(cells[1])
    return {k: " / ".join(v) for k, v in rows.items()}


def add_emoji(copy, emoji, means="A planted meaning"):
    """Add a row for emoji to the first emoji table of the copy's THE EMOJI
    SYSTEM section, right under its separator row, with as many cells as
    the table's header."""
    start, end, lines = emoji_section(copy)
    for i in range(start, end - 1):
        if lines[i].strip().startswith("|") and re.match(r"^\|[\s:|-]+\|$", lines[i + 1].strip()):
            ncells = len(lines[i].strip().strip("|").split("|"))
            cells = [emoji, means] + ["Planted"] * (ncells - 2)
            lines.insert(i + 2, "| " + " | ".join(cells) + " |")
            with open(os.path.join(copy, GUIDE), "w", encoding="utf-8") as f:
                f.write("\n".join(lines))
            return
    raise Fail(f"{GUIDE}: no table found under '{EMOJI_HEAD}'")


def changelog_mode(copy):
    """`python3 <copy>/scripts/check-messages.py --changelog <copy>`."""
    return run_py(os.path.join(copy, CHECK), ["--changelog", copy], copy)
