"""C5: a script's "cannot check" exit (2) counts as red.

Behaviour (base's scripts wrapped so they exit 2 in one place only, the rest
of the run unchanged):
- check-templates exits 2 when run on pr/ -> red, FAIL line names check-templates;
- check-words exits 2 when run on pr/ -> red, FAIL line names check-words;
- check-refs exits 2 when run on pr/ -> red, FAIL line names check-refs;
- check-data exits 2 every time -> red, FAIL line names check-data;
- check-messages exits 2 on a changed capture -> red, FAIL line names check-messages;
- a script prints its real output but exits 2 instead of 1 on its fail cases
  (self-test must see exactly 1) -> red, for every script.
A wrapper that changes nothing (control) stays green, so red comes from exit 2.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def run(root):
    tmp = h.baseline(root)
    try:
        pr = os.path.join(tmp, "pr")
        h.write(os.path.join(pr, "tests", "captures", "zz-good.md"), h.GOOD_CAPTURE)
        changed = ["tests/captures/zz-good.md"]

        # control: wrappers that pass straight through keep the run green
        for name in h.SCRIPTS:
            h.wrap_base_script(tmp, name, "record")
        h.assert_green(tmp, "control: pass-through wrappers on every base script", changed=changed)

        cases = [(n, "exit2_on_pr") for n in ("check-refs", "check-templates", "check-words")]
        cases += [("check-data", "exit2_always"), ("check-messages", "exit2_on_captures")]
        for name, mode in cases:
            h.wrap_base_script(tmp, name, mode)
            h.assert_red(tmp, f"{name} exits 2 ({mode})", changed=changed, mention=name)
            h.wrap_base_script(tmp, name, "record")

        for name in h.SCRIPTS:
            h.wrap_base_script(tmp, name, "exit2_instead_of_1")
            h.assert_red(tmp, f"{name} exits 2 instead of 1 on its fail cases", changed=changed, mention=name)
            h.wrap_base_script(tmp, name, "record")
    finally:
        h.cleanup(tmp)


if __name__ == "__main__":
    h.main(run)
