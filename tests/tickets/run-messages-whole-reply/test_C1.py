"""C1: superseded by reply-rule-in-system.

This test locked the reply rule's CLAUDE.md template, its §11 paragraph and §12 line. Version 2.34.0 put the reply rule in a CLAUDE.md file
that runs wrote into the operator's project; the rule now lives in the plugin
itself, as skills/reply-rule, and no run writes CLAUDE.md. The new design is
locked by tests/tickets/reply-rule-in-system. This test asserts nothing and
reads nothing; it takes <pr_root> like every ticket test and passes.
Exit 0 pass.
"""
import sys

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("usage: python3 test_C1.py <pr_root>")
        sys.exit(1)
    print("PASS (superseded by reply-rule-in-system: nothing asserted)")
    sys.exit(0)
