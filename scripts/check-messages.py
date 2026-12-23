#!/usr/bin/env python3
"""Check captured operator messages against the message rules (M1 to M18).

The rules live in rules/language-guidelines.md, Part 4. This script runs the
checks a count can settle. The rules that need judgment are printed as a
checklist for the reviewer, human or agent, who answers them on the same run.

Input: a capture of one run, in Markdown. A file with no Message heading is
checked as one message. Otherwise each message starts with a heading
that begins "Message" (any level, such as "## Message 2, the pick sheet"),
or an HTML comment such as "<!-- Message 2: the pick sheet -->".
A heading may name the worded message it shows, at its end:
"## Message 1, template: rules/operating-rules.md, Share this page once". The
path is relative to the repo root; the template is a fenced block in that file
whose first line, bold, italics and emoji aside, is the title, or begins with
it followed by a space, a punctuation mark or the line's end: a one-line
worded message is named by its opening words, such as
"template: rules/operating-rules.md, Here is your". A message that names its
template opens with that template's own first line, so M1's bold first line
does not apply to it. Each paragraph
of the message must then be a paragraph of that block, a [placeholder]
standing for any text; a paragraph may be left out, and a paragraph that is
only a link may sit anywhere (M18).
A short message (any message but the pick sheet, M16) holds 80 words at most:
lines quoted from the operator's files ("> ..."), fenced blocks such as a
ready-to-paste post, failure lines (M3) and a decision's options (option lines
and table rows) are not counted. The pick sheet is a message whose heading
says "pick sheet", or one that shows a candidate as a long bold claim.
With --root <repo>, a named template is read from that repo copy.
Reviewer notes in italics that start with "*Capture note", "*Note:",
"*Replaces", "*Removed" or "*[", and operator
replies written as "--- operator: ... ---", are not part of a message.

Usage: python3 scripts/check-messages.py [--root <repo>] capture.md [more.md ...]
       python3 scripts/check-messages.py --skills <root>
       python3 scripts/check-messages.py --changelog <root>
The second form reads every fenced block holding an option line in
<root>/skills/*/SKILL.md, <root>/templates/*.md and <root>/rules/*.md (M10, M11, M12), the
title emoji of every fenced block that is not code, and every option line written in prose,
such as "**Next:** A. Confirm · B. Correct a line": no option carries a mark (M10). The third reads every update headline in
<root>/CHANGELOG.md, which operators see in the Update available line: its emoji, and from
the version named in rules/language-guidelines.md (Part 4, Update headlines) the rules U1 to U3.
Option labels may be a method name listed on the line "Method names allowed
as labels:" in rules/language-guidelines.md. An emoji must have a row in the
tables under THE EMOJI SYSTEM in the same file.
Exits 1 when any count check fails, 2 ("cannot check") when an input is missing.
"""
import re, sys, pathlib

NARRATION = re.compile(r"^(I read|I checked|I looked|This run (looked|read|checked)|Writing layer read)", re.I)
LOG_ONLY = [
    (re.compile(r"\b[\w-]+\.md v\d"), "a file version"),
    (re.compile(r"Writing layer read", re.I), "the writing-layer read"),
    (re.compile(r"\bwrite plan\b", re.I), "the write plan"),
    (re.compile(r"\bfiles read\b", re.I), "files read"),
]
# A report sentence (M8): the system says in the first person what it did, anywhere in a line:
# "I checked", "I've changed", "I made sure". "I'll walk you through it" says what comes next and passes.
REPORT_IRREGULAR = ("made", "did", "ran", "read", "wrote", "rewrote", "built", "rebuilt", "found", "kept", "left",
                    "took", "went", "saw", "sent", "gave", "chose", "put", "set", "got", "re-ran", "reran", "spent",
                    "run", "re-run", "rerun", "done", "gone", "written", "rewritten", "taken", "given", "chosen", "seen")
NOT_PAST = {"need", "proceed", "exceed", "succeed", "feed", "seed", "heed", "speed", "embed", "breed", "bleed"}
REPORT = re.compile(r"(?<![\w'\u2019])[Ii](?:'ve|\u2019ve|\s+have)?(?:\s+(?:just|also|already|then|now|first|quickly|carefully|double))*"
                    r"\s+((?:re-?|double-)?[a-z]+ed|" + "|".join(REPORT_IRREGULAR) + r")\b")
