"""C5: CONTRIBUTING.md shows headlines to copy and headlines not to copy,
and the check agrees with each.

In CONTRIBUTING.md, a `## ` section whose text holds "CHANGELOG" and
"headline" (the section about the CHANGELOG entry) holds a line starting
`Headlines to copy:` and a line starting `Headlines not to copy:`. Each is
followed by its items: lines starting `- ` (blank lines right after the
label line are skipped; an indented line goes on with the item before it),
ending at the first blank line or other line. An item's headline is its
text with surrounding quotes (" “ ” '), backticks or ** removed.
- Each list has at least three items.
- The "not to copy" list includes "More of the page your team reads is now
  checked against your digest." (compared without case, spacing or end
  period, curly apostrophes read as straight).
- Each "to copy" headline, planted as a 99.0.1 entry with nothing after it
  as the newest line of a fresh copy's CHANGELOG.md, gives `--changelog
  <copy>` exit 0 and no FAIL line.
- Each "not to copy" headline, planted the same way, gives exit 1 and a
  FAIL line naming CHANGELOG.md and the planted line.
Exit 0 pass, 1 fail.
"""
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

TO_COPY = "Headlines to copy:"
NOT_TO_COPY = "Headlines not to copy:"
REAL = "More of the page your team reads is now checked against your digest."


def sections(text):
    out, cur = [], None
    for line in text.split("\n"):
        if line.startswith("## "):
            cur = [line]
            out.append(cur)
        elif cur is not None:
            cur.append(line)
    return out


def items(lines, label):
    idx = next((i for i, l in enumerate(lines) if l.lstrip().replace("*", "").startswith(label)), None)
    if idx is None:
        return None
    i = idx + 1
    while i < len(lines) and not lines[i].strip():
        i += 1
    found = []
    while i < len(lines) and lines[i].strip():
        l = lines[i]
        if l.lstrip().startswith("- "):
            found.append(l.lstrip()[2:].strip())
        elif l.startswith((" ", "\t")) and found:
            found[-1] += " " + l.strip()
        else:
            break
        i += 1
    return [headline(x) for x in found]


def headline(item):
    s = item.strip()
    while True:
        t = re.sub(r'^(\*\*|["“”\'`])(.*)\1$', r"\2", s).strip()
        t = re.sub(r'^“(.*)”$', r"\1", t).strip()
        if t == s:
            return s
        s = t


def norm(s):
    return re.sub(r"\s+", " ", s.replace("’", "'")).strip().rstrip(".").lower()


def test(root):
    errors = []
    secs = [s for s in sections(h.read(root, h.CONTRIBUTING))
            if "CHANGELOG" in "\n".join(s) and re.search(r"headline", "\n".join(s), re.I)]
    good = bad = None
    for s in secs:
        g, b = items(s, TO_COPY), items(s, NOT_TO_COPY)
        if g is not None and b is not None:
            good, bad = g, b
            break
    if good is None:
        return [f"{h.CONTRIBUTING}: no '## ' section about the CHANGELOG entry (holding 'CHANGELOG' and "
                f"'headline') has both a line starting '{TO_COPY}' and one starting '{NOT_TO_COPY}'"]
    if len(good) < 3:
        errors.append(f"'{TO_COPY}' has {len(good)} '- ' item(s), at least 3: {good}")
    if len(bad) < 3:
        errors.append(f"'{NOT_TO_COPY}' has {len(bad)} '- ' item(s), at least 3: {bad}")
    if norm(REAL) not in {norm(b) for b in bad}:
        errors.append(f"'{NOT_TO_COPY}' does not include {REAL!r}: {bad}")
    work = h.workdir()
    copies = h.Copies(root, work)
    try:
        for g in good:
            code, out, _ = h.check_entry(copies, "99.0.1", g)
            h.expect_pass(errors, f"headline to copy {g!r} as 99.0.1", code, out)
        for b in bad:
            code, out, n = h.check_entry(copies, "99.0.1", b)
            if code != 1 or not [l for l in h.fail_lines(out) if h.CHANGELOG in l and h.has_num(l, n)]:
                errors.append(f"headline not to copy {b!r} as 99.0.1: expected exit 1 and a FAIL line naming "
                              f"{h.CHANGELOG} and line {n}; got exit {code}:\n" + h.tail(out))
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return errors


if __name__ == "__main__":
    h.main(test)
