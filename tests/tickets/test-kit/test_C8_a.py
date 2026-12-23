"""C8 (part a): clean sets pass, a set that cannot be checked gives exit 2,
kit-check writes nothing, and every missing-section fault fails.

Builds its own invented run sets in a temp folder (3 runs, invented
companies such as Example Co) from the PR's tests/kit/pass-bar.md, and runs
scripts/kit-check.py from the PR folder. Every set is first judged by the
tests' own reading of the contract (harness.reference), so a clean set is
truly clean and a planted fault truly breaks its rule.
- clean sets pass (exit 0, no FAIL line, 'Result: pass'): the plain set
  (two findings that are not scored, ids after the top picks that differ
  per run, candidate titles in the method's form **A. claim**, a finding
  that is not scored carrying a certainty); the same with candidate titles
  as **A.** claim; with the last candidate folded to one line holding
  'Folded:' and no every-candidate literal; with the pass bar's symbol
  spellings (threat and certainty symbols), without and with U+FE0F after
  each symbol; top picks differing by exactly max_extra_picks; 4 runs;
- missing-section, each in run-2 only, exit 1 with 'FAIL missing-section
  run-2' and no other rule: each sheet literal removed; no sheet markers;
  each literal found only after the end marker (in the write plan); the
  first-line literals only before the start marker; the first-line literal
  on the second line; a line after the last-line literal; each
  every-candidate literal missing from candidate B only, in a plain set and
  in a set with a folded candidate; candidate B lacking it with 'Folded:' on
  a line other than its first; no candidate block;
- fewer than 3 runs, or a result.json that is not JSON, gives exit 2;
- kit-check writes nothing: the set folder, the pass bar's folder and its
  working folder are unchanged after every call.
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402


def drop(parts, lit):
    """Remove lit from every part of the sheet."""
    parts["first"] = parts["first"].replace(lit, "")
    parts["last"] = parts["last"].replace(lit, "")
    parts["extra"] = [x.replace(lit, "") for x in parts["extra"]]
    parts["candidates"] = [[l.replace(lit, "") for l in c] for c in parts["candidates"]]


def run(root):
    pl = h.Plant(root)
    bar = pl.bar
    try:
        pl.clean("clean set")
        pl.clean("clean set, candidate titles as **A.** claim", title="short")
        pl.clean("clean set, last candidate folded to one line", folded=True)
        pl.clean("clean set, symbol spellings", form="symbol")
        pl.clean("clean set, symbol spellings with U+FE0F", form="fe0f")
        pl.clean(f"top picks differ by exactly max_extra_picks ({bar.max_extra})", extra=bar.max_extra)
        pl.clean("clean set of 4 runs", runs=4)

        h.need(bar.literals_at("first") and bar.literals_at("last") and bar.literals_at("every"),
               f"the pass bar marks no literal on the first line, on the last line or on every candidate: {bar.literals}")

        for lit, where in bar.literals:
            pl.fault(f"run-2 sheet lacks {lit!r}", "missing-section",
                     sheet_fn=lambda p, lit=lit: drop(p, lit))

        def no_markers(p):
            p["markers"] = (None, None)
        pl.fault("run-2 gate sheet has no sheet markers", "missing-section", sheet_fn=no_markers)

        for lit, where in bar.literals:
            def moved(p, lit=lit):
                drop(p, lit)
                p["after"] = list(p["after"]) + [f"{lit} written only in the invented write plan"]
            pl.fault(f"run-2: {lit!r} only after the end marker", "missing-section", sheet_fn=moved)

        def before(p):
            for lit in bar.literals_at("first"):
                p["first"] = p["first"].replace(lit, "")
            p["before"] = list(p["before"]) + [" ".join(bar.literals_at("first"))]
        pl.fault("run-2: first-line literals only before the start marker", "missing-section", sheet_fn=before)

        def second(p):
            p["extra"] = [p["first"]] + list(p["extra"])
            p["first"] = "Invented opening line, Example Co weekly sheet"
        pl.fault("run-2: first-line literal on the second line", "missing-section", sheet_fn=second)

        def after_last(p):
            p["last"] = p["last"] + "\nInvented closing line after the last literal"
        pl.fault("run-2: a line after the last-line literal", "missing-section", sheet_fn=after_last)

        for lit in bar.literals_at("every"):
            def gap(p, lit=lit):
                h.need(len(p["candidates"]) >= 3, "the invented sheet has fewer than 3 candidates")
                p["candidates"][1] = [l for l in p["candidates"][1] if lit not in l]
            pl.fault(f"run-2: candidate B lacks {lit!r}", "missing-section", sheet_fn=gap)
            pl.fault(f"run-2, set with a folded candidate: candidate B lacks {lit!r}", "missing-section",
                     sheet_fn=gap, set_kw={"folded": True})

            def late_fold(p, lit=lit):
                gap(p)
                p["candidates"][1] = list(p["candidates"][1]) + ["*Folded: written below the title, invented*"]
            pl.fault(f"run-2: candidate B lacks {lit!r}, 'Folded:' not on its first line", "missing-section",
                     sheet_fn=late_fold)

        def no_blocks(p):
            p["candidates"] = [[c[0].replace("**", "")] + c[1:] for c in p["candidates"]]
        pl.fault("run-2 sheet has no candidate block", "missing-section", sheet_fn=no_blocks)

        # cannot check
        folder, _ = pl.new_set()
        shutil.rmtree(os.path.join(folder, "run-3"))
        pl.kit.cannot("only 2 runs", folder, pl.bar_path)
        folder, _ = pl.new_set()
        h.write(os.path.join(folder, "run-2", "result.json"), "{ not json, invented\n")
        pl.kit.cannot("run-2 result.json is not JSON", folder, pl.bar_path)
    finally:
        pl.close()


if __name__ == "__main__":
    h.main(run)
