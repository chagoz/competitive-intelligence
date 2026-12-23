"""C2: words in the back link or a Copy button other than the kit's fail
the page check.

The back link (a.back, design-system F5) names the view's parent in the
kit's one wording: "All editions" on an edition, "Competitors" on a
profile, beside its arrow icon. A Copy button (button.cp) holds only its
icon: its name is the aria-label "Copy", and it shows no text. Any other
words in either show on the page and must fail.

Pages and stored sources are this folder's fixtures. Unmodified copies must
pass; each planted copy must fail; each faithful copy must pass.
Planted (must fail):
 1. digest: the back link "All editions" to "All editions, approved by
    Brandsure";
 2. flash: the back link to "Back to the Claimwise report";
 3. profile inkhaus: the back link "Competitors" to "Competitors we beat";
 4. digest: the first Copy button gains the text "Inkhaus ships first"
    after its icon;
 5. monthly: the first Copy button gains the text "Confirmed by two
    buyers" before its icon;
 6. profile sorrel: the first Copy button gains the text "Copy" after its
    icon (the button shows no text in the kit, so even its label as text
    is a word the kit does not show).
Faithful (must pass):
 7. flash: the back link's wording with spaces around it (" All editions ");
 8. profile inkhaus: the first Copy button with spaces around its icon.
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

E = h.edit
ARROW = '<svg class="ic flip"><use href="#i-arrow"/></svg>'
ED = ARROW + "All editions</a>"
CO = ARROW + "Competitors</a>"
ICON = '<svg><use href="#i-copy"/></svg>'
BTN = '<button class="cp" aria-label="Copy">' + ICON + "</button>"

CASES = [
    ("1 back link words added", "digest", [E(ED, ARROW + "All editions, approved by Brandsure</a>")]),
    ("2 back link other words", "flash", [E(ED, ARROW + "Back to the Claimwise report</a>")]),
    ("3 back link words added", "inkhaus", [E(CO, ARROW + "Competitors we beat</a>")]),
    ("4 Copy button text", "digest", [E(BTN, '<button class="cp" aria-label="Copy">' + ICON + "Inkhaus ships first</button>")]),
    ("5 Copy button text", "monthly", [E(BTN, '<button class="cp" aria-label="Copy">Confirmed by two buyers' + ICON + "</button>")]),
    ("6 Copy button label as text", "sorrel", [E(BTN, '<button class="cp" aria-label="Copy">' + ICON + "Copy</button>")]),
]
FAITHFUL = [
    ("7 back link with spaces", "flash", [E(ED, ARROW + " All editions </a>")]),
    ("8 Copy button with spaces", "inkhaus", [E(BTN, '<button class="cp" aria-label="Copy"> ' + ICON + " </button>")]),
]


def run(root):
    return h.judge(root, CASES) + h.judge_faithful(root, FAITHFUL)


if __name__ == "__main__":
    h.main(run)
