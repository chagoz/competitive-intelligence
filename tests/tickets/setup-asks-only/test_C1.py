"""C1: no option in setup, runs or skills shows (suggested) or any other mark.

Reads every skill, template and rule file (skills/*/SKILL.md and the other
.md files in skill folders, templates/*.md, rules/*.md) and every script in a
skill folder (skills/**/*.py) of <repo_root>:
- no option line (`**A.** label`, `**A. label**`, or a Next line with
  `A. label`) carries a mark: "(suggested)", "*(suggested)*",
  "(recommended)", "(your setting)", "(default)", "(best)" or "(preferred)",
  any case;
- no option is a bold-only pick (`**A.** **label**`);
- no sentence tells a run to mark an option: a sentence holding "suggest"
  and "mark", or "the suggested option/action/one/answer", or "one suggested",
  passes only when every clause of it that holds "suggest" is negated (no,
  not, never, none, without...);
- no line of a skill script, or of a ```python block in a skill file, counts
  a "suggested" mark as required (a line holding "suggested" passes only when
  it also holds "== 0", "not", "no " or "never").
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

ASKS_MARK = re.compile(r"suggest\w*\b.*\bmark(s|ed|ing)?\b|\bmark(s|ed|ing)?\b.*\bsuggest|\bthe suggested (option|action|one|answer|pick)\b"
                       r"|\bone suggested\b|\bis the suggested\b|\bsuggested option\b", re.I)


def test(root):
    errors = []
    files = c.method_files(root)
    if not files:
        raise c.Fail("no skill, template or rule files found")
    for path in files:
        r = c.rel(root, path)
        text = c.read(root, r)
        fenced_py = False
        for n, line in enumerate(text.splitlines(), 1):
            st = line.strip()
            if st.startswith("```"):
                fenced_py = st[3:].strip().lower() == "python" and not fenced_py
                continue
            if fenced_py:
                if re.search(r"suggested", line, re.I) and not re.search(r"==\s*0|\bnot\b|\bno |\bnever\b", line):
                    errors.append(f"{r}:{n}: code counts a suggested mark as required: {st[:90]!r}")
                continue
            if c.OPTION_LINE.search(line) and c.MARK.search(line):
                errors.append(f"{r}:{n}: an option carries a mark {c.MARK.search(line).group(0)!r}: {st[:90]!r}")
            if c.BOLD_PICK.search(line):
                errors.append(f"{r}:{n}: an option is marked by bold alone: {st[:90]!r}")
        for s in c.sentences(re.sub(r"(?ms)^\s*```.*?^\s*```", "", text)):
            if ASKS_MARK.search(s) and any(re.search(r"suggest", k, re.I) and not c.negated(k) for k in c.clauses(s)):
                errors.append(f"{r}: a sentence asks for a marked option: {s[:140]!r}")
    for path in sorted(set(__import__("glob").glob(os.path.join(root, "skills", "**", "*.py"), recursive=True))):
        r = c.rel(root, path)
        for n, line in enumerate(c.read(root, r).splitlines(), 1):
            if re.search(r"suggested", line, re.I) and not re.search(r"==\s*0|\bnot\b|\bno |\bnever\b", line):
                errors.append(f"{r}:{n}: the script counts a suggested mark as required: {line.strip()[:90]!r}")
    return errors


if __name__ == "__main__":
    c.main(test)