QUOTED = re.compile(r'"[^"\n]*"|\u201c[^\u201d\n]*\u201d')
STATUS_LINE = re.compile(r"^(?:(Window|Searched|Read|Not read|Found|Quality):|Not read, )")
# An option is "**A.** label" or "**A. label**". A bold line of more than six
# words, such as "**A. Example Pay launched a new plan.**", is a candidate.
# "**A.** label", with the bold closed after the letter, is always an option,
# and its label is checked like any other.
OPTION = re.compile(r"\*\*([A-H])\.(?:\*\*\s*([^·*\n]+)|\s+([^*\n]{1,60}?)\*\*)")
CANDIDATE = re.compile(r"^\*\*[A-H]\.\s")
NUMBERED = re.compile(r"^\s*\d+\.\s")
NOTE_PREFIXES = ("*Capture note", "*[", "*Replaces", "*Removed", "*Note:")
JOINT_CODE = re.compile(r"\b(?![345]G\b)[1-9][A-H]\b(?!\s*(view|print|model)\b)")
MATRIX_HEAD = re.compile(r"^\|\s*Action\s*\|")
# An option written "**A.** label": the label runs to the next " · **B.**" option or the line's end.
# Skills mode reads these in fenced blocks, at the start of a line or inline after a numbered item.
LABEL_OPTION = re.compile(r"\*\*(\[[^\]]+\]|[A-H])\.\*\*\s*(.*?)(?=\s*·\s*\*\*(?:\[[^\]]+\]|[A-H])\.\*\*|$)")
# A mark on an option (M10): no option carries one. When nobody answers, the run takes a quiet
# default that the message never shows; the silence line says what happens (M11).
# Bracketed, round or square: "(suggested)", "[recommended]", "(our pick)".
MARK = re.compile(r"\*?[(\[]\s*(?:suggested|recommended|your setting|default|best|preferred|our pick|my pick|top pick)\s*[)\]]\*?", re.I)
# The same mark written with no brackets: after an arrow ("Keep the plan ← recommended"), or after a
# comma, colon, dash, em dash or middle dot at the end of the option ("Keep the plan, suggested",
# "Keep the plan - default", "Keep the plan \u2014 recommended", "Keep the plan \u00b7 recommended").
MARK_WORDS = r"(?:suggested|recommended|suggest|recommend|default|best|preferred|your setting|our pick)"
LOOSE_MARK = re.compile(r"(?:←|<-)\s*[*_]*\s*" + MARK_WORDS + r"\b"
                        r"|(?:[,;:]|\s[-\u2013]\s|\s*[\u2014\u00b7]\s*)\s*[*_]*\s*" + MARK_WORDS + r"\b(?=[\s*_.!)]*(?:$|\u00b7))", re.I)
# A star on an option line singles it out like a word does.
STAR = re.compile("\u2b50")
# A table column headed "Suggested" (or "Recommended", "Our pick") pairs options with a mark.
MARK_COLUMN = re.compile(r"^\s*(?:suggested|recommended|our pick|best|default)\s*$", re.I)


def mark(line):
    """M10, M13: the mark an option or a candidate carries, bracketed or not, or None."""
    m = MARK.search(line) or LOOSE_MARK.search(line) or STAR.search(line)
    return m.group(0).strip(" *_,;:-\u2013\u2014\u00b7\u2190<") if m else None


def mark_columns(lines):
    """M10: the header cells of a table that name a mark column, as (index, cell)."""
    out = []
    for k, l in enumerate(lines[:-1]):
        nxt = lines[k + 1].strip()
        if l.strip().startswith("|") and re.match(r"^\|\s*:?-{3,}", nxt):
            for c in l.strip().strip("|").split("|"):
                if MARK_COLUMN.match(c.strip(" *_")):
                    out.append((k, c.strip(" *_")))
    return out


# A bold-only pick, "**A.** **label**": an option singled out by bold is a mark too.
BOLD_PICK = re.compile(r"\*\*[A-H]\.\*\*\s*\*\*[^*\n]+\*\*")
# An option line in prose, outside a fence: "**A.** label", "**A. label**", or a Next line with "A. label".
PROSE_OPTION = re.compile(r"\*\*[A-H]\.\*\*|\*\*[A-H]\.\s|\bNext\b\**:?\**.*\b[A-H]\.\s")
ROOT = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE_ROOT = ROOT
# One emoji: a pictograph, a symbol shown as an emoji (one that is an emoji by default, or any
# symbol followed by U+FE0F), or a keycap; then its skin tone and any parts joined by U+200D.
_DEFAULT = ("\u231a\u231b\u23e9-\u23ec\u23f0\u23f3\u25fd\u25fe\u2614\u2615\u2648-\u2653\u267f\u2693\u26a1"
            "\u26aa\u26ab\u26bd\u26be\u26c4\u26c5\u26ce\u26d4\u26ea\u26f2\u26f3\u26f5\u26fa\u26fd\u2705"
            "\u270a\u270b\u2728\u274c\u274e\u2753-\u2755\u2757\u2795-\u2797\u27b0\u27bf\u2b1b\u2b1c\u2b50\u2b55")
_SYMBOL = ("\u00a9\u00ae\u203c\u2049\u2122\u2139\u2194-\u21aa\u2300-\u23ff\u24c2\u25a0-\u25ff\u2600-\u27bf"
           "\u2934\u2935\u2b00-\u2bff\u3030\u303d\u3297\u3299")
_ONE = ("(?:[\U0001f1e6-\U0001f1ff]{2}|[\U0001f000-\U0001faff](?!\ufe0e)\ufe0f?|[" + _DEFAULT + "](?!\ufe0e)\ufe0f?|[" + _SYMBOL + "]\ufe0f|[#*0-9]\ufe0f?\u20e3)"
        "[\U0001f3fb-\U0001f3ff]?")
EMOJI = re.compile(_ONE + "(?:\u200d" + _ONE + ")*")
# A title opens with an emoji, inside or before its opening bold: "**📉 ...**" or "📦 **...**".
BOLD_TITLE = re.compile(r"^\s*(?:\*\*\s*(" + EMOJI.pattern + r")|(" + EMOJI.pattern + r")\s*\*\*)")
HEADLINE = re.compile(r"^`\d+\.\d+\.\d+`[^*]*?\*\*(.+?)\*\*")


