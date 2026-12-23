#!/usr/bin/env python3
"""Read what the checks workflow needs to know about a pull request.

Usage (in .github/workflows/checks.yml, never on PR text pasted in a shell):
  python3 base/scripts/pr-context.py files <repo> <number> <out file>
      Lists the changed paths from the API (pulls/<n>/files), one per line,
      into <out file>, with the old path of a renamed file too. Exits 2 when
      the list is shorter than the pull request's changed-file count. pr/ is a shallow checkout, so git cannot give them.
      Writes tests_pr=true and slug=<slug> to $GITHUB_OUTPUT when every
      changed path is under tests/tickets/<one slug>/: a test-writer pull
      request. Decided from the changed files only, never from the PR text.
  python3 base/scripts/pr-context.py ticket <event file>
      Finds the "Ticket: <slug>" line in the pull request body, read from the
      GitHub event file, and writes slug=<slug> to $GITHUB_OUTPUT.
      "Ticket: none" says the change has no ticket. No line at all writes
      missing=true, and the check goes red.
  python3 base/scripts/pr-context.py rules <event file> <changed file>
      When the pull request changes text an operator reads (CHANGELOG.md,
      README.md or starter-prompt.md at the root, or anything under skills/,
      templates/, docs/ or rules/),
      its body must hold rule lines, one per writing rule that applies:
          [rule id] pass: "[the words judged]"
      Exits 1 with a FAIL line when there is no rule line, when a rule line
      says fail, or when a rule line names no real writing rule. A real id is
      one rules/language-guidelines.md defines as a bold "**<id>." at the
      start of a line, or the title of one of its headings, case aside; an id
      listing several with commas is real when each is. Exits 0 with a PASS line otherwise, and when no operator text
      changed.
"""
import json
import os
import re
import subprocess
import sys

SLUG = re.compile(r"^[a-z0-9][a-z0-9-]*$")


def output(**values):
    path = os.environ.get("GITHUB_OUTPUT")
    lines = "".join(f"{k}={v}\n" for k, v in values.items())
    if path:
        with open(path, "a", encoding="utf-8") as f:
            f.write(lines)
    print(lines, end="")


def files(repo, number, out):
    p = subprocess.run(["gh", "api", f"repos/{repo}/pulls/{number}"], capture_output=True, text=True)
    if p.returncode != 0:
        print(f"cannot read the pull request: {p.stderr.strip()}")
        return 2
    expected = json.loads(p.stdout).get("changed_files")
    paths, listed, page = [], 0, 1
    while True:
        p = subprocess.run(["gh", "api", f"repos/{repo}/pulls/{number}/files?per_page=100&page={page}"],
                           capture_output=True, text=True)
        if p.returncode != 0:
            print(f"cannot read the changed files: {p.stderr.strip()}")
            return 2
        batch = json.loads(p.stdout or "[]")
        listed += len(batch)
        for f in batch:
            paths.append(f["filename"])
            # A renamed file is listed under its new name; its old place counts too.
            if f.get("previous_filename"):
                paths.append(f["previous_filename"])
        if len(batch) < 100:
            break
        page += 1
    if expected is not None and listed != expected:
        print(f"the API listed {listed} changed files, the pull request has {expected}: cannot check")
        return 2
    with open(out, "w", encoding="utf-8") as f:
        f.write("".join(p + "\n" for p in paths))
    slugs = {p.split("/")[2] for p in paths if p.startswith("tests/tickets/") and p.count("/") >= 3}
    only_tests = bool(paths) and all(p.startswith("tests/tickets/") and p.count("/") >= 3 for p in paths)
    if only_tests and len(slugs) == 1 and SLUG.match(next(iter(slugs))):
        output(tests_pr="true", slug=next(iter(slugs)))
    else:
        output(tests_pr="false", slug="")
    print(f"{len(paths)} changed file(s)")
    return 0


OPERATOR_TEXT = ("skills/", "templates/", "docs/", "rules/")
OPERATOR_FILES = ("CHANGELOG.md", "README.md", "starter-prompt.md")
# One rule line: an optional list marker, a rule id (a letter first, up to 40 characters, backticks allowed),
# pass or fail, a colon, then the judged words in straight or curly quotes, never empty.
RULE_LINE = re.compile(r'^\s*(?:[-*]\s+)?`?([A-Za-z][^`:"\u201c]{0,39}?)`?\s+(pass|fail)\s*:\s*(?:"[^"]+"|\u201c[^\u201d]+\u201d)',
                       re.I)


