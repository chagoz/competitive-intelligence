"""C4: the only message is the usual share message, with a link to the
README's page about sharing, and it passes rules M1 to M17 and a cold read.

The cold read and a live run's messages are the test kit's (C5, [kit]).

"The README's page about sharing": the sharing guidance lives in
docs/using-the-system.md, section "How do I share my page?" (the docs are
what the operator calls the README document); README.md is accepted too.

The rules hold one version of the message per page a run shares (the
editions page, the profiles page, the Stories page, and any page added
later). Each is "the usual share message" for its page, so each is held to
the criterion; the count is not fixed.

Asserts:
 1. rules/operating-rules.md holds at least one fenced block titled "Share
    this page once", and one of them is the profiles version (its text
    names profiles), the page this ticket is about.
 2. Every such block holds a Markdown link to README.md or to
    docs/using-the-system.md, any prefix (such as
    [System repository]/blob/main/docs/using-the-system.md) and any anchor.
 3. For every such link with an anchor, the pull request's target file has
    a heading with that GitHub anchor, and that heading is about sharing
    (holds a form of "share"). With no anchor, the target file speaks of
    sharing a page.
 4. Every such block, written as a one-message capture, passes the count
    checks of the pull request's scripts/check-messages.py (exit 0), as a
    capture of a run would (rules M1 to M17, the countable ones).
Exit 0 pass, 1 fail.
"""
import os
import re
import subprocess
import sys
import tempfile
import shutil

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

# A Markdown link target: any prefix, a path ending in .md, an optional anchor.
LINK = re.compile(r"\]\(\s*([^()\n]*?\.md)(#[^)\s]*)?\s*\)")
TARGETS = (h.README, h.SHARING_DOC)


def target(path):
    """The repo file a link goes to, or None when it is neither target."""
    rel = re.sub(r"^.*?/blob/[^/]+/", "", path)
    rel = re.sub(r"^(?:\.{1,2}/)+", "", rel)
    return rel if rel in TARGETS else None


TITLE = "Share this page once"
PROFILES = re.compile(r"\bprofiles?\b", re.I)


def share_once_blocks(root):
    """Every fenced block of the rules whose first line holds the title, with its line number."""
    text = h.read(root, h.RULES)
    found = []
    for m in re.finditer(r"^```[^\n]*\n(.*?)^```", text, re.M | re.S):
        b = m.group(1)
        if b.strip() and TITLE in b.strip().splitlines()[0]:
            found.append((text.count("\n", 0, m.start()) + 1, b))
    return found


def check_block(root, where, block):
    errors = []
    links = [(target(p), a) for p, a in LINK.findall(block) if target(p)]
    if not links:
        errors.append(f"{where} holds no link to {h.SHARING_DOC} or {h.README}")
    for rel, anchor in links:
        if anchor:
            a = anchor[1:]
            if a not in h.anchors(root, rel):
                errors.append(f"{where} links {rel}{anchor}, but {rel} has no heading with that anchor")
            elif not re.search(r"shar", a, re.I):
                errors.append(f"{where} links {rel}{anchor}, a heading that is not about sharing")
        elif not re.search(r"\bshar(e|es|ing)\b[^.\n]{0,80}\bpage", h.read(root, rel), re.I):
            errors.append(f"{where}: {rel} does not speak of sharing a page, and the link names no section")
    tmp = tempfile.mkdtemp(prefix="fpp-cap-")
    try:
        cap = os.path.join(tmp, "capture.md")
        with open(cap, "w", encoding="utf-8") as f:
            f.write("# Capture: first share on a Claude page\n\n## Message 1, share this page once\n\n"
                    + block.strip("\n") + "\n")
        script = os.path.join(root, "scripts", "check-messages.py")
        try:
            p = subprocess.run([sys.executable, "-I", "-B", script, cap], cwd=root, capture_output=True,
                               text=True, timeout=120)
        except subprocess.TimeoutExpired:
            return errors + [f"scripts/check-messages.py timed out on {where}"]
        if p.returncode != 0:
            fails = [l.strip() for l in (p.stdout + p.stderr).splitlines() if "FAIL" in l or "rror" in l]
            errors.append(f"scripts/check-messages.py fails {where} (exit {p.returncode}): "
                          + " | ".join(fails[:5]))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return errors


def test(root):
    blocks = share_once_blocks(root)
    if not blocks:
        return [f"{h.RULES} has no fenced message block whose title is '{TITLE}'"]
    errors = []
    if not any(PROFILES.search(b) for _, b in blocks):
        errors.append(f"{h.RULES} has no profiles version of the {TITLE} message "
                      f"(none of its {len(blocks)} blocks names profiles)")
    for line, block in blocks:
        errors += check_block(root, f"{h.RULES} line {line}, the {TITLE} message", block)
    return errors


if __name__ == "__main__":
    h.main(test)