def plain_emoji(s):
    """An emoji without its presentation selectors, for comparing."""
    return s.replace("\ufe0f", "").replace("\ufe0e", "").strip()


def emoji_list(root=ROOT):
    """Every emoji with a row in the tables under THE EMOJI SYSTEM in
    rules/language-guidelines.md (one symbol, one meaning)."""
    try:
        lines = (pathlib.Path(root) / "rules" / "language-guidelines.md").read_text().splitlines()
    except OSError:
        return set()
    start = next((i for i, l in enumerate(lines) if l.lstrip().startswith("#") and "THE EMOJI SYSTEM" in l), None)
    if start is None:
        return set()
    level = len(lines[start]) - len(lines[start].lstrip("#"))
    found = set()
    for l in lines[start + 1:]:
        if re.match(r"^#{1,%d}\s" % level, l):
            break
        cells = [c.strip() for c in l.strip().strip("|").split("|")]
        if l.strip().startswith("|") and len(cells) >= 2 and cells[0] and not re.search(r"[A-Za-z0-9-]", cells[0]):
            found.add(plain_emoji(cells[0]))
    return found


def emoji_faults(text, allowed):
    """The emoji in text that have no row on the emoji list."""
    return [e for e in (m.group(0) for m in EMOJI.finditer(text)) if plain_emoji(e) not in allowed]


def method_names(root=ROOT):
    """The method names allowed as option labels (M10), read from the line
    "Method names allowed as labels: ..." in rules/language-guidelines.md."""
    try:
        text = (pathlib.Path(root) / "rules" / "language-guidelines.md").read_text()
    except OSError:
        return set()
    m = re.search(r"Method names allowed as labels:(.*)", text)
    if not m:
        return set()
    names = re.findall(r'"([^"]+)"|\u201c([^\u201d]+)\u201d|`([^`]+)`', m.group(1))
    found = {next(x for x in n if x).strip() for n in names}
    if not found:
        found = {n.strip(" .*") for n in m.group(1).split(",") if n.strip(" .*")}
    return found


def label_fault(label, names):
    """M10: a label is five words or fewer, or a listed method name."""
    label = MARK.sub("", label).strip(" *.\u00b7")
    if label in names:
        return ""
    # A placeholder in brackets is one word, nested brackets included; an emoji alone is no word.
    # A bracket of alternatives, "[Follow X | Ask Y]", counts as its longest alternative.
    flat = label
    while re.search(r"\[[^\[\]]*\]", flat):
        flat = re.sub(r"\[([^\[\]]*)\]", lambda m: max(m.group(1).split("|"), key=lambda a: len(a.split())).strip()
                      if "|" in m.group(1) else "x", flat)
    words = [w for w in flat.split() if re.search(r"\w", w)]
    if words and words[0].lower().strip("*_") == "type":
        return f"M10 a 'Type ...' option, but a typed reply is the answer: the line under the question says what to type: {label[:60]!r}"
    if len(words) > 5:
        return f"M10 label of {len(words)} words, at most 5: {label[:60]!r}"
    return ""


def bare_code(line):
    """M12: a line that holds a joint code such as 1A and no other word."""
    return bool(JOINT_CODE.search(line)) and not re.search(r"[^\W\d_]{2,}", JOINT_CODE.sub("", line))
# A failure line (M3): "<Label>, <reason>: <A>, <B>." groups the sources a reason hit;
# "<Label>: <source>, <reason>." is a single failure. Two lines with one label and one reason are one line.
# Missing and Failed also open plain lists ("Missing: About Us, Voice"), so they are not read as failure lines.
FAIL_LABEL = r"(Not read|Not reached|Not scanned|Could not be read|Stopped early|Not confirmed)"
FAIL_GROUPED = re.compile(r"^\W*" + FAIL_LABEL + r", ([^:]+):\s*\S")
FAIL_SINGLE = re.compile(r"^\W*" + FAIL_LABEL + r":\s*[^,]+?,\s*(.+)$")


def failure_reason(line):
    """(label, reason) of a failure line, the reason without case, spacing or end punctuation; or None."""
    st = line.strip()
    if st.startswith("*") and not st.startswith("**"):
        return None  # an italic line quotes a reader's gap line, which follows the reader's own rule
    m = FAIL_GROUPED.match(st) or FAIL_SINGLE.match(st)
    if not m:
        return None
    reason = re.sub(r"\s+", " ", m.group(2)).strip(" *_.;").lower()
    return (m.group(1).lower(), reason) if reason else None

JUDGMENT = [
    "M3  Every unread source, skipped group or early stop in the run record is named or counted on screen.",
    "M5  A version line on screen comes with a version mismatch in the run record.",
    "M7  Each consequence line before a choice would change the choice.",
    "M14 No 'decide when ready' item is asked before the digest is delivered.",
    "M17 The pick sheet shows at least three candidates in full (a thin-week sheet, all of its one or two); folded items are counted and stay pickable.",
    "M16 Interim lengths: status block 4 lines, decision block 5 lines plus options, result block 3 lines.",
    "M6  No link from the run log to another layer of notes.",
    "M10 No option carries a mark; a reply-less run takes a quiet default the message never shows.",
    "M12 A reply in words is read as the option it names; a code like 1A sits next to a label saying what it does.",
    "M15 The improvement matrix comes after the result.",
    "M17 Every option shown in full names the bar it passed.",
    "M18 Nothing before or after a worded message; no unworded sentence on what the run did or checked; an unworded reply is 80 words or fewer, quoted lines aside.",
]


