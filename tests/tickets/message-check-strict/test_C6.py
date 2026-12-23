"""C6: the repo at the build passes skills mode; the lines that fail today
are rewritten into the owner-approved wording of 14 December, the emoji
table lists the eight new emoji, "What buyers will hear" stays as a listed
method name, and the existing check-messages fixtures keep their results.

Text is compared with the emoji variation selector (U+FE0F) removed and a
curly apostrophe read as a straight one.
- `python3 <pr_root>/scripts/check-messages.py --skills <pr_root>` (run
  from a temp folder): expect exit 0 and no line holding FAIL.
- rules/language-guidelines.md, section THE EMOJI SYSTEM: a table row whose
  first cell is the emoji and whose second cell (Means) holds, case
  ignored: 📉 "quiet market"; 📭 "no edition"; 🩹 "fix"; 🧩 "missing
  piece"; 🔗 "sources" and "websites"; 🎚️ "tune" and "topic"; 🏷️ "name"
  and "owner"; ✏️ "correction".
- skills/weekly-digest/SKILL.md holds: "📉 Your market has been quiet for",
  "Send it every two weeks", "Change nothing", "🏷️", "Follow Sample Group
  instead" (or "Follow [placeholder] instead"), "Follow both as one
  company", "Keep the name", "🔗", "I'll send it", "Follow from news only",
  "Follow some", "🎚️", "Suggest one for me", "Refocus the", "Change how we
  search", "Suggest a replacement for", "you never picked it to lead
  your digest", "Keep watching", "📭 No edition this week", "🩹 [The fix".
  The rename question ("✏️ We renamed two labels", "Update the labels",
  "Keep the old labels") is not asked for: the operator decided on
  15 Dec 2026 that renamed labels are renamed at the start of every run,
  without asking.
- skills/competitive-mission/SKILL.md holds: "🧩 We can't fully compare
  you with", "Go ahead without it", "I'll send the page".
- templates/slack-message-template.md holds: "How should your weekly team
  post end?", an option A labelled "A question", "Which team it affects",
  "An action to take", "No last line".
- None of the three files holds "Track as one", "Merge them", "Widen the
  watch" or "Keep it as is".
- No option line (`**X.** label`, with or without `- `) is left with these
  labels: in skills/competitive-mission/SKILL.md, `Go without it` followed
  by a colon; in skills/weekly-digest/SKILL.md, `Use some:`; in
  templates/slack-message-template.md, `Question (default):`, `Who it
  touches:`, `Action:` or `None:`.
- skills/weekly-digest/SKILL.md keeps an option line whose label is `What
  buyers will hear`, and rules/language-guidelines.md lists that name on
  its "Method names allowed as labels:" line.
- Every case under tests/checks/check-messages/: each fail case (its .md
  files) exits 1 and prints its expect.txt text; each pass case exits 0.
Exit 0 pass, 1 fail.
"""
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

WEEKLY = "skills/weekly-digest/SKILL.md"
MISSION = "skills/competitive-mission/SKILL.md"
SLACK = "templates/slack-message-template.md"

OPTION = re.compile(r"^\s*(?:- )?\*\*[A-H]\.\*\*\s*(.*)$")
OLD = [
    (MISSION, re.compile(r"^Go without it\b[^:]*:")),
    (WEEKLY, re.compile(r"^Use some:")),
    (SLACK, re.compile(r"^(Question \(default\)|Who it touches|Action|None):")),
]
OLD_LABELS = ["Track as one", "Merge them", "Widen the watch", "Keep it as is"]

NEW_EMOJI = [
    ("📉", ["quiet market"]),
    ("📭", ["no edition"]),
    ("🩹", ["fix"]),
    ("🧩", ["missing piece"]),
    ("🔗", ["sources", "websites"]),
    ("🎚️", ["tune", "topic"]),
    ("🏷️", ["name", "owner"]),
    ("✏️", ["correction"]),
]

