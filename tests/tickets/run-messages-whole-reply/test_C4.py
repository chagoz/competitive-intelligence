"""C4: the changelog check passes.

The guide part of this test (a section of docs/using-the-system.md saying
the system adds a section to CLAUDE.md) is superseded by
reply-rule-in-system, which locks that section gone.

Asserts: `python3 -I -B scripts/check-messages.py --changelog <pr_root>`
exits 0.
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def run(root):
    code, out = h.run_check(root, ["--changelog", root])
    if code != 0:
        return [f"{h.CHECK} --changelog exits {code}: {h.short(out)}"]
    return []


if __name__ == "__main__":
    h.main(run)
