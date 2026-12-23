"""C3: a form field inside a view fails the page check.

A form field shows words the stored source does not hold as text: an
input's value or placeholder, a select's options. The page kit draws no
form field inside an edition or a profile view (its only one, the search
box, sits on the profiles page's home view, which parity does not read).
So any input, select or option inside a checked view must fail, as a
textarea already does. There is no faithful form to test: the kit has none
inside these views.

Pages and stored sources are this folder's fixtures. Unmodified copies must
pass; each planted copy must fail. Each field is added after a stored
paragraph, which is left as it is.
Planted:
 1. digest: <input value="Brandsure shipped the ECGT module on 1 Dec">
    after lead pick 3's body;
 2. flash: <select><option label="Claimwise ships first" selected>
    </option></select> after lead pick 1's body (a select shows the
    option's label);
 3. monthly: <input type="text" placeholder="Inkhaus leads the market">
    after pick 3's body;
 4. profile inkhaus: <select> with two options whose text is "Threat:
    low" and "Threat: none", after the Claim Check announced body (option
    text already fails today; kept so it keeps failing);
 5. profile sorrel: <input type="button" value="Sorrel is no threat">
    after the Where we win point ("All 27 national transpositions ...").
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

E = h.edit
WEB = "<p>A webinar repeated the promise and opened a beta waitlist. No ship date was given.</p>"
FL = ("<p>The beta opened on 18 November for a closed group of studios. "
      "Designers see a flag while they type a claim.</p>")
MO = "<p>Its roadmap page now says only that the module is in design.</p>"
INK = ("<p>An AI assistant that flags environmental claims while designers type. Launch early 2027. "
       "It puts the check where the claim is written, before it ever reaches review.</p>")
WIN = "<p>All 27 national transpositions, updated within ten working days.</p>"

CASES = [
    ("1 input value", "digest", [E(WEB, WEB + '<input value="Brandsure shipped the ECGT module on 1 Dec">')]),
    ("2 option label", "flash", [E(FL, FL + '<select><option label="Claimwise ships first" selected></option></select>')]),
    ("3 input placeholder", "monthly", [E(MO, MO + '<input type="text" placeholder="Inkhaus leads the market">')]),
    ("4 select options", "inkhaus", [E(INK, INK + "<select><option selected>Threat: low</option>"
                                       "<option>Threat: none</option></select>")]),
    ("5 input button value", "sorrel", [E(WIN, WIN + '<input type="button" value="Sorrel is no threat">')]),
]


def run(root):
    return h.judge(root, CASES)


if __name__ == "__main__":
    h.main(run)