WANT = {
    WEEKLY: ["📉 Your market has been quiet for", "Send it every two weeks", "Change nothing", "🏷️",
             re.compile(r"Follow (Sample Group|\[[^\]]+\]) instead"), "Follow both as one company", "Keep the name",
             "🔗", "I'll send it", "Follow from news only", "Follow some", "🎚️", "Suggest one for me", "Refocus the",
             "Change how we search", "Suggest a replacement for", "you never picked it to lead your digest",
             "Keep watching", "📭 No edition this week",
             "🩹 [The fix"],
    MISSION: ["🧩 We can't fully compare you with", "Go ahead without it", "I'll send the page"],
    SLACK: ["How should your weekly team post end?", re.compile(r"\bA\.\W*A question\b"), "Which team it affects",
            "An action to take", "No last line"],
}


def norm(s):
    return s.replace("️", "").replace("’", "'")


def labels(root, rel):
    return [m.group(1).strip() for m in (OPTION.match(l) for l in h.read(root, rel).splitlines()) if m]


def test(root):
    errors = []
    work = h.workdir()
    try:
        code, out = h.run_py(os.path.join(root, h.CHECK), ["--skills", root], work)
        if code != 0 or h.fail_lines(out):
            errors.append(f"skills mode on the repo: expected exit 0 and no FAIL line, got exit {code}:\n"
                          + h.tail(out, 20))

        try:
            rows = h.emoji_rows(root)
        except h.Fail as e:
            rows = None
            errors.append(str(e))
        if rows is not None:
            for emoji, words in NEW_EMOJI:
                means = rows.get(h.base_emoji(emoji))
                if means is None:
                    errors.append(f"{h.GUIDE}: {emoji} has no row in the {h.EMOJI_HEAD} tables")
                elif not all(w in means.lower() for w in words):
                    errors.append(f"{h.GUIDE}: the row of {emoji} means {means!r}, expected it to say "
                                  + " and ".join(repr(w) for w in words))

        texts = {rel: norm(h.read(root, rel)) for rel in WANT}
        for rel, wants in WANT.items():
            for w in wants:
                if isinstance(w, str):
                    if norm(w) not in texts[rel]:
                        errors.append(f"{rel}: the approved wording {w!r} is missing")
                elif not w.search(texts[rel]):
                    errors.append(f"{rel}: the approved wording /{w.pattern}/ is missing")
            for old in OLD_LABELS:
                if old in texts[rel]:
                    errors.append(f"{rel}: the old label {old!r} is still there")

        for rel, rx in OLD:
            left = [l for l in labels(root, rel) if rx.search(l)]
            if left:
                errors.append(f"{rel}: old option line(s) still there: " + "; ".join(left))
        if "What buyers will hear" not in [re.sub(r"\s*\*?\(suggested\)\*?", "", l).strip()
                                           for l in labels(root, WEEKLY)]:
            errors.append(f"{WEEKLY}: no option line 'What buyers will hear' left")
        names = h.method_names(root)
        if names is None:
            errors.append(f"{h.GUIDE}: no line '{h.METHOD_LINE} ...'")
        elif "What buyers will hear" not in names:
            errors.append(f"{h.GUIDE}: 'What buyers will hear' is not on the '{h.METHOD_LINE}' line: {names}")

        cases = os.path.join(root, "tests", "checks", "check-messages")
        for kind in ("fail", "pass"):
            d = os.path.join(cases, kind)
            if not os.path.isdir(d):
                errors.append(f"tests/checks/check-messages/{kind}/ is missing")
                continue
            for case in sorted(os.listdir(d)):
                cd = os.path.join(d, case)
                if not os.path.isdir(cd):
                    continue
                mds = sorted(os.path.join(p, f) for p, _, fs in os.walk(cd) for f in fs
                             if f.endswith(".md") and f.lower() != "readme.md")
                code, out = h.run_py(os.path.join(root, h.CHECK), mds, work)
                if kind == "pass" and code != 0:
                    errors.append(f"pass case {case}: expected exit 0, got {code}:\n" + h.tail(out))
                if kind == "fail":
                    exp = os.path.join(cd, "expect.txt")
                    want = open(exp, encoding="utf-8").read().strip() if os.path.isfile(exp) else ""
                    if code != 1 or (want and want not in out):
                        errors.append(f"fail case {case}: expected exit 1 and {want!r} in the output, got exit "
                                      f"{code}:\n" + h.tail(out))
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return errors


if __name__ == "__main__":
    h.main(test)
