"""Shared helpers for the skill-points-to-digest tests. Not a test.

Standard library only, no network. Every helper reads files under the pull
request root given as argv[1]; C2 also writes one capture to a temp folder
outside it and removes it.

How the tests find things (stated in criteria.md, Reading chosen):
- A unit is a paragraph, a list item, a table row, a heading or a whole
  fenced block, with the heading it sits under.
- The stop passage of a skill is a unit (not fenced) naming the data folder
  (or `competitive-intelligence/`) and an absence: missing, does not exist,
  does not resolve, not there, not built, never built, not found, absent.
  Its region is that unit plus the next four units of the same section,
  fenced blocks included.
- The pointer is the trigger phrase run competitive digest, in backticks,
  not negated just before it.
"""
import importlib.util
import os
import re
import subprocess
import sys
import tempfile

SKILLS = {
    "monthly reality check": "skills/monthly-reality-check/SKILL.md",
    "competitive mission": "skills/competitive-mission/SKILL.md",
    "competitor profile setup": "skills/competitor-profile-setup/SKILL.md",
}
WEEKLY = "skills/weekly-digest/SKILL.md"
FAQ = "docs/faq.md"
CHECK = "scripts/check-messages.py"

FOLDER = re.compile(r"data folder|`?competitive-intelligence/`?", re.I)
ABSENT = re.compile(r"\bmissing\b|\bdoes ?n[o']t (yet )?exist\b|\bdoes not (yet )?exist\b|\bdoes ?n[o']t resolve\b"
                    r"|\bdoes not resolve\b|\b(is ?n['’]t|not) (yet )?there\b|\b(is ?n['’]t|not|never) (yet )?built\b"
                    r"|\bnot found\b|\babsent\b|\bno data folder\b|\bnot (yet )?(created|made)\b", re.I)
POINTER = re.compile(r"`run competitive digest`", re.I)
STOP = re.compile(r"\bstop(s|ped|ping)?\b", re.I)
BUILD = re.compile(r"\b(build|builds|building|create|creates|creating)\b", re.I)
MISSHAPED = re.compile(r"misshaped|missing a column|missing \S+ columns|wrong shape|set up differently", re.I)
NEG = re.compile(r"(\bnot\b|n['’]t\b|\bnever\b|\bno longer\b|\bcannot\b|\bno need to\b|\bwithout\b|\binstead of\b)")
FILE_REF = re.compile(r"([\w-]+\.md)\b|\b(weekly-digest)\b")


class Fail(Exception):
    pass


def root():
    if len(sys.argv) != 2 or not os.path.isdir(sys.argv[1]):
        print("FAIL usage: test_Cn.py <pr_root>")
        sys.exit(1)
    return os.path.realpath(sys.argv[1])


def read(rel, required=True):
    path = os.path.join(root(), rel)
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except (OSError, UnicodeDecodeError) as e:
        if required:
            raise Fail(f"cannot read {rel}: {e}")
        return None
    return re.sub(r"<!--.*?(-->|$)", "", text, flags=re.S)


def flat(s):
    s = re.sub(r"\]\([^)]*\)", "]", s)
    s = s.replace("**", "").replace("__", "")
    return " ".join(s.split())


def units(text):
    """[(heading, kind, text)]: kind is 'heading', 'fence' (raw text, with
    its lines) or 'text' (flattened)."""
    out, heading, cur, fence = [], "", [], None

    def close():
        if cur:
            out.append((heading, "text", flat(" ".join(cur))))
            cur.clear()

    for line in text.splitlines():
        s = line.strip()
        if fence is not None:
            if s.startswith("```"):
                out.append((heading, "fence", "\n".join(fence)))
                fence = None
            else:
                fence.append(line)
            continue
        if s.startswith("```"):
            close()
            fence = []
            continue
        if not s:
            close()
            continue
        m = re.match(r"^#+\s+(.*)$", s)
        if m:
            close()
            heading = m.group(1).strip()
            out.append((heading, "heading", s))
            continue
        if re.match(r"^([-*+]|\d+\.)\s|^\|", s):
            close()
        cur.append(s)
    close()
    return out


