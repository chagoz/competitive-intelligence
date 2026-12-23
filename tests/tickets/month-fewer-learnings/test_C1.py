"""C1: the monthly review's lead heading follows the count of confirmed
learnings, and nothing demands exactly three any more.

Reads <pr_root>/templates/monthly-review-template.md (marks and case ignored):
- the template names the three lead headings, "One thing to remember",
  "Two things to remember" and "🎯 The three things" (the three-learning
  case as today; the emoji is required so the Section 2 title "the three
  things" alone does not count), and Section 2 (from "## Section 2" to the next "## ") names the
  one- and two-learning headings;
- the template no longer says "exactly three" or "not two" (today Section 2
  says "Exactly three ... Not two, not four." and the pre-flight "Section 2
  is exactly three items");
- Section 2 says the section is never padded to three (a word starting
  "pad", or "fill"/"invent"/"stretch", in Section 2).
Reads <pr_root>/skills/monthly-reality-check/SKILL.md (marks and case
ignored):
- no "exactly three learnings" anywhere;
- the paragraph that says when the gate closes (the one holding "the gate
  closes on", not any other "gate closes") lets the set be fewer than three:
  it holds "[n]", "fewer", "three or fewer", "one, two or three", "one to
  three", "up to three" or "however many";
- the no-bare-three rule holds in three places: that paragraph; the gate
  block, from that paragraph up to the paragraph starting "**Ask at most one
  question" (today "Restate the full three ... the third named as open" and
  "restate the resulting three"); and Phase 2's "### Step 1" heading with
  its first paragraph (today "restate the confirmed three"). The rule: none
  of "never fewer", "not fewer", "at least three", "always three" appears,
  and once the allowed phrases are taken out ("three or fewer", "fewer than
  three", "up to three", "at most three", "no more than three", "one to
  three", "1 to 3", "one, two or three", "however many"), no bare "three"
  or "3" is left.
Runs <pr_root>/skills/monthly-reality-check/monthly_check.py <page> (no
flags) on fixture pages copied to a temp folder:
- one-clean.md (One thing to remember, one learning in full): passes;
- three-clean.md (The three things, three numbered items, three key
  learning sections): passes;
- three-example.md (a copy of main's docs/examples/groundline-monthly-review.md,
  The three things over three numbered items): passes;
- three-titled-two-items.md (The three things over two numbered items and
  two key learning sections): fails, the heading does not follow the count;
- one-titled-two-items.md (One thing to remember over two numbered items and
  two key learning sections): fails, the heading does not follow the count.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

COUNT = re.compile(r"\[n\]|\bfewer\b|three or fewer|one,? two,? or three|one to three|1 to 3|up to three|however many")
ALLOWED = re.compile(r"three or fewer|fewer than three|up to three|at most three|no more than three"
                     r"|one to three|1 to 3|one,? two,? (?:or|and) three|however many")
BANNED = re.compile(r"never fewer|not fewer|at least three|always three")
BARE = re.compile(r"\bthree\b|\b3\b")


def bare_three(text):
    """The words that still demand three in normalised text, or None."""
    m = BANNED.search(text)
    if m:
        return m.group(0)
    m = BARE.search(ALLOWED.sub(" ", text))
    if m:
        a = max(0, m.start() - 50)
        return "..." + ALLOWED.sub(" ", text)[a:m.end() + 30] + "..."
    return None


def raw_paragraphs(text):
    return [p for p in re.split(r"\n\s*\n", text) if p.strip()]


def phase2_step1(skill):
    """Phase 2's '### Step 1' heading and its first paragraph, normalised."""
    lines = skill.splitlines()
    p2 = next((k for k, l in enumerate(lines) if re.match(r"^## Phase 2\b", l)), None)
    if p2 is None:
        return None
    st = next((k for k in range(p2 + 1, len(lines)) if re.match(r"^### Step 1\b", lines[k])), None)
    if st is None:
        return None
    rest = raw_paragraphs("\n".join(lines[st + 1:]))
    return h.norm(lines[st] + "\n" + (rest[0] if rest else ""))


def run(root):
    errors = []
    tpl = h.norm(h.read(root, h.TEMPLATE))
    s2 = h.norm(h.section_2(root))
    for head in ["one thing to remember", "two things to remember", "🎯 the three things"]:
        if head not in tpl:
            errors.append(f"{h.TEMPLATE}: does not name the lead heading '{head}'")
    for head in ["one thing to remember", "two things to remember"]:
        if head not in s2:
            errors.append(f"{h.TEMPLATE}: Section 2 does not name the heading '{head}'")
    for bad in [r"\bexactly three\b", r"\bnot two\b"]:
        m = re.search(bad, tpl)
        if m:
            errors.append(f"{h.TEMPLATE}: still demands three ('{m.group(0)}')")
    if not re.search(r"\bpad|\bfill|\binvent|\bstretch", s2):
        errors.append(f"{h.TEMPLATE}: Section 2 does not say the section is never padded to three")

    skill = h.read(root, h.SKILL)
    if re.search(r"exactly three learnings", h.norm(skill)):
        errors.append(f"{h.SKILL}: still says 'exactly three learnings'")
    paras = raw_paragraphs(skill)
    gi = next((k for k, p in enumerate(paras) if "the gate closes on" in h.norm(p)), None)
    if gi is None:
        errors.append(f"{h.SKILL}: no paragraph says when the gate closes ('the gate closes on')")
    else:
        gate = h.norm(paras[gi])
        if not COUNT.search(gate):
            errors.append(f"{h.SKILL}: the paragraph that closes the gate does not let a thin month close it with fewer than three learnings")
        bad = bare_three(gate)
        if bad:
            errors.append(f"{h.SKILL}: the paragraph that closes the gate still demands three ({bad!r})")
        end = next((k for k in range(gi + 1, len(paras))
                    if paras[k].lstrip().startswith("**Ask at most one question")), None)
        if end is None:
            errors.append(f"{h.SKILL}: no paragraph starting '**Ask at most one question' after the gate paragraph, so the gate block cannot be read")
        else:
            bad = bare_three(h.norm("\n\n".join(paras[gi + 1:end])))
            if bad:
                errors.append(f"{h.SKILL}: the gate protocol still demands three ({bad!r})")
    step1 = phase2_step1(skill)
    if step1 is None:
        errors.append(f"{h.SKILL}: no '### Step 1' under '## Phase 2'")
    else:
        bad = bare_three(step1)
        if bad:
            errors.append(f"{h.SKILL}: Phase 2 Step 1 still restates three ({bad!r})")

    errors += h.expect(root, "one-clean.md", True, "one learning under One thing to remember")
    errors += h.expect(root, "three-clean.md", True, "three learnings under The three things, as today")
    errors += h.expect(root, "three-example.md", True, "main's Groundline example, The three things over three items")
    errors += h.expect(root, "three-titled-two-items.md", False, "The three things over two items")
    errors += h.expect(root, "one-titled-two-items.md", False, "One thing to remember over two items")
    return errors


if __name__ == "__main__":
    h.main(run)
