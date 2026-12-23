"""Shared helpers for the checks-catch-drift ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network, no browser. Every script a test runs is <pr_root>'s own copy, started
as `python3 -I -B` with <pr_root> (or a copy of it) as the working folder.
Captures, event files, changed-file lists and repo copies are written to a
temp folder outside <pr_root>, removed at the end. Every name, link and number
is invented (Groundline, Cyclometric, digest #7, pages.example.com). The
reading each test relies on is stated in criteria.md, Reading chosen.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

CHECK_MESSAGES = "scripts/check-messages.py"
RUN_CHECKS = "scripts/run-checks.py"
PR_CONTEXT = "scripts/pr-context.py"
DIGEST_CHECK = "skills/weekly-digest/digest_check.py"
CAPTURE = "tests/captures/first-digest-result-first.md"
HERE = os.path.dirname(os.path.abspath(__file__))
FIXTURES = os.path.join(HERE, "fixtures")
TIMEOUT = 600

MESSAGE_HEAD = re.compile(r"^(#{1,6}\s+Message\b.*|<!--\s*Message\b.*-->)$", re.M)
TEMPLATE_NAME = re.compile(r"\btemplate:\s*([^,]+?)\s*,\s*(.+?)\s*(?:-->)?\s*$")
EMOJI = re.compile("[\U0001f000-\U0001faff\u2190-\u2bff\u2300-\u23ff\u2600-\u27bf\ufe0f\u200d\u20e3\u2139]")


class Fail(Exception):
    pass


def main(fn):
    if len(sys.argv) != 2:
        print("usage: python3 test_Cn.py <pr_root>")
        sys.exit(1)
    root = os.path.realpath(sys.argv[1])
    scratch = tempfile.mkdtemp(prefix="checks-catch-drift-")
    try:
        errors = fn(root, scratch) or []
    except Fail as e:
        errors = [str(e)]
    except Exception as e:  # a crash is a failure, never a pass
        errors = [f"test crashed: {type(e).__name__}: {e}"]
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


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def env():
    e = {k: v for k, v in os.environ.items()
         if not k.startswith("PYTHON") and k not in ("GITHUB_OUTPUT", "GITHUB_EVENT_PATH", "GH_TOKEN", "GITHUB_TOKEN")}
    e.update(PYTHONDONTWRITEBYTECODE="1", PYTHONNOUSERSITE="1")
    return e


def run(root, rel, args, cwd=None):
    """(exit code, stdout + stderr) of root/rel run with args, from cwd (root by default)."""
    script = os.path.join(root, rel)
    if not os.path.isfile(script):
        raise Fail(f"{rel} is missing")
    try:
        p = subprocess.run([sys.executable, "-I", "-B", script] + list(args), cwd=cwd or root, capture_output=True,
                           text=True, timeout=TIMEOUT, env=env(), stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        return None, f"timed out after {TIMEOUT}s"
    return p.returncode, p.stdout + p.stderr


def tail(out, n=14):
    return "\n".join((out or "").strip().splitlines()[-n:])


# ------------------------------------------------------------ the message check

def fail_lines(out):
    return [l for l in (out or "").splitlines() if "FAIL" in l and not l.strip().startswith("[ ]")]


def names_rule(lines, rules):
    return [l for l in lines if any(re.search(rf"\b{r}\b", l) for r in rules)]


def expect_fail(root, capture, label, rules):
    """Errors unless check-messages exits 1 on capture with a FAIL line naming one of rules."""
    code, out = run(root, CHECK_MESSAGES, [capture])
    if code != 1:
        return [f"{label}: expected exit 1, got exit {code}:\n{tail(out)}"]
    if not names_rule(fail_lines(out), rules):
        return [f"{label}: exit 1, but no FAIL line names {' or '.join(rules)}:\n{tail(out)}"]
    return []


def expect_pass(root, capture, label):
    """Errors unless check-messages exits 0 on capture with no FAIL line."""
    code, out = run(root, CHECK_MESSAGES, [capture])
    if code != 0 or fail_lines(out):
        return [f"{label}: expected exit 0 and no FAIL line, got exit {code}:\n"
                + "\n".join(fail_lines(out)[:6] or [tail(out)])]
    return []


def fixture(rel):
    p = os.path.join(FIXTURES, rel)
    if not os.path.isfile(p):
        raise Fail(f"fixture {rel} is missing")
    return p


def fixtures(folder, prefix):
    d = os.path.join(FIXTURES, folder)
    return sorted(os.path.join(folder, f) for f in os.listdir(d) if f.startswith(prefix) and f.endswith(".md"))


# ------------------------------------------------------------ captures and worded messages

def messages(text):
    """(heading, start, end) of each message of a capture: start and end are offsets of its body."""
    heads = list(MESSAGE_HEAD.finditer(text))
    return [(m.group(0), m.end(), heads[i + 1].start() if i + 1 < len(heads) else len(text))
            for i, m in enumerate(heads)]


def plain(s):
    """A line as a title is compared: emoji, bold and italic marks set aside, spaces joined, case aside."""
    return " ".join(EMOJI.sub("", s).replace("*", "").replace("_", "").split()).casefold()


def fenced_blocks(text):
    """The body lines of every fenced block that is not code in a named language."""
    out, cur, fenced, code = [], [], False, False
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("```"):
            if fenced:
                if not code:
                    out.append(cur)
                fenced, cur = False, []
            else:
                lang = s[3:].strip().lower()
                fenced, code = True, lang not in ("", "markdown", "md", "text")
            continue
        if fenced:
            cur.append(line)
    return out


def first_line(block):
    return next((l for l in block if l.strip()), "")


def blocks_titled(root, rel, title):
    """The fenced blocks of rel whose first line, set aside as a title is, equals title or begins with it at a
    word boundary (the first-words form of criteria.md)."""
    want = plain(title)
    out = []
    for b in fenced_blocks(read(root, rel)):
        got = plain(first_line(b))
        if got == want or (got.startswith(want) and re.match(r"[\s\W]", got[len(want):])):
            out.append(b)
    return out


def first_words(line):
    """The opening words of a block's first line: set aside as a title is, cut before the first placeholder or
    sentence end, at most six words. The form criteria.md gives for naming a one-line worded message."""
    s = " ".join(EMOJI.sub("", line).replace("*", "").replace("_", "").split())
    s = re.split(r"\[|[.:?!;](?:\s|$)", s)[0]
    words = [w for w in s.split() if re.search(r"\w", w)][:6]
    while words and not re.search(r"\w$", words[-1]):
        words[-1] = words[-1].rstrip("#,;:-")
        if not words[-1]:
            words.pop()
    return " ".join(words)


URL = "https://pages.example.com/groundline/digest-7#week-2026-12-14"


def fill(text):
    """Every [placeholder] of a template filled with invented words: a link or address with a URL, N with 7,
    anything else with its own words, sentence ends taken out. A markdown link's text, [text](url), stays."""
    def one(m):
        inner = m.group(1)
        if re.search(r"\blink\b|\baddress\b|\bURL\b|repository", inner, re.I):
            return URL
        if inner.strip() == "N":
            return "7"
        words = re.sub(r"[.!?]", "", EMOJI.sub("", inner)).strip()
        return words or "Groundline"
    prev = None
    while prev != text:
        prev = text
        text = re.sub(r"\[([^\[\]]+)\](?!\()", one, text)
    return text
