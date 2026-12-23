"""Shared helpers for the operating-rules-questions ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network. Every planted file is written to a copy of <pr_root> in a temp
folder outside <pr_root>, which is removed at the end. Every name used is
invented (Claimwise, Example Pay, Sample Group).
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

CHECK = "scripts/check-messages.py"
RULES = "rules/operating-rules.md"
PLANT_RULE = "rules/x.md"
TIMEOUT = 300
SKIP_DIRS = {".git", "media", "node_modules", "__pycache__"}
SKIP_EXT = (".gif", ".png", ".jpg", ".jpeg", ".mp4", ".mov", ".webm", ".pdf", ".zip")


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


def plain(s):
    """Text without the emoji variation selector, for comparing."""
    return s.replace("️", "")


def fenced_blocks(text):
    """[(open line, close line, [inner lines])] of every fenced block; lines count from 1."""
    lines = text.split("\n")
    out = []
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith("```"):
                j += 1
            out.append((i + 1, j + 1, lines[i + 1:j]))
            i = j + 1
        else:
            i += 1
    return out


def title(block_lines):
    """The first bold line of a block, its bold marks removed, or None."""
    for l in block_lines:
        m = re.match(r"^\s*\*\*(.+?)\*\*\s*$", l)
        if m:
            return plain(m.group(1)).strip()
    return None


def workdir():
    return tempfile.mkdtemp(prefix="operating-rules-questions-")


def copy_root(root, dst):
    """A full copy of root at dst: real skills, templates and rules kept."""
    def ignore(d, names):
        return [n for n in names if n in SKIP_DIRS or n.lower().endswith(SKIP_EXT)]
    shutil.copytree(root, dst, ignore=ignore, symlinks=True)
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


def skills_mode(root):
    """`python3 <root>/scripts/check-messages.py --skills <root>`."""
    return run_py(os.path.join(root, CHECK), ["--skills", root], root)


def fail_lines(out):
    return [l for l in out.splitlines() if "FAIL" in l]


def tail(out, n=12):
    return "\n".join(out.strip().splitlines()[-n:])


def has_num(line, n):
    return re.search(rf"(?<!\d){n}(?!\d)", line) is not None


def located(lines, rel, rule, lo, hi):
    """FAIL lines that name rel, the rule (a word, any case) and a line number from lo to hi."""
    return [l for l in lines if rel in l and re.search(rf"\b{rule}\b", l, re.I)
            and any(has_num(l, k) for k in range(lo, hi + 1))]


# ---- planted text --------------------------------------------------------

HEAD = ("# Planted rules\n\nRules for one planted question about Claimwise, "
        "Example Pay and Sample Group.\n\n")


def block(options, question="**🧭 Which plan goes to Claimwise?**", silence="*No answer: the run waits.*",
          inline=False):
    """The lines of one fenced decision block. inline writes the options on one
    line, `**Next:** **A.** label · **B.** label`, as the operating rules do."""
    lines = ["```", question, "", "Example Pay and Sample Group keep their plans.", ""]
    if inline:
        lines.append("**Next:** " + " · ".join(f"**{'ABCDEFGH'[k]}.** {label}" for k, label in enumerate(options)))
    else:
        lines += [f"- **{'ABCDEFGH'[k]}.** {label}" for k, label in enumerate(options)]
    if silence:
        lines += ["", silence]
    lines.append("```")
    return lines


def doc(*blocks):
    """(text, [(open line, close line)]) of a planted rules file holding the
    given blocks; line numbers count from 1."""
    lines = HEAD.rstrip("\n").split("\n") + [""]
    spans = []
    for b in blocks:
        start = len(lines) + 1
        lines += b
        spans.append((start, len(lines)))
        lines += ["", "Some prose after the block.", ""]
    return "\n".join(lines) + "\n", spans
