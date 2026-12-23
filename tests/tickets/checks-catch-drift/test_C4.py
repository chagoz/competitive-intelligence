"""C4: a short message over 80 words fails the message check, quoted lines and
the pick sheet aside.

Every fixture under fixtures/c4/ is one message, otherwise clean (it passes
every count check main already has). Words are counted as criteria.md says:
every whitespace-separated token holding a letter or a digit, the bold first
line included; lines quoted with `>`, fenced blocks (a ready-to-paste post)
and the pick sheet (a message whose heading holds "pick sheet") not counted.
Asserts:
 1. Each fixtures/c4/fail-*.md exits 1 with a FAIL line naming M16: 81 words;
    79 words plus a second paragraph of 22; the 57 words of the quoted case
    with its 40 quoted words written as a plain paragraph (97 words).
 2. Each fixtures/c4/pass-*.md exits 0 with no FAIL line: 79 words, 80 words,
    57 words plus a 40-word `>` quoted line, 53 words plus a fenced 55-word
    post, and a pick sheet of well over 80 words.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def words(path, quoted=False, fenced=False):
    """The fixture's own word count, by the criteria.md count, as a guard on the fixtures themselves."""
    lines, inside = [], False
    for l in open(path, encoding="utf-8").read().splitlines():
        if l.strip().startswith("```"):
            inside = not inside
            continue
        if h.MESSAGE_HEAD.match(l) or (inside and not fenced) or (l.lstrip().startswith(">") and not quoted):
            continue
        lines.append(l)
    return len([w for w in " ".join(lines).split() if re.search(r"\w", w)])


EXPECTED = {"pass-79-words.md": 79, "pass-80-words.md": 80, "fail-81-words.md": 81,
            "fail-over-80-two-paragraphs.md": 101, "pass-quoted-lines.md": 57, "fail-quote-unmarked.md": 97,
            "pass-ready-to-paste-post.md": 53}


def test(root, scratch):
    errors = []
    fails, passes = h.fixtures("c4", "fail-"), h.fixtures("c4", "pass-")
    if len(fails) < 3 or len(passes) < 5:
        raise h.Fail("fixtures/c4 is missing cases")
    for name, n in EXPECTED.items():
        got = words(h.fixture(os.path.join("c4", name)))
        if got != n:
            raise h.Fail(f"fixtures/c4/{name} holds {got} counted words, not {n}")
    if words(h.fixture("c4/pass-pick-sheet.md")) <= 80:
        raise h.Fail("fixtures/c4/pass-pick-sheet.md is not over 80 words")
    for rel in fails:
        errors += h.expect_fail(root, h.fixture(rel), rel, ["M16"])
    for rel in passes:
        errors += h.expect_pass(root, h.fixture(rel), rel)
    return errors


if __name__ == "__main__":
    h.main(test)
