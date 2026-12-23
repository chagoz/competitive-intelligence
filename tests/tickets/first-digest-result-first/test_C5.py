"""C5: dig deeper builds every competitor's profile starting from the files
the run already saved, and shows it on the chosen place.

Reads <repo_root>/skills/weekly-digest/SKILL.md (before "## Check script")
and rules/operating-rules.md section 11 (from "**Choosing a read layer.**"
to "**Adding an edition on a Claude Artifact.**"), each sentence read with
the next two:
- one holds dig deeper ("deeper"), every competitor ("every", "all" or
  "each", with "competitor") and "profile";
- one holds "deeper", "profile", the saved files ("file" or "saved") and
  that the build starts from them ("starting from", "starts from", "start
  from", "builds on", "build on", "from the files", or "scratch" in a
  negated clause);
- one holds "deeper", "profile" and the chosen place ("read layer",
  "chosen", "same place" or "digest lives") with "show", "publish" or
  "page".
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as c  # noqa: E402

START = r"(starting from|starts from|start from|builds? on|from the files|(never|not) from scratch)"


def test(root):
    errors = []
    text = c.method_text(root) + "\n\n" + c.share_part(root)
    if not c.any_window(text, r"deeper", r"\b(every|all|each)\b", r"competitor", r"profile", n=3):
        errors.append("no sentence says dig deeper builds every competitor's profile ('deeper', 'every', "
                      "'competitor', 'profile')")
    if not c.any_window(text, r"deeper", r"profile", r"(\bfiles?\b|saved)", START, n=3):
        errors.append("no sentence says dig deeper starts from the profile files the run already saved, never "
                      "from scratch ('deeper', 'profile', 'file' or 'saved', 'starting from' or 'not from scratch')")
    if not c.any_window(text, r"deeper", r"profile", r"(read layer|chosen|same place|digest lives)",
                        r"(\bshow|publish|\bpages?\b)", n=3):
        errors.append("no sentence says dig deeper shows the profiles on the chosen place ('deeper', 'profile', "
                      "'read layer' or 'chosen' or 'digest lives', 'show' or 'publish')")
    return errors


if __name__ == "__main__":
    c.main(test)
