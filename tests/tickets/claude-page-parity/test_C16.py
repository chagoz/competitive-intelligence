"""C16: on a competitor profile still in the old store form, drawn on a Claude
page, the parity check still fails a page that drops, changes or adds reader
text, drops or changes a table row, changes an old verdict, or changes a date.

Fixtures: the C15 pair (fixtures/old-form-profile-claimwise.md and
fixtures/old-form-profile-page.html, view claimwise), read from the test
folder's own copy, not <pr_root>'s. See test_C15.py for what they hold.

Checks, each a parity run from <pr_root> on copies in a temp folder outside
<pr_root>:
 1. the fixture pair passes parity --view claimwise.
Then, the stored profile unchanged, each planted change to a copy of the page
(one exact edit of the page's markup) must make parity fail:
 2. a sentence dropped: "A buyer with five markets signs off five times."
    from the first Reality check gap;
 3. a sentence changed: "packaging agencies" to "print agencies" in the
    second Latest moves point;
 4. a sentence added: "A pricing change is expected in January." after
    "Every release since June added markets, not features." in Bets reading;
 5. a table row dropped: "Two job posts for legal content editors in
    Germany" from the What they actually do table;
 6. a table row changed: "Each market has its own rule page" to "Each market
    shares one rule page" in the What they claim table;
 7. an old verdict's mark changed: "Verdict: 🔧 Implement, and it is a
    different moment from ours." to "Verdict: 🗣️ Talk, ...";
 8. an old verdict's words changed: "Implement on the rules" to "Implement
    on the markets";
 9. a date changed: the Latest moves point dated "October 5, 2026." dated
    "October 6, 2026.";
10. a date changed inside a sentence: "since September 10, 2026." to "since
    September 12, 2026." in the second Reality check gap;
11. a sentence changed in a callout: "We cover four." to "We cover six." in
    Do not fight here;
12. a sentence changed in the positioning quote block: "from legal review to
    market coverage" to "from legal review to pricing".
The baseline is run first; the planted cases are run either way and reported.
Exit 0 pass, 1 fail.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import harness as h  # noqa: E402

VIEW = "claimwise"
SOURCE = os.path.join(HERE, "fixtures", "old-form-profile-claimwise.md")
PAGE = os.path.join(HERE, "fixtures", "old-form-profile-page.html")

ROW = ('<tr><td>Two job posts for legal content editors in Germany</td><td>Careers page, September 10, 2026</td>'
       '<td>Independent 🟠 Reported</td><td>Fits the market push</td></tr>\n')
CASES = [
    ("a sentence dropped from the first Reality check gap",
     " A buyer with five markets signs off five times.</p>", "</p>"),
    ("'packaging agencies' changed to 'print agencies' in the second Latest moves point",
     "partner programme for packaging agencies, with no named partner yet.",
     "partner programme for print agencies, with no named partner yet."),
    ("a sentence added to Bets reading",
     "Every release since June added markets, not features.</p>",
     "Every release since June added markets, not features. A pricing change is expected in January.</p>"),
    ("the table row 'Two job posts for legal content editors in Germany' dropped", ROW, ""),
    ("a What they claim table cell changed",
     "<td>🔧 Implement. Each market has its own rule page</td>",
     "<td>🔧 Implement. Each market shares one rule page</td>"),
    ("an old verdict's mark changed from Implement to Talk",
     "<strong>Verdict: 🔧 Implement, and it is a different moment from ours.</strong>",
     "<strong>Verdict: 🗣️ Talk, and it is a different moment from ours.</strong>"),
    ("an old verdict's words changed",
     "<strong>Verdict: 🔧 Implement on the rules,", "<strong>Verdict: 🔧 Implement on the markets,"),
    ("a Latest moves point's date changed",
     "<p><strong>October 5, 2026.</strong> They published", "<p><strong>October 6, 2026.</strong> They published"),
    ("a date inside a Reality check sentence changed",
     "while it is written, since September 10, 2026.</p>", "while it is written, since September 12, 2026.</p>"),
    ("a sentence changed in Do not fight here", "We cover four.</p>", "We cover six.</p>"),
    ("the positioning quote block's words changed",
     "from legal review to market coverage.</p></blockquote>", "from legal review to pricing.</p></blockquote>"),
]


def fixture(p):
    try:
        with open(p, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise h.Fail(f"cannot read fixture {p}: {e}")


def run(root):
    errors = []
    src, page = fixture(SOURCE), fixture(PAGE)
    h.view(h.parse(page), VIEW, "fixtures/old-form-profile-page.html")
    with h.Scratch() as s:
        sp = s.write("p.md", src)
        ok, out = h.parity(root, sp, s.write("p.html", page), VIEW)
        if not ok:
            errors.append("case 1: the old-form profile fixture pair (C15) does not pass parity --view claimwise, "
                          "so a planted change proves nothing:\n" + h.short(out, 600))
        for i, (what, old, new) in enumerate(CASES, 2):
            if page.count(old) != 1:
                errors.append(f"case {i} ({what}): the text to change is not on the page exactly once")
                continue
            ok, out = h.parity(root, sp, s.write(f"p-{i}.html", page.replace(old, new)), VIEW)
            if ok:
                errors.append(f"case {i}: parity passes on the copy ({what}); it must fail")
    return errors


if __name__ == "__main__":
    h.main(run)
