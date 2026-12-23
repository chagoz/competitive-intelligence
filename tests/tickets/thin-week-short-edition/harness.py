"""Shared helpers for the thin-week-short-edition ticket tests.

Not a test itself. Each test_Cn.py imports it. Standard library only, no
network. Files are read from <pr_root>; a test that runs the check script
writes its planted sheets and digests to a temp folder outside <pr_root> and
removes it. Every name used is invented (Groundline world).
"""
import os
import re
import subprocess
import sys
import tempfile

SKILL = "skills/weekly-digest/SKILL.md"
CHECK = "skills/weekly-digest/digest_check.py"
STRUCTURE = "templates/digest-template-structure.md"
USING = "docs/using-the-system.md"
SETUP = "docs/setup-guide.md"
WEEKLY_MD = "docs/examples/groundline-weekly-digest.md"
RULES = "rules/language-guidelines.md"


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


def norm(s):
    """Whitespace folded, bold and italic marks removed."""
    return " ".join(s.replace("**", "").split())


def between(text, start, ends):
    """The text from the line matching start up to the first later line matching one of ends."""
    lines = text.splitlines()
    i = next((k for k, l in enumerate(lines) if re.match(start, l)), None)
    if i is None:
        return ""
    out = [lines[i]]
    for l in lines[i + 1:]:
        if any(re.match(e, l) for e in ends):
            break
        out.append(l)
    return "\n".join(out)


def steps_9_10(skill):
    """Step 9 and Step 10 of the weekly skill (up to Phase 2)."""
    return between(skill, r"^### Step 9\b", [r"^## Phase 2\b", r"^## "])


def phase_1(skill):
    return between(skill, r"^## Phase 1\b", [r"^## Phase 2\b"])


def blocks(text):
    """(fenced code blocks, prose paragraphs) of a Markdown text."""
    code, prose, cur, infence = [], [], [], False
    for l in text.splitlines():
        if l.strip().startswith("```"):
            if infence:
                code.append("\n".join(cur))
            elif cur:
                prose.append("\n".join(cur))
            cur, infence = [], not infence
            continue
        if not infence and not l.strip():
            if cur:
                prose.append("\n".join(cur))
            cur = []
            continue
        cur.append(l)
    if cur:
        (code if infence else prose).append("\n".join(cur))
    return code, prose


def sections(text):
    """Heading-to-heading parts of a Markdown text (any heading level)."""
    out, cur = [], []
    for l in text.splitlines():
        if re.match(r"^#{1,6} ", l):
            if cur:
                out.append("\n".join(cur))
            cur = [l]
        else:
            cur.append(l)
    if cur:
        out.append("\n".join(cur))
    return out


# ---- planted sheets ------------------------------------------------------

CANDS = [
    ("Inkhaus shipped an invented supplier claim screen", "https://example.com/a", "🔧 Implement · 🔴 High 4/5 · supplier friction removed"),
    ("Claimwise opened an invented national rules page", "https://example.org/b", "🗣️ Talk · 🟡 Moderate 3/5 · theme watch struck"),
    ("Sorrel launched an invented label audit", "https://example.net/c", "🔧 Implement · 🟡 Moderate 3/5 · theme watch struck"),
    ("LabelTrust hired an invented compliance lead", "https://example.com/d", "🗣️ Talk · ⚪ Low 2/5 · proposed anchor"),
]
NUM_WORD = {1: "One", 2: "Two", 3: "Three"}


def candidate(k):
    claim, url, score = CANDS[k]
    return (f"**{LETTERS[k]}. {claim}**\n\n"
            "**Event date:** 3 December *inside the window.*  \n"
            f"**Score:** {score}  \n"
            "**Why it matters:** It changes what a buyer expects from the category.  \n"
            "**Why this one:** It gives sales a claim to use this week.  \n"
            f"**Source:** [Self-declared] {url}  \n")


def health(n, cause):
    word = "signal" if n == 1 else "signals"
    return f"{n} {word} found, 1 December to 7 December. {cause}"


THIN_TITLE = "**🎯 {w} {s} for digest #12.**"
PICK_TITLE = "**🎯 Pick three signals to lead digest #12.**"


def thin_title(n):
    return THIN_TITLE.format(w=NUM_WORD[n], s="signal" if n == 1 else "signals")


LETTERS = "ABCDEF"

