"""C2 (h), round 1 B8: docs/skills-index.md states the number of skills the
plugin really installs.

The count is read from the tree, never hard-coded: the folders under
skills/ that hold a SKILL.md.

Asserts: no sentence of docs/skills-index.md (HTML comments removed) that
speaks of skills, workflows or the plugin ("skill", "workflow" or
"plugin") states a total with a determiner and a number ("the five", "all
five", "these five", "those five", "the 5": a number word from one to
twelve, or digits) other than the real count.

The number counts as a total when what follows it, after at most two
words that do not narrow the set ("core", "main", "installed",
"bundled", "plugin", "available", "built-in", "included", "current",
"key", "Claude"), is "skills", "workflows", "Claude" or a verb ("are",
"install", "is", "run", "work"), or punctuation or the end of the
sentence. So "the five core skills" is a total.

A qualified subset is not a total: a modifier that narrows the set ("the
two cadence skills"), or a relative clause after the noun ("the two
skills that run on a schedule", "the one skill you run once"), unless that
clause speaks of the whole plugin or system ("plugin", "install",
"bundle", "ship", "make up", "come with", "includ", "this ... system", "the work",
"everything", "together"), as in "the five workflows that run this
system" or "the five Claude Skills that do the work". Counts without a determiner, such as
"Two skills now run as two runs", are not read. Dated history notes (a
paragraph opening with an italic date, such as "*September 8, 2026: ..."
or "*Recorded September 4, 2026, ...") record what was true then and are
not read. Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

WORDS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve"]

base = os.path.join(h.root(), "skills")
if not os.path.isdir(base):
    h.finish(["skills/ is missing"], "")
count = sum(1 for d in os.listdir(base)
            if os.path.isdir(os.path.join(base, d)) and os.path.isfile(os.path.join(base, d, "SKILL.md")))
idx = h.read("docs/skills-index.md")
if idx is None:
    h.finish(["docs/skills-index.md is missing"], "")
num = "|".join(WORDS) + r"|\d+"
DATED = re.compile(r"^\*(Recorded\s+)?[A-Z][a-z]+ \d{1,2}, \d{4}")
WHOLE = r"(?:(?:core|main|installed|bundled|plugin|available|built-in|included|current|key|claude)\s+){0,2}"
NEXT = re.compile(r"\s*" + WHOLE +
                  r"($|[\].,;:)*]|(?P<noun>skills?|workflows?)\b|(claude|are|install\w*|is|run\w*|work\w*)\b)")
RELATIVE = re.compile(r"\s+(that|which|who|whose|you|we|i)\b(?P<rest>.*)$")
WHOLE_PLUGIN = re.compile(r"plugin|install|bundle|ship|make up|makes up|come with|comes with|includ|(this|the|whole) (\w+ ){0,3}?system|the work|everything|together")
kept = "\n\n".join(p for p in h.paragraphs(idx) if not DATED.match(p))
problems = []
for s in h.sentences(kept):
    low = s.lower()
    if not re.search(r"skill|workflow|plugin", low):
        continue
    for m in re.finditer(rf"\b(the|all|these|those)\s+({num})\b", low):
        nxt = NEXT.match(low, m.end())
        if not nxt:
            continue
        if nxt.group("noun"):
            rel = RELATIVE.match(low, nxt.end())
            if rel and not WHOLE_PLUGIN.search(rel.group("rest")):
                continue
        word = m.group(2)
        n = int(word) if word.isdigit() else WORDS.index(word)
        if n != count:
            problems.append(f"docs/skills-index.md says {m.group(0)!r} where skills/ holds {count}: " + s[:140])
h.finish(problems, f"docs/skills-index.md states no skill total other than {count}")