def report_sentence(line):
    """M8: the first-person verb of a sentence that says what the system did, or None.
    Option labels ("**A.** I shared it") and quoted words are the operator's, so they are left out."""
    text = LABEL_OPTION.sub("", line)
    text = OPTION.sub("", text)
    text = QUOTED.sub("", text)
    for m in REPORT.finditer(text):
        verb = m.group(1)
        if verb.lower() not in NOT_PAST:
            return m.group(0).strip()
    return None


MESSAGE_HEAD = re.compile(r"^(#{1,6}\s+Message\b.*|<!--\s*Message\b.*-->)$", re.M)
TEMPLATE_NAME = re.compile(r"\btemplate:\s*([^,]+?)\s*,\s*(.+?)\s*(?:-->)?\s*$")


def split_messages(text):
    return [lines for _, lines in split_captures(text)]


def split_captures(text):
    """(heading, lines) for each message of a capture."""
    parts = MESSAGE_HEAD.split(text)
    out = []
    if len(parts) == 1 and text.strip():
        # A file with no Message heading, such as a run's own pick sheet, is one message.
        print("   note: no Message heading, so the whole file is checked as one message")
        parts = ["", "Message 1, the whole file", text]
    elif parts[0].strip() and not parts[0].lstrip().startswith("#"):
        print("   warn: text before the first Message heading is not checked")
    for head, part in zip(parts[1::2], parts[2::2]):
        lines = []
        for line in part.splitlines():
            s = line.strip()
            if s.startswith(NOTE_PREFIXES) or s.startswith("--- operator"):
                continue
            if s == "---":
                continue
            lines.append(line)
        while lines and not lines[0].strip():
            lines.pop(0)
        out.append((head, lines))
    return out


def paragraphs(lines):
    """Runs of non-blank lines, each trimmed and joined with one space."""
    out, cur = [], []
    for line in lines + [""]:
        if line.strip():
            cur.append(line.strip())
        elif cur:
            out.append(" ".join(cur))
            cur = []
    return out


def plain_title(s):
    return re.sub(r"\s+", " ", EMOJI.sub("", s).replace("*", "").replace("_", "")).strip().casefold()


def template_blocks(path, title, root=ROOT):
    """The fenced blocks of root/path whose first non-blank line is title, as paragraph lists;
    None when the file cannot be read inside the repo."""
    root = pathlib.Path(root).resolve()
    f = (root / path).resolve()
    if root not in f.parents or not f.is_file():
        return None
    blocks, cur, fenced = [], [], False
    try:
        text = f.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return None
    for line in text.splitlines():
        if line.strip().startswith("```"):
            if fenced:
                blocks.append(cur)
            fenced, cur = not fenced, []
            continue
        if fenced:
            cur.append(line)
    want = plain_title(title)
    return [paragraphs(b) for b in blocks if names_block(plain_title(next((l for l in b if l.strip()), "")), want)]


def names_block(first, want):
    """A title names a block when the block's first line, plain, is the title or begins with it, followed by a
    space, a punctuation mark or the line's end: a one-line worded message is named by its opening words."""
    if not want:
        return False
    return first == want or (first.startswith(want) and not first[len(want)].isalnum() and first[len(want)] != "_")


LONE_LINK = re.compile(r"^(?:<?https?://\S+?>?|\[[^\]]+\]\(\S+\))$")


def paragraph_pattern(par):
    """A template paragraph as a pattern: each [placeholder], nested brackets included, stands for any
    text of one character or more. A filled placeholder ends no sentence inside it, so it cannot carry an
    added sentence, unless the placeholder's own words hold one ("[The market was quiet. | ...]")."""
    out, pos, depth, start = [], 0, 0, 0
    for i, ch in enumerate(par):
        if ch == "[":
            if depth == 0:
                start = i
            depth += 1
        elif ch == "]" and depth:
            depth -= 1
            if depth == 0:
                inner = par[start + 1:i]
                # A dot inside a file name ("configuration.md") ends no sentence: only a mark followed by a
                # space or the placeholder's end does.
                fill = ".+" if re.search(r"[.!?](?:\s|$)", inner) else r"(?:(?![.!?]\s)[^\n])+"
                out.append(re.escape(par[pos:start]) + fill)
                pos = i + 1
    out.append(re.escape(par[pos:]))
    return re.compile("".join(out), re.S)


def template_faults(head, lines):
    """M18: with a template named in the heading, the paragraphs that fit no paragraph of it."""
    m = TEMPLATE_NAME.search(head)
    if not m:
        return []
    path, title = m.group(1).strip(), m.group(2).strip()
    blocks = template_blocks(path, title, TEMPLATE_ROOT)
    if not blocks:
        return [f"M18 the named template is not found: no fenced block titled {title!r} in {path}"]
    pars = [p for p in paragraphs(strip_code(lines)) if not LONE_LINK.match(p)]
    best = None
    for block in blocks:
        pats = [paragraph_pattern(p) for p in block]
        extra = [p for p in pars if not any(rx.fullmatch(p) for rx in pats)]
        if best is None or len(extra) < len(best):
            best = extra
    return [f"M18 a paragraph that is not in the worded message {title!r} ({path}): {p[:70]!r}" for p in best]


