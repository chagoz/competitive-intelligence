"""Shared helpers for the setup-asks-only ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network. Files are read from <pr_root>; anything planted goes to a copy of
<pr_root> in a temp folder outside it, removed at the end. Every company
name used is invented (Claimwise, Example Pay, Sample Group).
"""
import glob
import os
import re
import shutil
import subprocess
import sys
import tempfile

SETUP = "skills/ci-system-setup/SKILL.md"
GUIDE = "rules/language-guidelines.md"
BLOCKS = "templates/operator-message-blocks.md"
CHECK = "scripts/check-messages.py"
TIMEOUT = 300
SKIP_DIRS = {".git", "media", "node_modules", "__pycache__"}
SKIP_EXT = (".gif", ".png", ".jpg", ".jpeg", ".mp4", ".mov", ".webm", ".pdf", ".zip")

# A mark on an option: "(suggested)", "*(suggested)*", "(recommended)", "(your setting)",
# "(default)", "(best)", "(preferred)", any case, with or without italics.
MARK = re.compile(r"\(\s*(suggested|recommended|your setting|default|best|preferred)\s*\)", re.I)
# An option line: "**A.** label", "**A. label**", or a Next line with "A. label".
OPTION_LINE = re.compile(r"\*\*[A-H]\.\*\*|\*\*[A-H]\.\s|\bNext\b\**:?\**.*\b[A-H]\.\s")
# A bold-only pick: "**A.** **label**", the label bolded on its own.
BOLD_PICK = re.compile(r"\*\*[A-H]\.\*\*\s*\*\*[^*]+\*\*")
NEG = re.compile(r"\b(no|not|never|none|nothing|without|nor|cannot)\b|n't\b", re.I)


class Fail(Exception):
    pass


def main(fn):
    if len(sys.argv) != 2:
        print("usage: python3 test_Cn.py <repo_root>")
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


def flat(s):
    return " ".join(s.split())


def sentences(s):
    """Sentences of s, markdown kept, split at . ! ? : followed by a space or a line break
    between list items or paragraphs."""
    out = []
    for para in re.split(r"\n\s*\n|\n(?=\s*(?:[-*>]|\d+\.)\s)", s):
        out += [x for x in re.split(r"(?<=[.!?])\s+", flat(para)) if x.strip()]
    return out


def windows(s, n=2):
    """Each sentence with the n-1 sentences after it, lower-cased."""
    ss = sentences(s)
    return [" ".join(ss[i:i + n]).lower() for i in range(len(ss))]


def negated(sentence):
    return bool(NEG.search(sentence))


def clauses(sentence):
    """The clauses of a sentence, split at , ; : ( ) and dashes."""
    return [k for k in re.split(r"[,;:()\u2014]|\s-\s", sentence) if k.strip()]


def section(text, start, end=None):
    """Text from the first line matching regex start up to (not including) the first
    later line matching regex end, or the end of text. None when start is missing."""
    m = re.search(start, text, re.M)
    if not m:
        return None
    rest = text[m.start():]
    first = rest.find("\n") + 1 if "\n" in rest else len(rest)
    if end:
        e = re.search(end, rest[first:], re.M)
        if e:
            return rest[:first + e.start()]
    return rest


def need_section(text, start, end, what):
    s = section(text, start, end)
    if s is None:
        raise Fail(f"{SETUP}: cannot find {what} (a line matching {start!r})")
    return s


def method_files(root):
    """Every skill, template and rule file an operator message is written in."""
    pats = ["skills/*/SKILL.md", "skills/*/*.md", "skills/*/*/*.md", "templates/*.md", "rules/*.md"]
    files = []
    for p in pats:
        files += glob.glob(os.path.join(root, p))
    return sorted(set(files))


def rel(root, path):
    return os.path.relpath(path, root).replace(os.sep, "/")


def word_count(s):
    s = re.sub(r"[*_`>#]", " ", s)
    return len([w for w in s.split() if re.search(r"\w", w)])


def examples(s):
    """Example messages in s: each fenced block (not code in a named language) and each
    run of blockquote lines, as text with the markers removed."""
    out = []
    for m in re.finditer(r"^\s*```(\w*)[ \t]*\n(.*?)^\s*```", s, re.M | re.S):
        if m.group(1).lower() in ("", "markdown", "md", "text"):
            out.append(m.group(2))
    cur = []
    for line in s.splitlines() + [""]:
        if line.lstrip().startswith(">"):
            cur.append(re.sub(r"^\s*>\s?", "", line))
        elif cur:
            out.append("\n".join(cur))
            cur = []
    return out


# ---- running the message check -------------------------------------------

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


def workdir():
    return tempfile.mkdtemp(prefix="setup-asks-only-")


def copy_root(root, dst, wipe=True):
    """A copy of root at dst. With wipe, every skills/*/SKILL.md and templates/*.md
    is removed, so only planted files are checked in skills mode."""
    def ignore(d, names):
        return [n for n in names if n in SKIP_DIRS or n.lower().endswith(SKIP_EXT)]
    shutil.copytree(root, dst, ignore=ignore, symlinks=True)
    if wipe:
        for p in glob.glob(os.path.join(dst, "skills", "*", "SKILL.md")) + glob.glob(os.path.join(dst, "templates", "*.md")):
            os.remove(p)
    return dst


def write(root, relpath, text):
    path = os.path.join(root, relpath)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def fail_lines(out):
    return [l for l in out.splitlines() if "FAIL" in l]


def tail(out, n=12):
    return "\n".join((out or "").strip().splitlines()[-n:])


def snapshot_step(root, n):
    """Step n of Step 1.7's sequence in the setup skill: from the line starting "**n." up
    to the line starting "**n+1." or the end of Phase 1's text ("### Phase 1 output")."""
    skill = read(root, SETUP)
    p1 = need_section(skill, r"^### Step 1\.7", r"^### Phase 1 output", "Step 1.7")
    s = section(p1, r"^\*\*%d\." % n, r"^\*\*%d\." % (n + 1))
    if s is None:
        raise Fail(f"{SETUP}: cannot find step {n} of Step 1.7 (a line starting '**{n}.')")
    return s


def unnegated_terms(text, terms):
    """(term, sentence) for each term found in a clause of text that is not negated."""
    hits = []
    for s in sentences(text):
        for k in clauses(s):
            kl = k.lower()
            for t in terms:
                if t in kl and not negated(k):
                    hits.append((t, s))
    return hits
