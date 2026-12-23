"""C1: a message that reports a page was already shared fits a worded message
of its own, and the check passes it; one paragraph added fails.

Reads tests/captures/first-digest-result-first.md from <pr_root>: the message
whose heading says the page is "already shared" (Message 5 today, which drops
the ⚠️ line of the "Digest #[N] is ready." block).
Asserts:
 1. That message's heading names a template, `template: <path>, <title>`.
 2. <path> holds a fenced block titled <title> (its first line, or its first
    words, criteria.md) with no ⚠️ line: a worded message of its own, not
    the ⚠️ block with a line left out.
 3. check-messages passes the capture as it is (exit 0, no FAIL line).
 4. The same capture, copied outside <pr_root>, with one paragraph added at
    the end of that message, exits 1 with a FAIL line naming M18.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

EXTRA = "The page is open to your whole organization, so your team can read it now."


def test(root, scratch):
    errors = []
    text = h.read(root, h.CAPTURE)
    shared = [(head, s, e) for head, s, e in h.messages(text) if re.search(r"already\s+shared", head, re.I)]
    if not shared:
        raise h.Fail(f"{h.CAPTURE} has no message whose heading says the page is already shared")
    head, start, end = shared[0]
    m = h.TEMPLATE_NAME.search(head)
    if not m:
        errors.append(f"{h.CAPTURE}: the already-shared message names no worded message: its heading "
                      f"{head.strip()!r} has no 'template: <path>, <title>'")
    else:
        path, title = m.group(1).strip(), m.group(2).strip()
        if not os.path.isfile(os.path.join(root, path)):
            errors.append(f"the already-shared message names {path}, which does not exist")
        else:
            blocks = h.blocks_titled(root, path, title)
            if not blocks:
                errors.append(f"{path} holds no fenced block titled {title!r}")
            elif all(any("\u26a0" in l for l in b) for b in blocks):
                errors.append(f"every block titled {title!r} in {path} holds the ⚠️ share line: the already-shared "
                              "result has no worded message of its own")
    errors += h.expect_pass(root, os.path.join(root, h.CAPTURE), f"{h.CAPTURE} as it is")
    body = text[start:end].rstrip("\n")
    added = text[:start] + body + "\n\n" + EXTRA + "\n\n" + text[end:]
    cap = h.write(os.path.join(scratch, "already-shared-plus-paragraph.md"), added)
    errors += h.expect_fail(root, cap, "the capture with one paragraph added to the already-shared message", ["M18"])
    return errors


if __name__ == "__main__":
    h.main(test)