SHORT_LIMIT = 80


def is_pick_sheet(head, lines):
    """M16: the pick sheet has no limit on the whole message. It is named in its heading, or read from its
    content: a candidate shown as a long bold claim, "**A. Example Pay launched a new plan this week.**".
    A thin-week sheet shows its one or two candidates the same way, in full, so it is a pick sheet too."""
    if re.search(r"pick\s+sheet", head, re.I):
        return True
    for line in lines:
        claim = re.match(r"^\*\*[A-H]\.\s+([^*]+)\*\*", line.strip())
        if claim and len(claim.group(1).split()) > 6:
            return True
    return False


def short_words(lines):
    """M16: the words of a short message. Not counted: lines quoted from the operator's files ("> ..."), fenced
    blocks such as a ready-to-paste post, failure lines (M3 wins over M16), and a decision's options, which
    M16 sets apart ("a decision block in five lines plus its options"): option lines, table rows and list items.
    The limit is on prose."""
    words = 0
    for line in strip_code(lines):
        st = line.strip()
        if not st or st.startswith(">") or st.startswith("|"):
            continue
        # A list item is counted apart from the sentences around it: the limit is on prose, not on what a list plays back.
        if re.match(r"^(?:[-*]|\d+\.)\s", st):
            continue
        if failure_reason(st) or st.startswith("Not read"):
            continue
        if re.match(r"^(?:[-*]\s+)?\*\*[A-H]\.(?:\*\*|\s)", st):
            continue
        words += len([w for w in st.split() if re.search(r"[^\W_]", w)])
    return words


def length_faults(head, lines):
    """M16: a short message (a result, a status, a single question) is 80 words at most; the pick sheet has no limit."""
    if is_pick_sheet(head, lines):
        return []
    n = short_words(lines)
    if n > SHORT_LIMIT:
        return [f"M16 a short message of {n} words, at most {SHORT_LIMIT} (quoted lines, a ready-to-paste post, "
                "failure lines and options aside)"]
    return []


def strip_code(lines):
    """Drop fenced code blocks: a post or a template shown to paste is not message text."""
    out, fenced = [], False
    for line in lines:
        if line.strip().startswith("```"):
            fenced = not fenced
            continue
        if not fenced:
            out.append(line)
    return out


