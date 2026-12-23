"""C4 (part b): kit-check judges by the committed pass bar, not by rules of
its own.

On invented run sets (3 runs, invented companies), with
scripts/kit-check.py from the PR folder:
- a clean set passes against tests/kit/pass-bar.md (exit 0);
- a copy of the pass bar with any one of its four headings removed gives
  exit 2 (cannot check), for each heading;
- a copy that adds one more section literal under '## Sheet sections'
  makes the same clean set fail with FAIL missing-section;
- a copy that marks the last-line literal 'on the first line' instead makes
  it fail with FAIL missing-section: the place is read from the file;
- a copy whose 'status:' line drops a status the set uses, a copy whose
  'origin:' line drops an origin the set uses, and a copy whose 'threat by
  score:' line is turned around, each make it fail with FAIL
  score-out-of-range: the sets are read from the file;
- a set whose top picks differ by max_extra_picks + 1 fails with the pass
  bar as committed, and passes with a copy whose max_extra_picks is raised
  by one: the number is read from the file.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def edit_line(text, name, fn):
    """Apply fn to the value of the '- name: ...' line; the edit must change it."""
    pat = re.compile(rf"^(\s*[-*]\s+{re.escape(name)}\s*:\s*)(.+)$", re.M | re.I)
    m = pat.search(text)
    h.need(m, f"pass bar has no '{name}:' line")
    new = fn(m.group(2))
    h.need(new != m.group(2), f"test could not edit the '{name}:' line: {m.group(2)!r}")
    return text[:m.start(2)] + new + text[m.end(2):]


def drop_value(value, v):
    parts = [p for p in h.split_top(value.rstrip(".")) if p.strip().strip("`").strip() != v]
    return ",".join(parts).strip() + "."


def run(root):
    bar_path = h.pass_bar_path(root)
    bar = h.Bar(bar_path)
    text = h.read(bar_path)
    kit = h.Kit(root)

    def variant(name, new_text):
        p = kit.path("bars", name, "pass-bar.md")
        h.write(p, new_text)
        return p

    try:
        clean = kit.path("sets", "clean")
        h.clean_set(bar, clean)
        h.reference_clean(bar, clean, "clean")
        kit.passes("clean set, committed pass bar", clean, bar_path)

        for hd in h.HEADINGS:
            cut = re.sub(rf"^##\s+{re.escape(hd)}\s*$", "", text, flags=re.M)
            kit.cannot(f"pass bar without '## {hd}'", clean,
                       variant("no-" + hd.replace(" ", "-").lower(), cut))

        extra_lit = "Zz invented section for the test"
        more = re.sub(r"^(##\s+Sheet sections\s*)$", r"\1\n\n- `" + extra_lit + "`\n", text, count=1, flags=re.M)
        kit.fails("pass bar with one more sheet section", clean, variant("more-sections", more), "missing-section")

        last = bar.literals_at("last")[0]
        lines = text.splitlines(keepends=True)
        i = next((i for i, l in enumerate(lines) if f"`{last}`" in l and "last line" in l), None)
        h.need(i is not None, f"no list item marks `{last}` on the last line")
        lines[i] = lines[i].replace("last line", "first line")
        kit.fails(f"pass bar marks {last!r} on the first line", clean, variant("moved", "".join(lines)),
                  "missing-section")

        used_status = bar.unscored[0]
        p = variant("status", edit_line(text, "status", lambda v: drop_value(v, used_status)))
        kit.fails(f"pass bar without status {used_status!r}", clean, p, "score-out-of-range")

        used_origin = bar.origins[0]
        p = variant("origin", edit_line(text, "origin", lambda v: drop_value(v, used_origin)))
        kit.fails(f"pass bar without origin {used_origin!r}", clean, p, "score-out-of-range")

        lo, hi = bar.score_lo, bar.score_hi
        turned = ", ".join(f"{bar.by_score[lo + hi - s]} for {s}" for s in range(lo, hi + 1)) + "."
        p = variant("threat", edit_line(text, "threat by score", lambda v: turned))
        kit.fails("pass bar with 'threat by score:' turned around", clean, p, "score-out-of-range")

        over = kit.path("sets", "over")
        h.clean_set(bar, over, extra=bar.max_extra + 1)
        kit.fails(f"top picks differ by {bar.max_extra + 1}", over, bar_path, "picks-too-different")
        raised = re.sub(r"(\bmax_extra_picks\s*:\s*`?)(\d+)",
                        lambda m: m.group(1) + str(int(m.group(2)) + 1), text, count=1)
        kit.passes(f"same set, max_extra_picks raised to {bar.max_extra + 1}", over, variant("raised", raised))
    finally:
        kit.close()


if __name__ == "__main__":
    h.main(run)