# A fail line in any markdown shape still counts as a fail: bold, a numbered or quoted list, a table row, any quotes
# or none. Pass lines stay strict (RULE_LINE). A fail is also read loosely after a rule code such as M2 or U3, outside
# quoted words and code blocks, so a fail can never merge unseen while prose that says "fail" stays prose.
FAIL_WORD = re.compile(r"(?:^|[\s;>+.|(])([A-Z]{1,3}\d{1,2}(?:\s*,\s*[A-Z]{1,3}\d{1,2})*)\s*(?:[|:)]|\s[-\u2013\u2014])?\s*\bfails?\b", re.I)
QUOTED = re.compile(r'"[^"]*"|\u201c[^\u201d]*\u201d')
FENCE = re.compile(r"(?ms)^\s*```.*?^\s*```")
COMMENT = re.compile(r"<!--.*?-->", re.S)


GUIDE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "rules", "language-guidelines.md")


def real_ids():
    """The writing rule ids the language guidelines define, lower case: bold rule ids and heading titles."""
    with open(GUIDE, encoding="utf-8") as f:
        text = f.read()
    ids = {m.lower() for m in re.findall(r"(?m)^\*\*([A-Za-z]+\d+)\.", text)}
    ids |= {m.strip().lower() for m in re.findall(r"(?m)^#{1,6}\s+(.+?)\s*#*\s*$", text)}
    return ids


def unknown_ids(rule, known):
    """The parts of a rule id that name no real writing rule."""
    return [part.strip() for part in rule.split(",") if part.strip().lower() not in known]


def operator_text(paths):
    """The changed paths an operator reads."""
    return [p for p in paths if p in OPERATOR_FILES or p.startswith(OPERATOR_TEXT)]


def rules(event_file, changed_file):
    with open(changed_file, encoding="utf-8") as f:
        paths = [line.strip() for line in f if line.strip()]
    changed = operator_text(paths)
    if not changed:
        print("PASS rule-lines: no operator text changed")
        return 0
    with open(event_file, encoding="utf-8") as f:
        body = (json.load(f).get("pull_request") or {}).get("body") or ""
    lines = FENCE.sub("", COMMENT.sub("", body)).splitlines()
    found = [(m.group(1).strip(), m.group(2).lower()) for m in map(RULE_LINE.match, lines) if m]
    for line in lines:
        plain = QUOTED.sub('""', re.sub(r"[*_`]", "", line))
        for part in plain.split(";"):
            m = FAIL_WORD.search(part)
            if m and (m.group(1).strip(), "fail") not in found:
                found.append((m.group(1).strip(), "fail"))
    if not found:
        print(f"FAIL rule-lines: operator text changed ({', '.join(changed[:5])}"
              f"{', ...' if len(changed) > 5 else ''}) and the description holds no rule line. "
              'Add one line per writing rule that applies, in the form [rule id] pass: "[the words judged]". '
              "Then push a new commit: the merge waits for a green run on the latest commit.")
        return 1
    known = real_ids()
    unknown = [part for rule, _ in found for part in unknown_ids(rule, known)]
    if unknown:
        print(f"FAIL rule-lines: a rule line names no real writing rule: {', '.join(unknown)}. "
              "Use an id rules/language-guidelines.md defines, such as M8 or U1, or one of its heading titles. "
              "Then push a new commit: the merge waits for a green run on the latest commit.")
        return 1
    failed = [rule for rule, verdict in found if verdict == "fail"]
    if failed:
        print(f"FAIL rule-lines: a rule line says fail: {', '.join(failed)}. Rewrite the text and mark the line pass. "
              "Then push a new commit: the merge waits for a green run on the latest commit.")
        return 1
    print(f"PASS rule-lines: {len(found)} rule line(s), all pass")
    return 0


def ticket(event_file):
    with open(event_file, encoding="utf-8") as f:
        body = (json.load(f).get("pull_request") or {}).get("body") or ""
    m = re.search(r"^\s*Ticket:\s*([a-z0-9][a-z0-9-]*)\s*$", body, re.M)
    if not m:
        output(slug="", missing="true")
    elif m.group(1) == "none":
        output(slug="", missing="false")
    else:
        output(slug=m.group(1), missing="false")
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 4 and a[0] == "files":
        sys.exit(files(a[1], a[2], a[3]))
    if len(a) == 3 and a[0] == "rules":
        sys.exit(rules(a[1], a[2]))
    if len(a) == 2 and a[0] == "ticket":
        sys.exit(ticket(a[1]))
    print(__doc__.strip())
    sys.exit(2)