def check_message(n, lines, named=False):
    """The count checks of one message. named: its heading names a template, so it opens with the
    template's own first line and is not held to M1's bold first line."""
    fails, warns = [], []
    body = strip_code(lines)
    text = "\n".join(body)
    first = next((l.strip() for l in body if l.strip()), "")
    if not named and not first.startswith("**") and not STATUS_LINE.match(first):
        fails.append(f"M1  first line is not a bold result, status or decision line: {first[:70]!r}")
    if NARRATION.match(first.strip("* ")):
        fails.append(f"M1  first line narrates the run: {first[:70]!r}")
    for line in body:
        if NARRATION.match(line.strip().strip("*- ")):
            fails.append(f"M8  narration: {line.strip()[:70]!r}")
        elif report_sentence(line):
            fails.append(f"M8  a sentence says what the system did ({report_sentence(line)!r}): {line.strip()[:70]!r}")
    for rx, what in LOG_ONLY:
        if rx.search(text):
            fails.append(f"M4  shows {what}, which belongs in the run log")
    status = [l for l in lines if STATUS_LINE.match(l.strip())]  # a status block may sit in a code block
    # Failure lines are one line per reason (M3), which may take the block past four lines: they count once.
    unread = [l for l in status if l.strip().startswith("Not read")]
    counted = len(status) - len(unread) + min(len(unread), 1)
    if counted > 4:
        fails.append(f"M2  status block has {counted} lines, at most 4")
    if any("?" in l for l in status):
        fails.append("M2  status block asks a question")
    reasons = {}
    for line in lines:  # a status block may sit in a code block
        key = failure_reason(line)
        if key:
            reasons.setdefault(key, []).append(line.strip())
    for (label, reason), hits in reasons.items():
        if len(hits) > 1:
            fails.append(f"M3  {len(hits)} failure lines share one reason ({label.capitalize()}, {reason[:50]}): "
                         "one line names every source it hit")
    details = [l for l in body if re.match(r"^\W*Details\b", l.strip())]
    if len(details) > 1:
        fails.append(f"M6  {len(details)} Details lines, at most 1")
    # Decision blocks: runs of option lines, or one line of inline options.
    # Same-kind items (a numbered list, each with its own A/B) are one block.
    # Labels are deduplicated before the length check.
    blocks, labels, run, numbered_since, question = 0, [], False, False, ""
    for line in body:
        st = line.strip()
        found = [(m.group(1), (m.group(2) or m.group(3) or "")) for m in OPTION.finditer(line)]
        # A pick-sheet candidate is a long bold claim, "**A. Example Pay launched a new plan this week.**".
        claim = re.match(r"^\*\*[A-H]\.\s+([^*]+)\*\*", st)
        is_candidate = bool(CANDIDATE.match(st) and claim and len(claim.group(1).split()) > 6)
        if found and not is_candidate:
            first = re.split(r",| - | · |\|", found[0][1])[0].strip(" *.").lower()
            seen = {l.strip(" *.").lower() for l in labels}
            if found[0][0] == "A" and not run:
                # Same items again (a table of choices, then the Next line) are one question.
                if not (blocks and (numbered_since or first in seen)):
                    blocks += 1
                numbered_since = False
            run = len(found) == 1
            for m in LABEL_OPTION.finditer(line):
                labels.append(m.group(2))
            for letter, label in found:
                if label and not re.search(r"\*\*" + letter + r"\.\*\*", line):
                    labels.append(label)  # the "**A. label**" form: the label sits inside the bold
            if re.search(r"suggested", line, re.I) and re.search(r"\b(pick|which)\b", question, re.I) and re.search(r"\bthree\b|\b3\b|\blead", question, re.I):
                fails.append(f"M13 the pick of three marks a suggestion: {st[:60]!r}")
            if mark(line):
                fails.append(f"M10 an option carries a mark {mark(line)}, and options are never marked: {st[:60]!r}")
            if BOLD_PICK.search(line):
                fails.append(f"M10 an option is picked out by bold alone: {st[:60]!r}")
            if NUMBERED.match(st):
                numbered_since = True
        else:
            if NUMBERED.match(st):
                numbered_since = True
            run = False
            if st.startswith("**") and not is_candidate:
                question = st
        if is_candidate and mark(st):
            fails.append(f"M13 a candidate in the pick is marked {mark(st).strip('( )')}: {st[:60]!r}")
    for k, cell in mark_columns(body):
        fails.append(f"M10 a table column headed {cell!r} marks options, and options are never marked: {body[k].strip()[:60]!r}")
    if blocks > 1:
        fails.append(f"M9  {blocks} decision blocks, at most 1 kind of question per message")
    names = method_names()
    for label in dict.fromkeys(l.strip() for l in labels):
        fault = label_fault(label, names)
        if fault:
            fails.append(fault)
    asks = blocks > 0 or re.search(r"\?\*\*\s*$", text, re.M) or re.search(r"Reply with", text)
    if asks and not re.search(r"No answer", text):
        fails.append("M11 asks a question with no line on what silence does")
    for line in body:
        if bare_code(line):
            fails.append(f"M12 a reply code with no label beside it: {line.strip()[:60]!r}")
    rows, actions = 0, set()
    in_matrix = False
    for line in body:
        if MATRIX_HEAD.match(line.strip()):
            in_matrix = True
            continue
        if in_matrix:
            if line.strip().startswith("|---") or line.strip().startswith("| ---"):
                continue
            if line.strip().startswith("|"):
                rows += 1
                action = line.strip().strip("|").split("|")[0].strip().lower()
                if action in actions:
                    fails.append(f"M15 two matrix rows with the same action: {action[:50]!r}")
                actions.add(action)
            else:
                in_matrix = False
    if rows > 8:
        fails.append(f"M15 improvement matrix has {rows} rows, at most 8")
    return fails, warns, rows > 0


def check_skills(root):
    """Skills mode: every fenced block holding an option line in skills/*/SKILL.md,
    templates/*.md and rules/*.md follows the countable message rules, and every fenced
    message block's bold title opens only with an emoji from the emoji list."""
    root = pathlib.Path(root)
    names = method_names(root)
    allowed = emoji_list(root)
    files = sorted(root.glob("skills/*/SKILL.md")) + sorted(root.glob("templates/*.md")) + sorted(root.glob("rules/*.md"))
    if not files:
        print(f"cannot check: no skills/*/SKILL.md, templates/*.md or rules/*.md under {root}")
        return 2
    if not allowed:
        print("cannot check: no emoji list under THE EMOJI SYSTEM in rules/language-guidelines.md")
        return 2
    faults = 0
    for f in files:
        rel = f.relative_to(root).as_posix()
        lines = f.read_text().splitlines()
        # Option lines written in prose, outside any fence, such as a skill's one-line
        # "**Next:** A. Confirm · B. Correct a line": no option carries a mark (M10).
        fenced, prose = False, []
        for n, l in enumerate(lines, 1):
            if l.strip().startswith("```"):
                fenced = not fenced
                continue
            if fenced or not PROSE_OPTION.search(l):
                continue
            if mark(l):
                prose.append((n, f"M10 an option carries a mark {mark(l)}: options are never marked"))
            if BOLD_PICK.search(l):
                prose.append((n, "M10 an option is picked out by bold alone: options are never marked"))
        for n, msg in prose:
            print(f"FAIL {rel}:{n}: {msg}")
        faults += len(prose)
        i = 0
        while i < len(lines):
            if not lines[i].strip().startswith("```"):
                i += 1
                continue
            # Code in a named language (```python, ```json) is not a message.
            lang = lines[i].strip()[3:].strip().lower()
            code_block = lang not in ("", "markdown", "md", "text")
            start = i
            j = i + 1
            while j < len(lines) and not lines[j].strip().startswith("```"):
                j += 1
            block = [] if code_block else lines[start + 1:j]
            opts = [(start + 2 + k, m) for k, l in enumerate(block) for m in LABEL_OPTION.finditer(l)]
            # The "**A. label**" form, label inside the bold; a longer bold claim is a pick-sheet candidate, not an option.
            inner = [(start + 2 + k, m) for k, l in enumerate(block) for m in OPTION.finditer(l)
                     if m.group(3) and len(m.group(3).split()) <= 6]
            out = []
            # Every message block's bold title, with options or not, opens only with a listed emoji.
            for k, l in enumerate(block):
                t = BOLD_TITLE.match(l)
                e = t and (t.group(1) or t.group(2))
                if e and plain_emoji(e) not in allowed:
                    out.append((start + 2 + k, f"emoji {e} on a title is not on the emoji list "
                                "(THE EMOJI SYSTEM, rules/language-guidelines.md)"))
            for k, cell in mark_columns(block):
                out.append((start + 2 + k, f"M10 a table column headed {cell!r} marks options: options are never marked"))
            if opts or inner:
                for n, m in opts:
                    fault = label_fault(m.group(2), names)
                    if fault:
                        out.append((n, fault))
                for n, m in inner:
                    fault = label_fault(m.group(3), names)
                    if fault:
                        out.append((n, fault))
                for k, l in enumerate(block):
                    if (LABEL_OPTION.search(l) or OPTION.search(l)) and mark(l):
                        out.append((start + 2 + k, f"M10 an option carries a mark {mark(l)}: options are never marked"))
                    if BOLD_PICK.search(l):
                        out.append((start + 2 + k, "M10 an option is picked out by bold alone: options are never marked"))
                if not any(l.strip().startswith("*No answer") for l in block):
                    out.append((start + 1, "M11 the question has no line on what silence does (*No answer: ...*)"))
                for k, l in enumerate(block):
                    if bare_code(l):
                        out.append((start + 2 + k, f"M12 a reply code with no label beside it: {l.strip()[:60]!r}"))
            for n, msg in sorted(out):
                print(f"FAIL {rel}:{n}: {msg}")
            faults += len(out)
            i = j + 1
    print(f"\n{faults} message block fault(s) in {len(files)} skill, template and rule file(s)" if faults
          else f"PASS: every message block in {len(files)} skill, template and rule file(s) follows the countable rules")
    return 1 if faults else 0


