"""C1: the parity check passes on the example digest page.

Runs, from <pr_root>:
  python3 -I -B skills/weekly-digest/digest_check.py parity
    docs/examples/groundline-weekly-digest.md
    --rendered docs/examples/groundline-digest-page.html
    --view week-2026-11-30
Pass when it exits 0 and prints PASS. Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def run(root):
    ok, out = h.parity(root, h.path(root, h.DIGEST), h.path(root, h.DIGEST_PAGE), h.EDITION_VIEW)
    if not ok:
        return [f"parity on {h.DIGEST_PAGE} --view {h.EDITION_VIEW} against {h.DIGEST} does not pass:\n" + h.short(out)]
    return []


if __name__ == "__main__":
    h.main(run)
