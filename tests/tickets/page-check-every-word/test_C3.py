"""C3: stored text that is hidden or commented out on the page fails the
page check.

Hidden means a reader cannot see it on the open view: an element carrying
the hidden attribute, an element styled display:none (with or without a
space after the colon), or text inside an HTML comment. The view element
itself carries hidden until the page script opens it, so the view's own
attribute (and that of its parent views) does not count. A collapsed
<details> is not hidden: a reader opens it. Each planted stored sentence
has only one visible copy on the view, so hiding it leaves no other copy a
reader could read.

Pages and stored sources are this folder's fixtures. Unmodified copies must
pass; each planted copy must fail.
Planted:
 digest week-2026-11-30:
  1. lead pick 3's body "A webinar repeated the promise ... No ship date was
     given." as <p hidden>;
  2. the same paragraph as <p style="display:none">;
  3. the same paragraph inside <!-- -->;
  4. the Sorrel pulse sentence "It mainly talked about entering the German
     market." wrapped in <span style="display: none">;
  5. the Regulation watch item (its article) given the hidden attribute;
  6. the Next week watch list section given the hidden attribute.
 flash: 7. lead pick 1's body "The beta opened on 18 November ..." inside
  <!-- -->.
 monthly month-2026-11: 8. pick 3's body "Its roadmap page now says only
  that the module is in design." as <p hidden>.
 profile inkhaus:
  9. the Claim Check announced body "An AI assistant that flags ..." as
     <p style="display:none">;
 10. the Open questions line inside <!-- -->;
 11. the Where we win point "We keep the evidence with each claim; ..."
     as <p hidden>.
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

E = h.edit
WEB = "A webinar repeated the promise and opened a beta waitlist. No ship date was given."
GER = "It mainly talked about entering the German market."
BTN = '<button class="cp" aria-label="Copy"><svg><use href="#i-copy"/></svg></button>'
FL = "The beta opened on 18 November for a closed group of studios. Designers see a flag while they type a claim."
MO = "Its roadmap page now says only that the module is in design."
INK = ("An AI assistant that flags environmental claims while designers type. Launch early 2027. "
       "It puts the check where the claim is written, before it ever reaches review.")
OQ = "<li>When the beta opens, and whether a partner supplies the proof.</li>"
WIN = "<p>We keep the evidence with each claim; Claim Check has no evidence layer announced.</p>"

CASES = [
    ("1 hidden attribute", "digest", [E("<p>" + WEB + "</p>", "<p hidden>" + WEB + "</p>")]),
    ("2 display:none", "digest", [E("<p>" + WEB + "</p>", '<p style="display:none">' + WEB + "</p>")]),
    ("3 comment", "digest", [E("<p>" + WEB + "</p>", "<!--<p>" + WEB + "</p>-->")]),
    ("4 display: none span", "digest", [E(GER, '<span style="display: none">' + GER + "</span>")]),
    ("5 hidden item", "digest", [E('<article class="it">' + BTN + "<h4>ECGT drove the whole week</h4>",
                                   '<article class="it" hidden>' + BTN + "<h4>ECGT drove the whole week</h4>")]),
    ("6 hidden section", "digest", [E('<section class="sec" id="next-week-watch-list">',
                                      '<section class="sec" id="next-week-watch-list" hidden>')]),
    ("7 comment", "flash", [E("<p>" + FL + "</p>", "<!-- <p>" + FL + "</p> -->")]),
    ("8 hidden attribute", "monthly", [E("<p>" + MO + "</p>", "<p hidden>" + MO + "</p>")]),
    ("9 display:none", "inkhaus", [E("<p>" + INK + "</p>", '<p style="display:none">' + INK + "</p>")]),
    ("10 comment", "inkhaus", [E(OQ, "<!--" + OQ + "-->")]),
    ("11 hidden attribute", "inkhaus", [E(WIN, WIN.replace("<p>", "<p hidden>", 1))]),
]


def run(root):
    return h.judge(root, CASES)


if __name__ == "__main__":
    h.main(run)