HEADLINE_CUTOFF = re.compile(r"Update headline rules apply from version:\s*(\d+)\.(\d+)\.(\d+)")
HEADLINE_SYSTEM = "Words an update headline never uses:"
HEADLINE_DENIAL = "Denial words an update headline never uses:"
HEADLINE_NAMES = "Method names an update headline may use:"
VERSION = re.compile(r"^`(\d+)\.(\d+)\.(\d+)`")
# A sentence ends at . ! or ? followed by a space and more text, or by a capital with no space.
# A stop after a known abbreviation or a dotted initial (U.S., C.E.O.) ends no sentence.
SENTENCE_END = re.compile(r"[.!?](?:\s+(?=\S)|(?=[A-Z]))")
ABBREVIATIONS = {"e.g", "i.e", "etc", "vs", "inc", "ltd", "co", "corp", "st", "mr", "ms", "dr", "no", "approx"}


def more_than_one_sentence(text):
    """True when text holds a sentence end with more text after it."""
    for m in SENTENCE_END.finditer(text):
        if text[m.start()] == ".":
            before = re.search(r"([\w.]+)$", text[:m.start()])
            word = before.group(1).lower() if before else ""
            if word in ABBREVIATIONS or re.fullmatch(r"(?:[a-z]\.)*[a-z]", word):
                continue
            if re.fullmatch(r"\d+", word) and re.match(r"\.\d", text[m.start():]):
                continue
        return True
    return False


def headline_rules(root):
    """The cutoff version and the two word lists for update headlines, read from
    rules/language-guidelines.md (Part 4, Update headlines). None when a line is missing."""
    path = pathlib.Path(root) / "rules" / "language-guidelines.md"
    if not path.is_file():
        return None
    cutoff, system, denial, names = None, None, None, []
    for line in path.read_text().splitlines():
        plain = line.replace("*", "").strip()
        m = HEADLINE_CUTOFF.match(plain)
        if m and cutoff is None:
            cutoff = tuple(int(g) for g in m.groups())
        for label, kind in ((HEADLINE_SYSTEM, "system"), (HEADLINE_DENIAL, "denial"), (HEADLINE_NAMES, "names")):
            if plain.startswith(label):
                words = re.findall(r"[\"\u201c\u201d`]([^\"\u201c\u201d`]+)[\"\u201c\u201d`]", plain[len(label):])
                words = [w.strip().replace("\u2019", "'") for w in words if w.strip()]
                if kind == "system" and system is None:
                    system = words
                if kind == "denial" and denial is None:
                    denial = words
                if kind == "names" and not names:
                    names = words
    if cutoff is None or not system or not denial:
        return None
    return cutoff, system, denial, names


def without_names(text, names):
    """Text with every method name the operator knows taken out, longest first."""
    for name in sorted(names, key=len, reverse=True):
        text = re.sub(r"(?<![\w'-])" + r"[\s-]+".join(re.escape(p) for p in re.split(r"[\s-]+", name)) + r"(?![\w'-])", " ", text, flags=re.I)
    return text


