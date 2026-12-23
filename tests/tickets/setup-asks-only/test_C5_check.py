"""C5: the message check fails an option marked (suggested).

Behavioural. Works on a copy of <repo_root> in a temp folder, with every
skills/*/SKILL.md and templates/*.md removed so only planted files count
(invented names only: Claimwise, Example Pay).
Capture mode, `python3 <copy>/scripts/check-messages.py <capture>`:
- an invented message whose option reads "Keep the plan *(suggested)*",
  "Keep the plan (suggested)" or "Keep the plan (recommended)" exits
  non-zero with a line holding FAIL;
- the same message with no mark exits 0.
Skills mode, `python3 <copy>/scripts/check-messages.py --skills <copy>`:
- a planted skills/x/SKILL.md with a fenced decision block whose option
  holds *(suggested)* exits 1 with a FAIL line naming skills/x/SKILL.md;
- a planted templates/x.md with the same block exits 1 with a FAIL line
  naming templates/x.md;
- a planted skills/x/SKILL.md with a next-step line written in prose,
  outside a fence, "**Next:** A. Keep the plan *(suggested)* · B. Change
  it", exits 1 with a FAIL line naming skills/x/SKILL.md;
- the same files with no mark exit 0 with no FAIL line.
Exit 0 pass, 1 fail.
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

TITLE = "**\U0001f9ed Which plan goes to Claimwise?**"
SILENCE = "*No answer: the plan for Claimwise stays as it is.*"
HEAD = ("---\nname: x\ndescription: A planted skill for the setup-asks-only tests.\n---\n\n"
        "# Planted skill\n\nOne planted question for Claimwise.\n\n")


def capture(first):
    return "\n".join(["## Message 1", "", TITLE, "Example Pay changed its plan this week.", "",
                      f"- **A.** {first}", "- **B.** Change it", "", SILENCE, ""])


def fenced(first):
    return "\n".join(["```", TITLE, "", f"- **A.** {first}", "- **B.** Change it", "", SILENCE, "```", ""])


def prose(first):
    return f"After the question, the run shows:\n\n**Next:** A. {first} · B. Change it\n\n{SILENCE}\n"


def test(root):
    errors = []
    check = os.path.join(root, c.CHECK)
    if not os.path.isfile(check):
        raise c.Fail(f"no {c.CHECK}")
    work = c.workdir()
    try:
        copy = c.copy_root(root, os.path.join(work, "repo"))
        for label in ("Keep the plan *(suggested)*", "Keep the plan (suggested)", "Keep the plan (recommended)"):
            path = c.write(work, "capture-marked.md", capture(label))
            code, out = c.run_py(os.path.join(copy, c.CHECK), [path], copy)
            if code in (0, None) or not c.fail_lines(out):
                errors.append(f"capture mode passes a message whose option reads {label!r} (exit {code}):\n{c.tail(out, 4)}")
        path = c.write(work, "capture-clean.md", capture("Keep the plan"))
        code, out = c.run_py(os.path.join(copy, c.CHECK), [path], copy)
        if code != 0:
            errors.append(f"capture mode fails the same message with no mark (exit {code}):\n{c.tail(out, 4)}")

        cases = [
            ("a fenced block in a skill", "skills/x/SKILL.md", lambda f: HEAD + fenced(f)),
            ("a fenced block in a template", "templates/x.md", lambda f: "# Planted template\n\n" + fenced(f)),
            ("a prose Next line in a skill", "skills/x/SKILL.md", lambda f: HEAD + prose(f)),
        ]
        for what, relpath, make in cases:
            for marked in (True, False):
                case = os.path.join(work, "case")
                shutil.rmtree(case, ignore_errors=True)
                shutil.copytree(copy, case, symlinks=True)
                c.write(case, relpath, make("Keep the plan *(suggested)*" if marked else "Keep the plan"))
                code, out = c.run_py(os.path.join(case, c.CHECK), ["--skills", case], case)
                named = [l for l in c.fail_lines(out) if relpath in l]
                if marked and (code != 1 or not named):
                    errors.append(f"skills mode passes {what} whose option holds *(suggested)* "
                                  f"(exit {code}, FAIL lines naming {relpath}: {len(named)}):\n{c.tail(out, 4)}")
                if not marked and (code != 0 or c.fail_lines(out)):
                    errors.append(f"skills mode fails {what} with no mark (exit {code}):\n{c.tail(out, 4)}")
    finally:
        shutil.rmtree(work, ignore_errors=True)
    return errors


if __name__ == "__main__":
    c.main(test)
