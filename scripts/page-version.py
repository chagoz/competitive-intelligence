#!/usr/bin/env python3
"""Tell whether a Claude page was built with the current page kit.

Usage: python3 scripts/page-version.py <page.html>

Reads the <meta name="ci-page-kit" content="N"> that scripts/page-kit.py
writes in a page's head, and compares N with templates/page-kit/VERSION.
A page with no such meta was built before kit versions existed (such as a
page with the old cobalt strip header) and counts as old.

A run calls it before any insertion into a Claude page and before any
republish (operating-rules.md section 11). On OLD the run rebuilds the whole
page from the store in the current kit, at the same address, with no
message to the operator.

Prints CURRENT <n>, OLD <n> or OLD unknown. Exit 0 current, 1 old (rebuild
it), 2 when the page or the kit version cannot be read.
"""
import os
import re
import sys

META = re.compile(r'<meta\s+name=["\']ci-page-kit["\']\s+content=["\'](\d+)["\']', re.I)
KIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'templates', 'page-kit', 'VERSION')


def main(argv):
    if len(argv) != 1:
        print("Usage: python3 scripts/page-version.py <page.html>")
        return 2
    try:
        with open(KIT, encoding="utf-8") as f:
            current = int(f.read().strip())
    except (OSError, ValueError) as e:
        print("CANNOT READ the kit version: %s" % e)
        return 2
    try:
        with open(argv[0], encoding="utf-8", errors="replace") as f:
            page = f.read()
    except OSError as e:
        print("CANNOT READ %s: %s" % (argv[0], e))
        return 2
    # The kit number sits in the page's own head, before its page block. A page saved by the hosting service
    # may carry the service's wrapper head first, so read everything before the page block, not only the first head.
    start = re.search(r'<div\b[^>]*\bclass=["\'](?:[^"\']*\s)?page(?:\s[^"\']*)?["\']', page, re.I)
    head = page[:start.start()] if start else page[:4000]
    m = META.search(head)
    if not m:
        print("OLD unknown")
        return 1
    n = int(m.group(1))
    if n >= current:
        print("CURRENT %d" % n)
        return 0
    print("OLD %d" % n)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