def words_in(text, words):
    """The listed words or phrases found in text as whole words, any case."""
    text = text.replace("\u2019", "'")
    found = []
    for w in words:
        pattern = r"(?<![\w'])" + r"\s+".join(re.escape(part) for part in w.split()) + r"(?![\w'-])"
        if re.search(pattern, text, re.I):
            found.append(w)
    return found


def check_changelog(root):
    """Changelog mode. Operators read every update headline in CHANGELOG.md in
    the Update available line. Every headline uses only emoji from the emoji
    list. From the version named in rules/language-guidelines.md (Part 4,
    Update headlines), a headline also follows U1 to U3:
    U1 it uses no word from the list of words an update headline never uses;
    U2 it uses no denial word; U3 it is one sentence, and a fix release has
    nothing after it on its line and no line below it. An entry with no
    bold headline fails."""
    root = pathlib.Path(root)
    allowed = emoji_list(root)
    if not (root / "CHANGELOG.md").is_file():
        print(f"cannot check: no CHANGELOG.md under {root}")
        return 2
    if not allowed:
        print("cannot check: no emoji list under THE EMOJI SYSTEM in rules/language-guidelines.md")
        return 2
    rules = headline_rules(root)
    if rules is None:
        print("cannot check: rules/language-guidelines.md needs the lines \"Update headline rules apply "
              f"from version: X.Y.Z\", \"{HEADLINE_SYSTEM} ...\" and \"{HEADLINE_DENIAL} ...\" (Part 4, Update headlines)")
        return 2
    cutoff, system, denial, names = rules
    faults = 0
    lines = (root / "CHANGELOG.md").read_text().splitlines()
    for n, line in enumerate(lines, 1):
        m = HEADLINE.match(line)
        if not m:
            v = VERSION.match(line)
            if v and tuple(int(g) for g in v.groups()) >= cutoff:
                print(f"FAIL CHANGELOG.md:{n}: U3 the entry has no bold headline")
                faults += 1
            continue
        headline = m.group(1)
        for e in emoji_faults(headline, allowed):
            print(f"FAIL CHANGELOG.md:{n}: emoji {e} in an update headline is not on the emoji list "
                  "(THE EMOJI SYSTEM, rules/language-guidelines.md)")
            faults += 1
        v = VERSION.match(line)
        version = tuple(int(g) for g in v.groups())
        if version < cutoff:
            continue
        for w in words_in(without_names(headline, names), system):
            print(f"FAIL CHANGELOG.md:{n}: U1 the headline says how the system works ({w!r}); "
                  "say what changes for the operator")
            faults += 1
        for w in words_in(headline, denial):
            print(f"FAIL CHANGELOG.md:{n}: U2 the headline uses a denial ({w!r}); say what is true, in positive words")
            faults += 1
        if more_than_one_sentence(headline):
            print(f"FAIL CHANGELOG.md:{n}: U3 the headline is more than one sentence")
            faults += 1
        if version[2] > 0 and line[m.end():].strip():
            print(f"FAIL CHANGELOG.md:{n}: U3 a fix release has only its one-sentence headline, "
                  "nothing after it")
            faults += 1
        if version[2] > 0:
            for k in range(n, len(lines)):
                below = lines[k].strip()
                if not below:
                    continue
                if HEADLINE.match(below) or VERSION.match(below) or below.startswith("#") or below == "---":
                    break
                print(f"FAIL CHANGELOG.md:{k + 1}: U3 a fix release may have no note or line below its headline")
                faults += 1
                break
    print(f"\n{faults} fault(s) in CHANGELOG.md headlines (emoji, U1 to U3)" if faults
          else "PASS: every CHANGELOG.md update headline follows the emoji list and U1 to U3")
    return 1 if faults else 0


def main(paths):
    failed = False
    for p in paths:
        msgs = split_captures(pathlib.Path(p).read_text())
        print(f"== {p}: {len(msgs)} message(s)")
        if not msgs:
            print("   FAIL: the file holds no message to check")
            failed = True
            continue
        matrices = 0
        for i, (head, lines) in enumerate(msgs, 1):
            fails, warns, has_matrix = check_message(i, lines, named=bool(TEMPLATE_NAME.search(head)))
            fails += template_faults(head, lines)
            fails += length_faults(head, lines)
            matrices += has_matrix
            for f in fails:
                print(f"   message {i}: FAIL {f}")
            for w in warns:
                print(f"   message {i}: warn {w}")
            failed |= bool(fails)
        if matrices > 1:
            print(f"   FAIL M15 {matrices} improvement matrices, at most 1 per run")
            failed = True
    print("\nJudgment checks, answered by the reviewer on the same run:")
    for j in JUDGMENT:
        print(f"   [ ] {j}")
    print("\nFAIL" if failed else "\nPASS (count checks)")
    return 1 if failed else 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    if sys.argv[1] == "--skills":
        sys.exit(check_skills(sys.argv[2] if len(sys.argv) > 2 else "."))
    if sys.argv[1] == "--changelog":
        sys.exit(check_changelog(sys.argv[2] if len(sys.argv) > 2 else "."))
    args = sys.argv[1:]
    if args[0] == "--root" and len(args) > 2:
        # Worded messages a capture names are read from this repo copy (a pull request's files), not this script's.
        TEMPLATE_ROOT = pathlib.Path(args[1])
        args = args[2:]
    sys.exit(main(args))
