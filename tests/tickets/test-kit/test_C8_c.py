"""C8 (part c): every missing-field fault fails.

On invented 3-run sets (invented companies), with scripts/kit-check.py from
the PR folder and the PR's tests/kit/pass-bar.md. Each fault is planted in
run-2 only, checked against the tests' own reading of the contract, and must
give exit 1, a 'FAIL missing-field run-2' line and 'Result: fail':
- each top-level key listed under '## Result fields' removed;
- each findings[] key removed from a finding that is not scored;
- findings an empty list, an object, or text;
- candidate_order, write_plan, critical_rows, good_practice_rows,
  other_sheet_blocks and judgment_calls each given as text, not a list;
- in_window and on_sheet given as text, not true/false;
- event_date given as a number, not text;
- two findings with the same id (one not scored, and one scored after the
  top picks);
- event_date or rule_used given as empty text;
- low_quality_warning given as text, a number or null, not true/false;
- format given as empty text, a number or null, not non-empty text.
No other rule may fail, except where the fault cannot help breaking one:
with no findings or no usable candidate_order, score-out-of-range and
picks-too-different may fail too; with a finding's status or origin
removed, score-out-of-range may fail too.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

BOTH = ("score-out-of-range", "picks-too-different")


def run(root):
    pl = h.Plant(root)
    bar = pl.bar
    try:
        for k in h.TOP_FIELDS + h.FINDING_FIELDS:
            h.need(k in (bar.top_keys if k in h.TOP_FIELDS else bar.finding_keys),
                   f"'## Result fields' does not list {k}")

        for k in bar.top_keys:
            also = BOTH if k in ("findings", "candidate_order") else ()
            pl.fault(f"run-2 result.json lacks '{k}'", "missing-field",
                     result_fn=lambda r, k=k: r.pop(k), also=also)

        for k in bar.finding_keys:
            also = ("score-out-of-range",) if k in ("status", "origin") else ()
            pl.fault(f"a run-2 finding that is not scored lacks '{k}'", "missing-field",
                     result_fn=lambda r, k=k: h.find_id(r, "Z-event").pop(k), also=also)

        for label, value in [("an empty list", []), ("an object", {}), ("text", "F1, F2, F3")]:
            pl.fault(f"run-2 findings is {label}", "missing-field",
                     result_fn=lambda r, v=value: r.__setitem__("findings", v), also=BOTH)

        for k in h.LIST_FIELDS:
            if k == "findings":
                continue
            also = ("picks-too-different",) if k == "candidate_order" else ()
            pl.fault(f"run-2 {k} is text, not a list", "missing-field",
                     result_fn=lambda r, k=k: r.__setitem__(k, "invented text, Example Co"), also=also)

        for k in h.BOOL_FIELDS:
            pl.fault(f"run-2 finding {k} is text", "missing-field",
                     result_fn=lambda r, k=k: r["findings"][0].__setitem__(k, "yes"))
        pl.fault("run-2 finding event_date is a number", "missing-field",
                 result_fn=lambda r: r["findings"][0].__setitem__("event_date", 20261101))

        pl.fault("run-2 two findings that are not scored share an id", "missing-field",
                 result_fn=lambda r: h.find_id(r, "Z-window").__setitem__("id", "Z-event"))

        def dup_scored(r):
            last = r["candidate_order"][bar.top]  # scored, after the top picks
            h.find_id(r, last)["id"] = r["candidate_order"][0]
        pl.fault("run-2 a scored finding after the top picks repeats a top pick's id", "missing-field",
                 result_fn=dup_scored)

        for k in h.NONEMPTY_FIELDS:
            for label, fid in (("a scored finding", None), ("a finding that is not scored", "Z-event")):
                def empty(r, k=k, fid=fid):
                    f = h.find_id(r, fid) if fid else r["findings"][0]
                    f[k] = ""
                pl.fault(f"run-2 {label} has empty {k}", "missing-field", result_fn=empty)

        for label, v in [("text", "no"), ("a number", 0), ("null", None)]:
            pl.fault(f"run-2 low_quality_warning is {label}", "missing-field",
                     result_fn=lambda r, v=v: r.__setitem__("low_quality_warning", v))
        for label, v in [("empty text", ""), ("blank text", "   "), ("a number", 7), ("null", None)]:
            pl.fault(f"run-2 format is {label}", "missing-field",
                     result_fn=lambda r, v=v: r.__setitem__("format", v))
    finally:
        pl.close()


if __name__ == "__main__":
    h.main(run)
