"""C3: a paragraph outside the named template fails when the capture names
its template.

The capture names its template in its Message heading, `template: <path>,
<title>` (criteria.md). fixtures/c3/template.md holds two invented worded
messages; its first is titled "Your Groundline profile is live".
Asserts:
 1. Each fixtures/c3/fail-*.md exits 1 with a FAIL line naming M18: an
    extra paragraph at the end, right after the title, between two template
    paragraphs, at the end under an HTML-comment heading; a paragraph from
    the file's other message; a template paragraph with a sentence added;
    and the real profiles Share this page once message
    (rules/operating-rules.md) with its first paragraph reworded.
 2. Each fixtures/c3/pass-*.md exits 0 with no FAIL line: the template
    filled; filled with one paragraph wrapped over two lines; filled with a
    lone link paragraph; filled with a paragraph left out; and the
    extra-paragraph message with no template named.
 3. The real profiles Share this page once block of rules/operating-rules.md
    (the fenced block titled Share this page once holding "competitor
    profile"), its placeholders filled with invented values, under a heading
    naming `rules/operating-rules.md, Share this page once`, exits 0; the
    same with one extra paragraph at the end exits 1 naming M18.
Exit 0 pass, 1 fail.
"""
import os
import re
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

OPS = "rules/operating-rules.md"
EXTRA = ("It holds Groundline only for now. The other competitor names stay plain text until their "
         "profiles are published.")
FILL = {"System repository": "https://github.com/example-org/ci-system"}


def profiles_block(root):
    try:
        text = open(os.path.join(root, OPS), encoding="utf-8").read()
    except OSError as e:
        raise h.Fail(f"cannot read {OPS}: {e}")
    for m in re.finditer(r"^```[^\n]*\n(.*?)^```", text, re.M | re.S):
        body = m.group(1).strip("\n")
        first = next((l for l in body.splitlines() if l.strip()), "")
        if "Share this page once" in first and "competitor profile" in body:
            return body
    raise h.Fail(f"{OPS} holds no fenced Share this page once block naming 'competitor profile'")


def filled(block):
    return re.sub(r"\[([^\[\]]+)\](?!\()", lambda m: FILL.get(m.group(1), "Groundline"), block)


def test(root):
    errors = []
    fails, passes = h.fixtures("c3", "fail-"), h.fixtures("c3", "pass-")
    if len(fails) < 7 or len(passes) < 5:
        raise h.Fail("fixtures/c3 is missing cases")
    for rel in fails:
        errors += h.expect_fail(root, h.fixture(rel), rel, ["M18"])
    for rel in passes:
        errors += h.expect_pass(root, h.fixture(rel), rel)
    body = filled(profiles_block(root))
    head = f"## Message 1, template: {OPS}, Share this page once\n\n"
    work = tempfile.mkdtemp(prefix="message-check-report-")
    try:
        good = os.path.join(work, "real-filled.md")
        with open(good, "w", encoding="utf-8") as f:
            f.write(head + body + "\n")
        errors += h.expect_pass(root, good, "the real profiles Share this page once message, filled")
        bad = os.path.join(work, "real-filled-extra.md")
        with open(bad, "w", encoding="utf-8") as f:
            f.write(head + body + "\n\n" + EXTRA + "\n")
        errors += h.expect_fail(root, bad, "the real profiles Share this page once message plus a paragraph", ["M18"])
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return errors


if __name__ == "__main__":
    h.main(test)
