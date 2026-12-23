"""C2 (S02): SKILL.md's list of run record parts matches
docs/data-contract.md (Read included), and says Log lines are added from
research onward.

Reads <pr_root>/skills/weekly-digest/SKILL.md, the paragraph starting
"**Keep the run record**":
- it names the parts Progress, Quiet market, Asked, Log, and Read as a part
  (a capital "Read" word once "Read each addition back" / "read it back"
  are taken out);
- it does not say Log is added after the write pass ("Log after the write
  pass", "Log only after", "Log once the write");
- a clause (split on . ; :) that names Log also says it starts during
  research: "research", "as the run goes", "as it goes", "as the run
  reaches", "from the start" or "onward".
The Phase 1 reading section still names the Installed version line, and
<pr_root>/docs/data-contract.md still lists a `Read` part.
Exit 0 pass, 1 fail.
"""
import os
import re
import sys

PARTS = ["Progress", "Quiet market", "Asked", "Log"]
BANNED = ["log after the write pass", "log only after", "log once the write"]
EARLY = ["research", "as the run goes", "as it goes", "as the run reaches",
         "from the start", "onward"]


def read(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as f:
        return f.read()


def main():
    if len(sys.argv) != 2:
        print("usage: test_C2.py <pr_root>")
        return 1
    root = sys.argv[1]
    try:
        skill = read(root, "skills/weekly-digest/SKILL.md")
        contract = read(root, "docs/data-contract.md")
    except OSError as e:
        print(f"FAIL: cannot read: {e}")
        return 1
    errors = []
    paras = [p for p in re.split(r"\n\s*\n", skill) if p.lstrip().startswith("**Keep the run record**")]
    if len(paras) != 1:
        print(f"FAIL\n- expected one paragraph starting '**Keep the run record**', found {len(paras)}")
        return 1
    p = " ".join(paras[0].split())
    for part in PARTS:
        if part not in p:
            errors.append(f"run record paragraph does not name the part '{part}'")
    stripped = re.sub(r"(?i)read each addition back|read it back|read back", "", p)
    if not re.search(r"`?\bRead\b`?", stripped):
        errors.append("run record paragraph does not name the Read part (docs/data-contract.md, Run memory)")
    low = p.lower()
    for b in BANNED:
        if b in low:
            errors.append(f"run record paragraph still adds Log only after the write pass: '{b}'")
    clauses = re.split(r"[.;:]", low)
    if not any(re.search(r"\blog\b", c) and any(e in c for e in EARLY) for c in clauses):
        errors.append("run record paragraph does not say Log lines are added from research onward")
    m = re.search(r"(?ms)^## Phase 1\b.*?(?=^### Step)", skill)
    if not m or "Installed version" not in m.group(0):
        errors.append("Phase 1 reading section no longer names the Installed version line")
    if not re.search(r"^- `Read`", contract, re.M):
        errors.append("docs/data-contract.md no longer lists the `Read` part of the run record")
    if errors:
        print("FAIL\n- " + "\n- ".join(errors))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
