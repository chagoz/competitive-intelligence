"""C3: the Working record is written in plain words: no For/Against labels and
no method-only words.

The list (harness.METHOD, matched on text with marks and case ignored, kept
small and tolerant): "For:", "Against:", "topic pass" (also "topic-pass"),
"identity look-back"
(also "lookback" and "look back"), "standing evidence".

Runs <pr_root>/skills/monthly-reality-check/monthly_check.py <page> (no
flags) on pages copied to a temp folder:
- wr-three-clean.md (new shape, plain words; its prose uses "for" and
  "against" as ordinary words): passes;
- wr-today.md (today's shape, with For:/Against: and method words): fails;
- wr-three-clean.md with one item's plain line rewritten to hold one listed
  word, once per word ("For: ... Against: ...", "Against:" alone, "topic
  pass", "topic-pass", "**Against**:" with the colon outside the bold,
  "identity look-back", "identity lookback", "standing evidence"), every
  other part unchanged: each fails;
- wr-three-clean.md with one item's bold title line holding "topic pass":
  fails.
Reads <pr_root>/templates/monthly-review-template.md, Section 7 (from
"## Section 7" to the next "## "): no instruction produces those words (it
holds none of "for and against", "For:", "Against:", "topic pass",
"identity look-back", "standing evidence"), and it says the record is in
plain words ("plain", "method word", "words to avoid" or "avoid list").
Reads <pr_root>/docs/examples/groundline-monthly-review.md and
docs/examples/groundline-monthly-page.html: their Working record holds none
of the listed words.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

EXAMPLE = "docs/examples/groundline-monthly-review.md"
PAGE = "docs/examples/groundline-monthly-page.html"
LINE = "Only the October announcement is on file. Nothing shows the store opened on 9 November."
TITLE = "**Inkhaus store of ready-made claims**\\\n"
VARIANTS = [
    ("For: and Against:", "For: a new way to sell claims. Against: only the October announcement is on file."),
    ("Against: alone", "Against: only the October announcement is on file, and nothing shows it opened."),
    ("topic pass", "Found in the topic pass. Only the October announcement is on file."),
    ("topic-pass", "Found in the topic-pass. Only the October announcement is on file."),
    ("**Against**: (colon outside the bold)", "**Against**: only the October announcement is on file, and nothing shows it opened."),
    ("identity look-back", "The identity look-back found nothing. Only the October announcement is on file."),
    ("identity lookback", "The identity lookback found nothing. Only the October announcement is on file."),
    ("standing evidence", "Kept as standing evidence on the profile. Only the October announcement is on file."),
]
TEMPLATE_BANNED = [r"for and against", r"\bfor:", r"\bagainst:", r"topic[- ]pass", r"identity look-?\s?back", r"standing evidence"]
PLAIN = re.compile(r"\bplain\b|method[- ](?:only )?words?|words to avoid|avoid list")


def method_words(text):
    t = h.norm(text)
    return [m.group(0) for pat in h.METHOD for m in [re.search(pat, t)] if m]


def run(root):
    errors = []
    errors += h.expect(root, "wr-three-clean.md", True, "plain words, 'for' and 'against' only as ordinary words")
    errors += h.expect(root, "wr-today.md", False, "For:/Against: and method words")
    for label, line in VARIANTS:
        text = h.variant("wr-three-clean.md", LINE, line)
        errors += h.expect(root, f"wr-three-clean.md with '{label}'", False, "a method-only word in the Working record", text)
    text = h.variant("wr-three-clean.md", TITLE, "**Inkhaus store of ready-made claims, found in the topic pass**\\\n")
    errors += h.expect(root, "wr-three-clean.md with 'topic pass' in a title line", False, "a method-only word in an item's bold title", text)

    s7 = h.norm(h.section_7(root))
    for pat in TEMPLATE_BANNED:
        m = re.search(pat, s7)
        if m:
            errors.append(f"{h.TEMPLATE}: Section 7 still asks for method wording ('{m.group(0)}')")
    if not PLAIN.search(s7):
        errors.append(f"{h.TEMPLATE}: Section 7 does not say the Working record is written in plain words")

    wr = h.working_record(h.read(root, EXAMPLE))
    if not wr:
        errors.append(f"{EXAMPLE}: no Working record found")
    bad = method_words(wr)
    if bad:
        errors.append(f"{EXAMPLE}: the Working record holds method words: {', '.join(bad)}")

    html = h.read(root, PAGE)
    m = re.search(r'(?s)id="working-record".*?</details>', html)
    if not m:
        errors.append(f"{PAGE}: no Working record (id=\"working-record\" ... </details>) found")
    else:
        bad = method_words(re.sub(r"<[^>]+>", " ", m.group(0)))
        if bad:
            errors.append(f"{PAGE}: the Working record holds method words: {', '.join(bad)}")
    return errors


if __name__ == "__main__":
    h.main(run)