def negated(low, start, words=4):
    before = re.split(r"[,;:.()\[\]|]", low[:start])[-1]
    tail = " ".join(before.split()[-words:])
    return bool(NEG.search(tail))


def points(text):
    """True when text holds `run competitive digest`, not negated."""
    low = text.lower()
    return any(not negated(low, m.start()) for m in POINTER.finditer(low))


def sentences(block):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z`*_(\[\"“])", block) if s.strip()]


def stop_regions(text):
    """[(heading, [units])]: each stop passage and its region."""
    us = units(text)
    out = []
    for i, (head, kind, t) in enumerate(us):
        if kind != "text":
            continue
        if FOLDER.search(t) and ABSENT.search(t):
            region = [(kind, t)]
            for h2, k2, t2 in us[i + 1:i + 5]:
                if k2 == "heading" or h2 != head:
                    break
                region.append((k2, t2))
            out.append((head, region))
    return out


def fences_with_pointer(text):
    """Fenced blocks of text that hold `run competitive digest`."""
    return [t for _, k, t in units(text) if k == "fence" and points(t)]


def shared_messages(region_text):
    """Fenced blocks holding the pointer in a file the region names
    (rules/, templates/, docs/ or skills/), when the region points there."""
    r = root()
    names = {m.group(1) or "weekly-digest" for m in FILE_REF.finditer(region_text)}
    found = []
    for name in sorted(names):
        candidates = []
        if name == "weekly-digest":
            candidates.append(WEEKLY)
        else:
            for top in ("rules", "templates", "docs"):
                candidates.append(f"{top}/{name}")
        for rel in candidates:
            text = read(rel, required=False)
            if text:
                for f in fences_with_pointer(text):
                    if FOLDER.search(f):
                        found.append((rel, f))
    return found


def skill_messages(rel):
    """(where, fenced message) pairs a skill's stop passages lead to: a fenced
    block in the region holding the pointer, or one in a file the region
    names. Empty when none."""
    text = read(rel)
    out = []
    for head, region in stop_regions(text):
        joined = " ".join(t for k, t in region if k == "text")
        local = [t for k, t in region if k == "fence" and points(t)]
        for f in local:
            out.append((f"{rel} under '{head}'", f))
        if not local and points(joined):
            for where, f in shared_messages(joined):
                out.append((where, f))
    seen, uniq = set(), []
    for w, f in out:
        if f not in seen:
            seen.add(f)
            uniq.append((w, f))
    return uniq


def load_check():
    path = os.path.join(root(), CHECK)
    if not os.path.isfile(path):
        raise Fail(f"no {CHECK}")
    spec = importlib.util.spec_from_file_location("check_messages", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_check(message):
    """Exit code and output of scripts/check-messages.py on a capture holding
    one message."""
    script = os.path.join(root(), CHECK)
    if not os.path.isfile(script):
        raise Fail(f"no {CHECK}")
    with tempfile.TemporaryDirectory(prefix="points-to-digest-") as tmp:
        path = os.path.join(tmp, "capture.md")
        with open(path, "w", encoding="utf-8") as f:
            f.write("## Message 1, the stop\n\n" + message.strip("\n") + "\n")
        try:
            p = subprocess.run([sys.executable, "-I", "-B", script, path],
                               capture_output=True, text=True, timeout=30, cwd=tmp)
        except subprocess.TimeoutExpired:
            return None, "timeout"
    return p.returncode, (p.stdout + p.stderr).strip()


def finish(fn):
    try:
        problems = fn() or []
    except Fail as e:
        problems = [str(e)]
    if problems:
        print("FAIL\n- " + "\n- ".join(problems))
        sys.exit(1)
    print("PASS")
    sys.exit(0)
