"""C3: a change to a worded message fails any capture that no longer fits it,
even when the capture itself did not change.

Works on two copies of <pr_root> (its .git left out) in a temp folder. The
capture is tests/captures/first-digest-result-first.md, read in each copy;
the message used is its first message whose heading names a template
(`template: <path>, <title>`), and the worded message is every fenced block of
<path> titled <title> (its first line, title marks aside).
Asserts:
 1. Control: on an unchanged copy, `python3 scripts/run-checks.py --base
    <copy> --pr <copy> --changed <list>`, the list holding only <path>, prints
    no FAIL line that names the capture's file name (in the line or in the
    `     |` output lines under it).
 2. On a copy where one line ("Reply by Friday noon to keep your slot.") is
    added right after the title line of each of those blocks, the same command
    exits 1, and a FAIL line, or an output line under a FAIL line, names the
    capture's file name. The capture is not in the changed list.
Exit 0 pass, 1 fail.
"""
import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

ADDED = "Reply by Friday noon to keep your slot."


def copy_repo(root, dest):
    shutil.copytree(root, dest, symlinks=True, ignore=shutil.ignore_patterns(".git", "__pycache__"))
    return dest


def named(root):
    text = h.read(root, h.CAPTURE)
    for head, _, _ in h.messages(text):
        m = h.TEMPLATE_NAME.search(head)
        if m:
            return m.group(1).strip(), m.group(2).strip()
    raise h.Fail(f"{h.CAPTURE} has no message whose heading names a template")


def edit_blocks(path, title):
    """Add ADDED after the title line of every fenced block whose first line is title. Returns the count."""
    lines = open(path, encoding="utf-8").read().split("\n")
    out, i, edited, want = [], 0, 0, h.plain(title)
    while i < len(lines):
        out.append(lines[i])
        if lines[i].strip().startswith("```"):
            lang = lines[i].strip()[3:].strip().lower()
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                out.append(lines[j])
                j += 1
            if lang in ("", "markdown", "md", "text") and j < len(lines) and not lines[j].strip().startswith("```") \
                    and h.plain(lines[j]) == want:
                out.append(lines[j])
                out.append(ADDED)
                edited += 1
                j += 1
            k = j
            while k < len(lines) and not lines[k].strip().startswith("```"):
                out.append(lines[k])
                k += 1
            if k < len(lines):
                out.append(lines[k])
            i = k + 1
            continue
        i += 1
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    return edited


def capture_named(out, name):
    """Lines that name the capture: a FAIL line holding it, or a '|' output line under a FAIL line holding it."""
    hits, under = [], False
    for line in (out or "").splitlines():
        if line.startswith("FAIL"):
            under = True
            if name in line:
                hits.append(line)
        elif line.startswith("     |"):
            if under and name in line:
                hits.append(line)
        else:
            under = False
    return hits


def run_checks(copy, changed_list):
    return h.run(copy, h.RUN_CHECKS, ["--base", copy, "--pr", copy, "--changed", changed_list], cwd=copy)


def test(root, scratch):
    errors = []
    path, title = named(root)
    name = os.path.basename(h.CAPTURE)
    changed = h.write(os.path.join(scratch, "changed.txt"), path + "\n")

    same = copy_repo(root, os.path.join(scratch, "same"))
    code, out = run_checks(same, changed)
    hits = capture_named(out, name)
    if hits:
        errors.append(f"control: {path} unchanged, yet a FAIL line names {name}: {hits[:3]}")

    drift = copy_repo(root, os.path.join(scratch, "drift"))
    if not edit_blocks(os.path.join(drift, path), title):
        raise h.Fail(f"{path} holds no fenced block whose first line is {title!r}, the template {h.CAPTURE} names")
    code, out = run_checks(drift, changed)
    if code != 1:
        errors.append(f"{path} changed so {name} no longer fits it (changed list: {path} only): run-checks "
                      f"exited {code}, expected 1:\n" + "\n".join(l for l in out.splitlines() if l.startswith(("FAIL", "PASS check-messages", "Result")))[:1500])
    elif not capture_named(out, name):
        errors.append(f"{path} changed so {name} no longer fits it: run-checks is red, but no FAIL line names {name}:\n"
                      + "\n".join(l for l in out.splitlines() if l.startswith("FAIL"))[:1500])
    return errors


if __name__ == "__main__":
    h.main(test)
