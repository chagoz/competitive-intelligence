"""C2: a check fails a message that repeats the same reason on two lines.

Run as `python3 -I -B scripts/check-messages.py <capture>` from <pr_root>
(exit 1 with a FAIL line naming M3 is a fail; exit 0 with a PASS line is a
pass). Captures are written to a temp folder outside <pr_root>. Two failure
lines share a reason when they open with the same label and their reasons
are the same words, case and punctuation aside (reason: the text between
"<Label>, " and the colon in the grouped form, or what follows the first
", " in the single form "<Label>: <source>, <reason>.").
Asserts:
 1. Each fail capture exits 1 and prints a FAIL line naming M3:
    a. two single-form lines with the same reason, in the status block;
    b. a grouped line and a single-form line with the same reason;
    c. two single-form lines whose reasons differ only in case and the
       final period, right under a bold result line.
 2. Each pass capture exits 0 and prints PASS:
    a. one grouped line naming two sources, and one single-form line with
       another reason;
    b. the same grouped line alone, under a bold result line.
    The options in these captures carry no mark: no option is marked (the
    owner's decision in setup-asks-only, 2.36.0), so a mark would fail the
    capture for M10 rather than for the reason this test checks.
 3. The check's self-test holds a fail case for it: a folder under
    tests/checks/check-messages/fail/ whose expect.txt names M3.
Exit 0 pass, 1 fail.
"""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

FAILS = {
    "two single-form lines with the same reason": """## Message 1

Read: 6 competitors; topics: AI, Regulation.
Not read: Sorrel newsroom, the site blocks automated reading.
Not read: Brandsure blog, the site blocks automated reading.
Quality: Thin: 4 signals found, 2 sources not read.
""",
    "a grouped line and a single-form line with the same reason": """## Message 1

Read: 6 competitors; topics: AI, Regulation.
Not read, the site blocks automated reading: Sorrel newsroom, Brandsure blog.
Not read: Inkhaus pricing page, the site blocks automated reading.
Quality: Thin: 4 signals found, 3 sources not read.
""",
    "two single-form lines whose reasons differ only in case and period": """## Message 1

**Sorrel's profile is ready to save.**
Not read: Sorrel newsroom, the page no longer exists.
Not read: Sorrel careers page, The page no longer exists

- **A.** Save it
- **B.** Correct something

*No answer: nothing is saved.*
""",
}

PASSES = {
    "a grouped line and a line with another reason": """## Message 1

Read: 6 competitors; topics: AI, Regulation.
Not read, the site blocks automated reading: Sorrel newsroom, Brandsure blog.
Not read: Inkhaus pricing page, the page no longer exists.
Quality: Thin: 4 signals found, 3 sources not read.
""",
    "a grouped line alone": """## Message 1

**Sorrel's profile is ready to save.**
Not read, the page no longer exists: Sorrel newsroom, Sorrel careers page.

- **A.** Save it
- **B.** Correct something

*No answer: nothing is saved.*
""",
}


def run(root):
    errors = []
    with h.Scratch() as s:
        for i, (name, text) in enumerate(FAILS.items()):
            code, out = h.check_messages(root, s.write(f"fail{i}.md", text))
            named = any("FAIL" in l and re.search(r"\bM3\b", l) for l in (out or "").splitlines())
            if code != 1 or not named:
                errors.append(f"check-messages does not fail a capture with {name} "
                              f"(exit {code}, M3 FAIL line {'present' if named else 'missing'}):\n" + h.short(out, 300))
        for i, (name, text) in enumerate(PASSES.items()):
            code, out = h.check_messages(root, s.write(f"pass{i}.md", text))
            if code != 0 or not re.search(r"(?m)^PASS\b", out or ""):
                errors.append(f"check-messages does not pass a capture with {name} (exit {code}):\n" + h.short(out, 300))
    cases = glob.glob(h.path(root, h.SELFTEST + "/fail/*/expect.txt"))
    if not any(re.search(r"\bM3\b", open(c, encoding="utf-8").read()) for c in cases):
        errors.append(f"{h.SELFTEST}/fail/ holds no case whose expect.txt names M3")
    return errors


if __name__ == "__main__":
    h.main(run)