# The thin-week options continue the letters after the last candidate (M12),
# so a reply such as "B" can only point to one thing. In SKILL.md's template
# the letters are written as placeholders.
THIN_LABELS = ["Short edition", "Fix, then rescan"]
THIN_TEMPLATE_OPTIONS = [("[next letter]", "Short edition"), ("[letter after]", "Fix, then rescan")]
EMPTY_OPTIONS = [("A", "Skip this week"), ("B", "Fix, then rescan")]
OLD_LABELS = ["A short edition with these", "Fix it, then scan this week again"]
THIN_SILENCE = "*No answer: nothing is written. The sheet waits for you.*"
EMPTY_SILENCE = "*No answer: nothing is written. The run waits for you.*"
FIX_BLOCK = ["**🔧 [The fix, in a few words].**",
             'Reply "done" when it is in place.',
             "*No answer: nothing is rescanned. The run waits for you.*"]


def thin_options(n):
    """The thin-week options on a sheet with n candidates: C and D for two,
    B and C for one."""
    return [(LETTERS[n], THIN_LABELS[0]), (LETTERS[n + 1], THIN_LABELS[1])]


def keep_line(n):
    return "Keep this one for digest #12?" if n == 1 else f"Keep these {n} for digest #12?"


def thin_question(n, suggested, context, letters=None, keep=None):
    """The thin-week decision block (M10, M12): question, one context line with
    the cause (or Quiet market.), two options of three words or fewer lettered
    after the last candidate, each opening with "- ", exactly one marked
    suggested ("short" or "fix"), and the silence line. letters and keep
    override the letters and the question line, to plant a fault."""
    opts = thin_options(n)
    if letters:
        opts = [(letters[k], opts[k][1]) for k in range(2)]
    which = {"short": 0, "fix": 1}[suggested]
    lines = [f"- **{l}.** {label}" + (" *(suggested)*" if k == which else "")
             for k, (l, label) in enumerate(opts)]
    return (f"**🎯 {keep or keep_line(n)}**\n{context}\n\n" + "\n".join(lines) + "\n\n" + THIN_SILENCE)


OPTION = re.compile(r"^- \*\*([A-Z]|\[[^\]]+\])\.\*\* (.+?)( \*\(suggested\)\*)?$")
BARE_OPTION = re.compile(r"^\s*(?:[-*] )?\*\*(?:[A-Z]|\[[^\]]+\])\.\*\*")


def check_decision_block(block, what, question, context_start, options, silence, need_in_block=(), details=False):
    """Errors for a fenced decision block that must read, line by line:
    the bold question line, a context line opening with context_start (any
    line when it is None), a blank line, the options exactly as given (letter
    and label, each label three words or fewer, each line opening with "- ",
    at most one marked *(suggested)*), a blank line, the silence line, and,
    when details is set, the Details line last."""
    errors = []
    lines = [l.rstrip() for l in block.strip("\n").splitlines()]
    q = lines[0].strip() if lines else ""
    if norm(q).replace("\ufe0f", "") != question.replace("\ufe0f", "") or not (q.startswith("**") and q.endswith("**")):
        errors.append(f"{what}: the first line should be the bold question '**{question}**', found '{q}'")
    ctx = lines[1].strip() if len(lines) > 1 else ""
    if not ctx or BARE_OPTION.match(ctx) or ctx.startswith("*No answer"):
        errors.append(f"{what}: no context line under the question (the cause, or Quiet market.)")
    elif context_start and not norm(ctx).startswith(context_start):
        errors.append(f"{what}: the context line should open '{context_start}', found '{ctx}'")
    for need in need_in_block:
        if need not in norm(block):
            errors.append(f"{what}: lacks '{need}'")
    found, marked = [], 0
    for l in lines:
        m = OPTION.match(l.strip())
        if m:
            found.append((m.group(1), m.group(2).strip()))
            marked += bool(m.group(3))
        elif BARE_OPTION.match(l):
            errors.append(f"{what}: option line not in the form '- **A.** Label': '{l.strip()}'")
    if found != options:
        want = ", ".join(f"- **{a}.** {b}" for a, b in options)
        got = ", ".join(f"- **{a}.** {b}" for a, b in found) or "none"
        errors.append(f"{what}: the options should be exactly {want}; found {got}")
    for _, label in found:
        if len(label.split()) > 3:
            errors.append(f"{what}: option label longer than three words (M10): '{label}'")
        if ":" in label:
            errors.append(f"{what}: the cause sits inside an option label, not on the context line: '{label}'")
    if marked > 1:
        errors.append(f"{what}: more than one option marked suggested")
    stripped = [l.strip() for l in lines]
    if silence not in stripped:
        errors.append(f"{what}: no silence line '{silence}' (M11)")
    if details:
        nonblank = [l for l in stripped if l]
        if not nonblank or nonblank[-1] != DETAILS:
            errors.append(f"{what}: the last line should be the Details line '{DETAILS}' (M6)")
        elif silence in stripped and stripped.index(silence) > stripped.index(DETAILS):
            errors.append(f"{what}: the Details line should come after the silence line")
    if re.search(r"\bthree\b", block, re.I):
        errors.append(f"{what}: mentions three")
    for old in OLD_LABELS:
        if old in norm(block):
            errors.append(f"{what}: still holds the old label '{old}'")
    if "\u2014" in block:
        errors.append(f"{what}: holds an em dash")
    return errors


