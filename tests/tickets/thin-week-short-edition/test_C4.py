"""C4: the checks catch a regression.

Runs <pr_root>/skills/weekly-digest/digest_check.py on planted copies in a
temp folder (invented names only).
Sheet mode:
- passes a 2-candidate thin sheet and a 3-candidate sheet in the pick form
  (so a check that fails everything does not count);
- fails a 2-candidate sheet with the thin title that asks "Which three"
  and "Reply with three letters";
- fails a 2-candidate sheet that opens "Pick three signals to lead digest
  #12." with the pick question;
- fails a 1-candidate sheet that opens "Pick three" with the thin question;
- fails a 3-candidate sheet titled "Two signals for digest #12." with the
  thin question;
- fails a 2-candidate thin sheet whose options are lettered A and B
  ("- **A.** Short edition", "- **B.** Fix, then search again"), letters that
  clash with the candidates A and B (M12);
- passes a 1-candidate thin sheet asking "Keep this one for digest #12?"
  (options B and C), and fails a 2-candidate thin sheet asking "Keep this
  one for digest #12?" (options C and D).
- fails a 2-candidate thin sheet whose option "- **C.** Short edition"
  carries " *(suggested)*": no option is marked (owner's decision,
  setup-asks-only). Every other planted thin question marks no option.
Payload mode, on the weekly example with its lead section changed:
- passes "Two things to remember" with two items;
- fails "Three things to remember" with two items, "Two things to
  remember" with three, and "One thing to remember" with two.
Exit 0 pass, 1 fail.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

# The approved wording since 2.21.0 (message-check-strict), set here over the
# harness's earlier strings so every test reads the same messages.
h.THIN_LABELS = ["Short edition", "Fix, then search again"]
h.THIN_TEMPLATE_OPTIONS = [("[next letter]", "Short edition"), ("[letter after]", "Fix, then search again")]
h.THIN_SILENCE = "*No answer: nothing is written. We wait for your reply.*"

# No option carries a mark (owner's decision, setup-asks-only, 2.36.0): a
# planted thin question names the cause on its context line and marks no
# option. The harness's thin_question still plants the old mark, so it is
# wrapped here.
_marked_question = h.thin_question


def _thin_question(*args, **kw):
    return _marked_question(*args, **kw).replace(" *(suggested)*", "")


h.thin_question = _thin_question


def test(root):
    errors = []
    sheets_pass = [
        ("thin2.md", h.thin_sheet(2, "short")),
        ("thin1.md", h.thin_sheet(1, "short")),
        ("pick3.md", h.sheet(h.PICK_TITLE, 3, "Weak run: a quiet market.", h.pick_question())),
    ]
    sheets_fail = [
        ("thin2-three-letters.md", "a thin sheet asking for three letters",
         h.sheet(h.thin_title(2), 2, "Weak run: a quiet market.", h.pick_question())),
        ("pick-three-2.md", "a 2-candidate sheet opening 'Pick three'",
         h.sheet(h.PICK_TITLE, 2, "Weak run: a quiet market.", h.pick_question())),
        ("pick-three-1.md", "a 1-candidate sheet opening 'Pick three'",
         h.sheet(h.PICK_TITLE, 1, "Weak run: a quiet market.",
                 h.thin_question(1, "short", "Quiet market."))),
        ("thin-title-3.md", "a 3-candidate sheet with the thin title",
         h.sheet(h.thin_title(2), 3, "Weak run: a quiet market.",
                 h.thin_question(3, "short", "Quiet market."))),
        ("thin2-letters-ab.md", "a 2-candidate thin sheet with options lettered A and B (clash with the candidates)",
         h.thin_sheet(2, "short", letters="AB")),
        ("thin2-keep-this-one.md", "a 2-candidate thin sheet asking 'Keep this one'",
         h.thin_sheet(2, "short", keep="Keep this one for digest #12?")),
        ("thin2-marked.md", "a 2-candidate thin sheet whose Short edition option is marked (suggested) (M10)",
         h.sheet(h.thin_title(2), 2, "Weak run: a quiet market.", _marked_question(2, "short", "Quiet market."))),
    ]
    payloads_pass = [("two-of-two.md", "Two", 2)]
    payloads_fail = [("three-of-two.md", "Three", 2), ("two-of-three.md", "Two", 3), ("one-of-two.md", "One", 2)]
    with h.tempdir() as tmp:
        for name, text in sheets_pass:
            code, out = h.run_check(root, "sheet", name, text, tmp)
            if code != 0:
                errors.append(f"sheet check should pass {name}, got exit {code}:\n{out}")
        for name, what, text in sheets_fail:
            code, out = h.run_check(root, "sheet", name, text, tmp)
            if code == 0 or code is None:
                errors.append(f"sheet check should fail {what} ({name}), got exit {code}")
        for name, word, keep in payloads_pass:
            code, out = h.run_check(root, "payload", name, h.digest_with(root, word, keep), tmp)
            if code != 0:
                errors.append(f"payload check should pass '{word}' with {keep} items, got exit {code}:\n{out}")
        for name, word, keep in payloads_fail:
            code, out = h.run_check(root, "payload", name, h.digest_with(root, word, keep), tmp)
            if code == 0 or code is None:
                errors.append(f"payload check should fail a '{word} ... to remember' section with {keep} items, got exit {code}")
    return errors


if __name__ == "__main__":
    h.main(test)
