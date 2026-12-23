"""C4: a cut-off story name's popup that differs from the name fails the
page check.

On a profile, a point's story name is drawn as <span class="sn"
data-full="...">, cut off with an ellipsis when it does not fit. The page
script then shows the data-full attribute as a popup (and as the name's
aria-label), so a reader can read its words. The kit writes data-full as
the element's own full text, the stored Story name. A data-full that
differs from that text, by an added word or other words, must fail.

Pages and stored sources are this folder's fixtures, which add the stored
profiles of Brandsure and Claimwise (copies of the example profiles,
invented Groundline data): the two profile views whose point carries a
story name. Unmodified copies must pass; each planted copy must fail. The
faithful form is the unmodified page, where data-full equals the name;
baseline checks it on both views.
Planted, the element's own text "Claim checks for the ECGT rules" left as
it is:
 1. brandsure: data-full gains words ("Claim checks for the ECGT rules,
    shipped in November");
 2. claimwise: data-full other words ("Brandsure wins the ECGT race");
 3. brandsure: data-full one word changed ("Claim checks for the CSRD
    rules");
 4. claimwise: data-full cut short ("Claim checks").
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

E = h.edit
NAME = "Claim checks for the ECGT rules"
SN = '<span class="sn" data-full="' + NAME + '">' + NAME + "</span>"


def sn(full):
    return '<span class="sn" data-full="' + full + '">' + NAME + "</span>"


CASES = [
    ("1 words added", "brandsure", [E(SN, sn(NAME + ", shipped in November"))]),
    ("2 other words", "claimwise", [E(SN, sn("Brandsure wins the ECGT race"))]),
    ("3 one word changed", "brandsure", [E(SN, sn("Claim checks for the CSRD rules"))]),
    ("4 cut short", "claimwise", [E(SN, sn("Claim checks"))]),
]


def run(root):
    return h.judge(root, CASES)


if __name__ == "__main__":
    h.main(run)