def check_fix_block(skill):
    """Errors unless a fenced block of SKILL.md is the "Fix, then rescan"
    follow-up, its non-blank lines exactly FIX_BLOCK."""
    code, _ = blocks(skill)
    cands = [c for c in code if "The fix, in a few words" in c]
    if not cands:
        return [f"{SKILL}: no fenced 'Fix, then rescan' follow-up block opening '**🔧 [The fix, in a few words].**'"]
    want = [l.replace("\ufe0f", "") for l in FIX_BLOCK]
    for c in cands:
        got = [l.strip().replace("\ufe0f", "") for l in c.splitlines() if l.strip()]
        if got == want:
            return []
    got = " / ".join(l.strip() for l in cands[0].splitlines() if l.strip())
    return [f"{SKILL}: the 'Fix, then rescan' follow-up block should read, line by line, "
            + " / ".join(FIX_BLOCK) + f"; found {got}"]


def pick_question():
    return ("**🎯 Which three lead digest #12?**\n\n"
            "Any three. Reply with three letters.\n\n"
            "*No answer: nothing is written. The sheet waits for you.*")


DETAILS = 'Details: reply "details" for the full readout of this run.'


def sheet(title, n, health_cause, question):
    parts = [title, health(n, health_cause), ""]
    for k in range(n):
        if k:
            parts += ["---", ""]
        parts.append(candidate(k))
    parts += [question, "", DETAILS]
    return "\n".join(parts) + "\n"


def thin_sheet(n, suggested="short", letters=None, keep=None):
    """A thin sheet with n candidates (A, B) and its question lettered after
    them. suggested "short" for a quiet market, "fix" for 2 groups not read."""
    if suggested == "short":
        return sheet(thin_title(n), n, "Weak run: a quiet market.",
                     thin_question(n, "short", "Quiet market.", letters, keep))
    return sheet(thin_title(n), n, "Weak run: 2 groups not read.",
                 thin_question(n, "fix", "2 groups not read.", letters, keep))


def run_check(root, mode, name, text, tmp):
    script = os.path.join(root, CHECK)
    if not os.path.isfile(script):
        raise Fail(f"no {CHECK}")
    path = os.path.join(tmp, name)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    try:
        p = subprocess.run([sys.executable, "-I", "-B", script, mode, path],
                           capture_output=True, text=True, timeout=30, cwd=tmp)
    except subprocess.TimeoutExpired:
        return None, "timeout"
    return p.returncode, (p.stdout + p.stderr).strip()


def tempdir():
    return tempfile.TemporaryDirectory(prefix="thin-week-")


# ---- planted digests -----------------------------------------------------

def digest_with(root, title_word, keep):
    """The weekly example with its lead section retitled `## 🎯 <title_word> things to remember`
    (`thing` for One) and holding its first `keep` items."""
    text = read(root, WEEKLY_MD)
    lines = text.splitlines()
    h = next((i for i, l in enumerate(lines) if l.startswith("## ") and "things to remember" in l), None)
    if h is None:
        raise Fail(f"{WEEKLY_MD}: no '## ... things to remember' section to plant from")
    end = next((i for i in range(h + 1, len(lines)) if lines[i].startswith("## ") or lines[i].strip() == "---"), len(lines))
    body = lines[h + 1:end]
    starts = [i for i, l in enumerate(body) if l.startswith("**")]
    if len(starts) < 3:
        raise Fail(f"{WEEKLY_MD}: the lead section holds {len(starts)} items, expected 3 to plant from")
    if not 1 <= keep <= len(starts):
        raise Fail(f"cannot keep {keep} of {len(starts)} items")
    cut = starts[keep] if keep < len(starts) else len(body)
    kept = body[:cut]
    while kept and not kept[-1].strip():
        kept.pop()
    noun = "thing" if title_word == "One" else "things"
    new = lines[:h] + [f"## 🎯 {title_word} {noun} to remember"] + kept + [""] + lines[end:]
    return "\n".join(new) + "\n"
