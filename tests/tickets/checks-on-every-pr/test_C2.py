"""C2: check-messages runs on every changed capture file, and the job states
the reason when none changed.

Static: the workflow passes --changed to the runner, and builds the list
from the API (pulls/<n>/files), never from git diff (spec 8). Whether the
real API call returns the right list is the live part (criteria.md).
Behaviour (runner with --changed): no capture changed -> green and the line
"check-messages: no capture changed"; one clean changed capture -> green and
no such line; one bad changed capture -> red with a FAIL line naming
check-messages; a clean and a bad capture both changed -> red (every file is
checked, not just the first); the reason line is absent when a capture was
checked.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

REASON = "check-messages: no capture changed"


def run(root):
    lines = h.workflow_lines(root)
    runner = [h.run_text(s) for s in h.steps(lines) if "run-checks.py" in h.run_text(s)]
    h.need(any("--changed" in r for r in runner),
           "no step running run-checks.py passes --changed, so it cannot know which captures changed")
    text = "\n".join(lines)
    h.need(re.search(r"pulls/[^\s'\"]*/files", text),
           "the changed-file list is not read from the API (pulls/<n>/files); pr/ is a shallow checkout")
    h.need(not re.search(r"\bgit\s+(diff|log|show)\b", text),
           "the changed-file list comes from git; pr/ is a shallow checkout, read pulls/<n>/files instead")

    tmp = h.baseline(root)
    try:
        pr = os.path.join(tmp, "pr")
        out = h.assert_green(tmp, "no capture changed", changed=["README.md"])
        h.need(REASON in out, f"no capture changed, but the runner does not print '{REASON}'\n{h.tail(out)}")

        out = h.assert_green(tmp, "no file changed at all", changed=[])
        h.need(REASON in out, f"empty change list, but the runner does not print '{REASON}'")

        h.write(os.path.join(pr, "tests", "captures", "zz-good.md"), h.GOOD_CAPTURE)
        out = h.assert_green(tmp, "one clean capture changed", changed=["tests/captures/zz-good.md"])
        h.need(REASON not in out, "a capture changed, yet the runner says none changed")

        h.write(os.path.join(pr, "tests", "captures", "zz-bad.md"), h.BAD_CAPTURE)
        h.assert_red(tmp, "one bad capture changed", changed=["tests/captures/zz-bad.md"], mention="check-messages")
        h.assert_red(tmp, "a clean then a bad capture changed",
                     changed=["tests/captures/zz-good.md", "tests/captures/zz-bad.md"], mention="check-messages")
        h.assert_red(tmp, "a bad then a clean capture changed",
                     changed=["tests/captures/zz-bad.md", "tests/captures/zz-good.md"], mention="check-messages")
        h.write(os.path.join(pr, "tests", "captures", "sub", "zz-bad2.md"), h.BAD_CAPTURE)
        h.assert_red(tmp, "a bad capture in a subfolder of tests/captures changed",
                     changed=["README.md", "tests/captures/sub/zz-bad2.md"], mention="check-messages")
    finally:
        h.cleanup(tmp)


if __name__ == "__main__":
    h.main(run)
