"""C1: the 15 Dec screenshot text fails the check.

The fixture is the screenshot's text, names, link and numbers invented, its
shape kept: the profiles Share this page once message, then two report
paragraphs ("I checked the published page against the profile file", "I
changed it to a full stop").
Asserts:
 1. fixtures/screenshot-2026-12-15.md (no template named) exits 1 with a
    FAIL line naming M8 or M18.
 2. fixtures/screenshot-2026-12-15-template.md (the same text, its heading
    naming `rules/operating-rules.md, Share this page once`) exits 1 with a
    FAIL line naming M8 or M18.
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def test(root):
    errors = []
    for rel in ("screenshot-2026-12-15.md", "screenshot-2026-12-15-template.md"):
        errors += h.expect_fail(root, h.fixture(rel), rel, ["M8", "M18"])
    return errors


if __name__ == "__main__":
    h.main(test)
