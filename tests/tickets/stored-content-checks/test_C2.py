"""C2: scripts/check-data.py prints a TO FIX line for every new-form Reality
check item that lacks any of its parts: the question ending with "?" (title),
what we found (the body), the Verdict, Origin, Certainty, Sources, Read and
Dated. Such a fault never makes the store misshaped: exit 0, no MISSHAPED,
MISSING or STOP line.

A new-form item is a level 3 heading followed by at least one part line
`- [Part]: value` (a part the template's item table names). An item with no
part line (fixture: "Does the vault keep claim history?") is an old item and
is never failed.

Fixture fixtures/data/new-profile.md holds one complete Reality check item and
one old item: it exits 0 with no TO FIX line. Planted: eight items added to
its Reality check section, each complete but for one part. Together they exit
0 with no MISSHAPED, MISSING or STOP line, and for each a TO FIX line holds
the profile's name (sorrel), the item's title (its first 30 characters) and
the missing part's name: "?" or "question" for the title, "body" or "found"
for what we found, else Verdict, Origin, Certainty, Sources, Read or Dated.
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

# Correction 2026-12-20 (ticket every-row-talk-implement): every Signal history row carries Talk or Implement,
# corporate events included. The fixture's new Acquisition row 2026-12-02 (Read and Title filled) has an empty
# Talk/Implement cell, which is now a TO FIX fault, so the clean profile grades it Implement here. The fixture
# file stays as it is, so the other tests of this folder stay byte-identical to main.
ACQ_BARE = "| 2026-12-02 | Acquisition | They bought a small label-checking team | | |"
ACQ_GRADED = "| 2026-12-02 | Acquisition | They bought a small label-checking team | 🔧 Implement | |"


def clean_profile():
    """fixtures/data/new-profile.md with its Acquisition row graded Implement (Threat still empty)."""
    return h.replace_once(h.fixture("new-profile.md"), ACQ_BARE, ACQ_GRADED)

BODY = "Their help centre answers it for one buyer only."
PARTS = [
    ("Read", "2026-12-12"),
    ("Dated", "2026-11-20"),
    ("Origin", "Self-declared"),
    ("Certainty", "Confirmed"),
    ("Sources", "[Sorrel help centre](https://sorrel.example/help)"),
    ("Verdict", "Talk, the gap stays open for agencies"),
]
# (title, what is left out, words of which one must be on the reported line)
CASES = [
    ("Do vault exports keep their sources", "question", ["?", "question"]),
    ("Do agencies see the brand's rules?", "body", ["body", "found"]),
    ("Does the portal check national rules?", "Verdict", ["Verdict"]),
    ("Can suppliers upload their own proof?", "Origin", ["Origin"]),
    ("Is the vault priced per brand?", "Certainty", ["Certainty"]),
    ("Do reviewers get an audit trail?", "Sources", ["Sources"]),
    ("Are claim checks run before print?", "Read", ["Read"]),
    ("Does the vault flag expired proof?", "Dated", ["Dated"]),
]


def item(title, drop):
    lines = [f"### {title}"]
    if drop != "body":
        lines.append(BODY)
    lines.append("")
    lines += [f"- {k}: {v}" for k, v in PARTS if k != drop]
    return "\n".join(lines) + "\n"


def run(root, scratch):
    errors = []
    clean = clean_profile()
    code, out = h.check_data(root, h.data_folder(scratch, {"profiles/sorrel.md": clean}))
    if code != 0 or h.to_fix_lines(out):
        errors.append(f"check-data.py on a profile with one complete Reality check item and one old item exits {code}; "
                      "it must exit 0 and print no TO FIX line:\n" + h.short(out))
    planted = clean
    for title, drop, _ in CASES:
        planted = h.add_reality_item(planted, item(title, drop))
    code, out = h.check_data(root, h.data_folder(scratch, {"profiles/sorrel.md": planted}))
    errors += h.not_misshaped(out, code, "Reality check items each lacking one part")
    lines = [l for l in h.to_fix_lines(out) if "sorrel" in l.lower()]
    for title, drop, words in CASES:
        if not any(title[:30].lower() in l.lower() and any(w.lower() in l.lower() for w in words) for l in lines):
            errors.append(f"no TO FIX line reports the Reality check item '{title}' of sorrel for its missing {drop} "
                          f"(a TO FIX line holding sorrel, the title and one of {words})")
    if errors and code is not None:
        errors.append("check-data.py printed:\n" + h.short(out, 900))
    return errors


if __name__ == "__main__":
    h.main(run)
