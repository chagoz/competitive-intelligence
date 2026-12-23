"""C2: a change to the title, date line, covers line, key or rail fails the
page check.

The header and the rail are page chrome: the stored source does not hold
them word for word. "Fails" here means parity exits non-zero (no PASS line)
when the planted chrome says something other than what the run stored,
while every content section is left as it was:
- the title (p.t52 at the top of the view) must be the stored title (the
  edition's level 1 heading, a profile's Name);
- the date line (the eyebrow just above the title on an edition; on a
  profile its "Last scan" line) must name the run's date: the edition's
  data-published date, a profile's stored Last updated date;
- the covers line (p.sys: "Covers ... to ...", "Blind spot after ...") must
  name the stored covered window;
- the key (.key in the rail) holds the page kit's one wording of Talk and
  Implement, which must agree with the stored legend (Talk said or
  announced, Implement shipped);
- the rail (.rail) holds the stored lead pick titles and one link per
  section of the view, each naming that section as its eyebrow or the
  stored heading names it (a shorter start of a long learning title
  allowed); a link for no section, or another name, fails.

Pages and stored sources are this folder's fixtures. Unmodified copies must
pass; each planted copy must fail.
Planted:
 digest week-2026-11-30: 1 title "#1" to "#2"; 2 date line "Monday 30 Nov
 / W49" to "Monday 7 Dec / W50"; 3 "Covers 23 Nov to 29 Nov" to "Covers 16
 Nov to 29 Nov"; 4 "Blind spot after 29 Nov" to "Blind spot after 6 Dec";
 5 key "Implement: they shipped it" to "Implement: they announced it"; 6
 rail pick "... inside the editor" to "... inside the browser"; 7 rail link
 "Regulation watch" to "Pricing watch"; 8 a rail link "Pricing moves" added
 for no section.
 flash: 9 title "before a designer publishes?" to "after ..."; 10 date line
 "Wednesday 9 Dec / W50" to "Wednesday 16 Dec / W51"; 11 "Covers 2 Nov to
 8 Dec" to "Covers 9 Nov to 8 Dec"; 12 rail link "Open questions and what
 we could not confirm" to "Open questions and what we confirmed"; 13 key
 "Talk: they said it" to "Talk: they shipped it".
 monthly month-2026-11: 14 title "November 2026" to "October 2026"; 15 date
 line "Tuesday 1 Dec" to "Tuesday 8 Dec"; 16 "Covers 1 Nov to 30 Nov" to
 "Covers 1 Oct to 30 Nov"; 17 rail link "Claim checking inside the editor"
 to "Claim checking inside the browser"; 18 rail pick "Brandsure stopped
 naming a date ..." to "Brandsure named a date ...".
 profile inkhaus: 19 title "Inkhaus" to "Inkhaus Studio"; 20 "Last scan 30
 Nov 2026" to "Last scan 7 Dec 2026"; 21 rail link "Where we win" to "Where
 we lose"; 22 a rail link "Pricing" added for no section.
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

E = h.edit
VR = '<span class="vr"></span>'

CASES = [
    ("1 title", "digest", [E('<p class="t52">Competitive Intelligence Digest #1</p>',
                             '<p class="t52">Competitive Intelligence Digest #2</p>')]),
    ("2 date line", "digest", [E('<p class="eyebrow">Monday 30 Nov' + VR + 'W49</p>',
                                 '<p class="eyebrow">Monday 7 Dec' + VR + 'W50</p>')]),
    ("3 covers line", "digest", [E("Covers 23 Nov to 29 Nov", "Covers 16 Nov to 29 Nov")]),
    ("4 blind spot", "digest", [E("Blind spot after 29 Nov", "Blind spot after 6 Dec")]),
    ("5 key", "digest", [E("Implement: they shipped it</span>", "Implement: they announced it</span>")]),
    ("6 rail pick", "digest", [E('</i>Inkhaus put claim checking inside the editor</a>',
                                 '</i>Inkhaus put claim checking inside the browser</a>')]),
    ("7 rail link renamed", "digest", [E('<a data-to="regulation-watch">Regulation watch</a>',
                                         '<a data-to="regulation-watch">Pricing watch</a>')]),
    ("8 rail link added", "digest", [E('<a data-to="opportunities">Opportunities</a>',
                                       '<a data-to="opportunities">Opportunities</a>'
                                       '<a data-to="pricing-moves">Pricing moves</a>')]),
    ("9 title", "flash", [E('<p class="t52">Flash Report: Who checks claims before a designer publishes?</p>',
                            '<p class="t52">Flash Report: Who checks claims after a designer publishes?</p>')]),
    ("10 date line", "flash", [E('<p class="eyebrow">Wednesday 9 Dec' + VR + 'W50</p>',
                                 '<p class="eyebrow">Wednesday 16 Dec' + VR + 'W51</p>')]),
    ("11 covers line", "flash", [E("Covers 2 Nov to 8 Dec", "Covers 9 Nov to 8 Dec")]),
    ("12 rail link renamed", "flash", [E(">Open questions and what we could not confirm</a>",
                                         ">Open questions and what we confirmed</a>")]),
    ("13 key", "flash", [E("Talk: they said it</span>", "Talk: they shipped it</span>")]),
    ("14 title", "monthly", [E('<p class="t52">Monthly Competitor Review, November 2026</p>',
                               '<p class="t52">Monthly Competitor Review, October 2026</p>')]),
    ("15 date line", "monthly", [E('<p class="eyebrow">Tuesday 1 Dec</p>', '<p class="eyebrow">Tuesday 8 Dec</p>')]),
    ("16 covers line", "monthly", [E("Covers 1 Nov to 30 Nov", "Covers 1 Oct to 30 Nov")]),
    ("17 rail link renamed", "monthly", [E('<a data-to="learning-1">Claim checking inside the editor</a>',
                                           '<a data-to="learning-1">Claim checking inside the browser</a>')]),
    ("18 rail pick", "monthly", [E('</i>Brandsure stopped naming a date for its ECGT module</a>',
                                   '</i>Brandsure named a date for its ECGT module</a>')]),
    ("19 title", "inkhaus", [E('<p class="t52">Inkhaus</p>', '<p class="t52">Inkhaus Studio</p>')]),
    ("20 last scan line", "inkhaus", [E("Last scan 30 Nov 2026", "Last scan 7 Dec 2026")]),
    ("21 rail link renamed", "inkhaus", [E('<a data-to="inkhaus--where-we-win">Where we win</a>',
                                           '<a data-to="inkhaus--where-we-win">Where we lose</a>')]),
    ("22 rail link added", "inkhaus", [E('<a data-to="inkhaus--open-questions">Open questions</a>',
                                         '<a data-to="inkhaus--open-questions">Open questions</a>'
                                         '<a data-to="inkhaus--pricing">Pricing</a>')]),
]


def run(root):
    return h.judge(root, CASES)


if __name__ == "__main__":
    h.main(run)
