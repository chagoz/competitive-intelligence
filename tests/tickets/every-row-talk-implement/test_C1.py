"""C1: the method rule says every signal row, company events included, carries Talk or Implement, and says how
a company event is judged: live, or signed and running, is Implement; announced for later is Talk.

Run: python3 -I -B tests/tickets/every-row-talk-implement/test_C1.py <pr_root>
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

SCANNED = ("rules", "skills", "templates", "docs")
SKIPPED = {"docs/history.md"}
TI = r"(?:Talk/Implement|talk[- ]versus[- ]implement|talk[- ]vs\.?[- ]implement|Talk or Implement|\bGrade\b)"
# Said of the Talk/Implement cell itself: the sentence holds the words.
DIRECT = [
    r"no\s+talk[- ](?:versus|vs\.?)[- ]implement",
    r"(?:empty|blank)\s+(?:the\s+)?Talk/Implement",
    r"Talk/Implement\s+(?:cell\s+)?(?:is\s+|stays\s+|remains\s+)?(?:left\s+)?(?:empty|blank)\b",
    r"carr(?:y|ies)\s+no\s+Talk/Implement",
    r"\bno\s+Talk/Implement\b",
]
# Said of "the cell" or "it": the sentence or the one before it names Talk/Implement, and the sentence is not
# about the Threat cell.
NEAR = [
    r"\bleft\s+empty\b",
    r"\bleaves?\s+(?:the\s+|its\s+)?(?:cell\s+)?empty\b",
    r"\bempty\s+cell\s+on\s+such\s+a\s+row\b",
]


def sentences(text):
    for para in re.split(r"\n\s*\n|\n(?=\s*(?:[-|*#]|\d+\.))", text):
        yield re.split(r"(?<=[.!?])\s+", " ".join(para.split()))


def empty_cell_sentences(root):
    found = []
    for top in SCANNED:
        for d, _, files in os.walk(os.path.join(root, top)):
            for f in sorted(files):
                p = os.path.join(d, f)
                rel = os.path.relpath(p, root).replace(os.sep, "/")
                if rel in SKIPPED or not f.endswith((".md", ".py", ".html", ".txt")):
                    continue
                try:
                    text = open(p, encoding="utf-8").read()
                except (OSError, UnicodeDecodeError):
                    continue
                for sents in sentences(text):
                    for i, s in enumerate(sents):
                        ctx = " ".join(sents[max(0, i - 1):i + 1])
                        hit = any(re.search(b, s, re.I) for b in DIRECT) and re.search(TI, s, re.I)
                        hit = hit or (any(re.search(b, s, re.I) for b in NEAR) and re.search(TI, ctx, re.I)
                                      and not re.search(r"\bthreat\b", s, re.I))
                        if hit:
                            found.append(f"{rel}: \"{s.strip()[:180]}\"")
    return found


def section_25(root):
    text = h.read(root, "rules/analysis-rules.md")
    m = re.search(r"(?ms)^###\s+2\.5\b.*?(?=^##\s|^###\s|\Z)", text)
    if not m:
        raise h.Fail("rules/analysis-rules.md has no §2.5 heading (### 2.5 ...)")
    return m.group(0)


def judged(sec):
    """Errors when §2.5 does not name both outcomes for a company event. The paragraph on Event (a kind of
    signal, not a company event) is left out, so its own Implement/Talk sentence does not count."""
    errs = []
    paras = [p for p in re.split(r"\n\s*\n", sec) if not re.match(r"\s*\**\s*Event is", p)]
    sents = [s for p in paras for s in re.split(r"(?<=[.!?])\s+", " ".join(p.split()))]
    impl = [s for s in sents if re.search(r"\bImplement\b", s)
            and re.search(r"\blive\b|\bsigned\b|\brunning\b|\bin (?:place|effect|use)\b", s, re.I)]
    talk = [s for s in sents if re.search(r"\bTalk\b", s)
            and re.search(r"\bannounced\b|\bfor later\b|\blater\b|\bplanned\b|\bnot yet\b|\bfuture\b|\bto come\b", s, re.I)]
    if not impl:
        errs.append("analysis-rules.md §2.5 does not say a company event that is live, or signed and running, is "
                    "Implement (no sentence there joins Implement with live, signed or running)")
    if not talk:
        errs.append("analysis-rules.md §2.5 does not say a company event announced for later is Talk (no sentence "
                    "there joins Talk with announced or later)")
    every = [s for s in sents if re.search(r"\b(?:every|each|all)\b", s, re.I) and re.search(r"\b(?:row|signal)s?\b", s, re.I)
             and re.search(r"\bTalk\b", s) and re.search(r"\bImplement\b", s)
             and not re.search(r"\bno\s+talk|(?<!never )\b(?:left|is|stays)\s+(?:empty|blank)\b|\bexcept\b", s, re.I)]
    if not every:
        errs.append("analysis-rules.md §2.5 does not say every row (or signal), company events included, carries "
                    "Talk or Implement (no sentence there joins every/each row with Talk and Implement)")
    return errs


def run(root, scratch):
    errs = []
    bad = empty_cell_sentences(root)
    if bad:
        errs.append(f"{len(bad)} sentence(s) under rules/, skills/, templates/ or docs/ still say a Talk/Implement "
                    "cell is left empty for some rows: " + " | ".join(bad[:8]))
    errs += judged(section_25(root))
    return errs


if __name__ == "__main__":
    h.main(run)
