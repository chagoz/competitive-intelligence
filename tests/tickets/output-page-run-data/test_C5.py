"""C5: one Claude output page holds every kind of edition.

Read: templates/read-layer-adapters.md (whole file, and its Claude Artifact
output page note) and the §11 block of rules/operating-rules.md (see
harness.py). A unit is a paragraph, or one line of it (a table row, a list
item).
- The adapter: some unit names weekly, flash and monthly (whole words, any
  case) and says they share one page: "page" with "one", "same", "single"
  or "shared". Some unit names "index" and either all three kinds or
  "every kind", "all kinds", "each kind", "every edition" or "all
  editions"; it must not say "each output" or "per output" in the same
  breath.
- The adapter no longer says each output has a page of its own: none of
  "page per output", "each have one page", "each has one page", "each
  output has one/a/its own page", "a page of its own", "own page".
- The §11 block names weekly, flash and monthly, says they go on one page
  (as above), and does not say "each output's page", "page per output" or
  "each output has ... page".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

KINDS = [re.compile(r"\bweekly\b", re.I), re.compile(r"\bflash\b", re.I), re.compile(r"\bmonthly\b", re.I)]
ONE_PAGE = re.compile(r"\b(one|same|single|shared)\b[^.|]{0,60}\bpage\b|\bpage\b[^.|]{0,40}\b(shared|in common)\b", re.I)
EVERY = re.compile(r"\b(every|all|each)\s+kinds?\b|\b(every|all)\s+editions?\b", re.I)
PER_OUTPUT = re.compile(r"\beach output\b|\bper output\b", re.I)
OWN_PAGE = re.compile(
    r"page per output|each (?:have|has) (?:one|a|its own) page|each output(?:'s)? has (?:one|a|its own) page"
    r"|a page of its own|\bown page\b|each output's page", re.I)


def all_kinds(u):
    return all(k.search(u) for k in KINDS)


def claude_index_rows(adapter):
    """The Claude Artifact rows of the table under the Index per output heading."""
    lines = h.section(adapter, "index per output")
    return [l for l in lines if re.match(r"^\|\s*Claude Artifact\b", l.strip())]


def run(root):
    adapter = h.read(root, h.ADAPTER)
    block = h.rules_block(root)
    errors = []
    us = h.units(adapter)
    if not any(all_kinds(u) and ONE_PAGE.search(u) and not OWN_PAGE.search(u) for u in us):
        errors.append(f"{h.ADAPTER} does not say that weekly digests, flash reports and monthly reviews share one page")
    index_units = [u for u in us if re.search(r"\bindex\b", u, re.I)] + claude_index_rows(adapter)
    if not any((all_kinds(u) or EVERY.search(u)) and not PER_OUTPUT.search(u) for u in index_units):
        errors.append(f"{h.ADAPTER} does not say that every kind of edition shares one index")
    for m in OWN_PAGE.finditer(adapter):
        a = adapter.rfind("\n", 0, m.start()) + 1
        b = adapter.find("\n", m.end())
        line = adapter[a:b if b >= 0 else None]
        errors.append(f"{h.ADAPTER} still says each output has a page of its own: {m.group(0)!r} (in {line.strip()[:90]!r})")
    if not all_kinds(block):
        missing = [w for w, k in zip(("weekly", "flash", "monthly"), KINDS) if not k.search(block)]
        errors.append(f"{h.RULES} §11 (Adding an edition on a Claude Artifact) does not name: " + ", ".join(missing))
    if not ONE_PAGE.search(block):
        errors.append(f"{h.RULES} §11 (Adding an edition on a Claude Artifact) does not say the editions go on one page")
    for m in OWN_PAGE.finditer(block):
        errors.append(f"{h.RULES} §11 (Adding an edition on a Claude Artifact) still says each output has its own page: {m.group(0)!r}")
    return errors


if __name__ == "__main__":
    h.main(run)
