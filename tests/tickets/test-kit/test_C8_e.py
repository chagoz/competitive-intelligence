"""C8 (part e): every picks-too-different fault fails.

On invented 3-run sets (invented companies), with scripts/kit-check.py from
the PR folder and the PR's tests/kit/pass-bar.md ('top: N',
'max_extra_picks: K'):
- passes: ids after the first N of candidate_order may be anything (a
  finding that is not scored, an unknown id), and a scored finding after
  the top picks may have in_window false;
- fails with exit 1, 'FAIL picks-too-different' and 'Result: fail', no
  other rule: across runs the top picks differ by max_extra_picks + 1;
- fails the same way, naming run-2, when run-2's first N ids of
  candidate_order are not N different ids of scored findings of run-2: a
  shorter candidate_order, a repeated id, an id no finding has, the id of a
  finding that is not scored, the id of a scored finding of run-1 only, a
  top pick whose finding has in_window false.
Each planted set is first checked against the tests' own reading of the
contract.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

RULE = "picks-too-different"


def run(root):
    pl = h.Plant(root)
    bar = pl.bar
    n = bar.top
    try:
        def tail_extra(r):
            r["candidate_order"] = r["candidate_order"] + ["Z-event", "Q-unknown, invented"]
        pl.passes_after("run-2 candidate_order has an unscored and an unknown id after the top picks",
                        result_fn=tail_extra)

        pl.passes_after("run-2 scored finding after the top picks has in_window false",
                        result_fn=lambda r: h.find_id(r, r["candidate_order"][n]).__setitem__("in_window", False))

        folder, res = pl.new_set(extra=bar.max_extra + 1)
        h.reference_breaks(bar, folder, "union", RULE)
        pl.kit.fails(f"top picks differ by {bar.max_extra + 1}", folder, pl.bar_path, RULE)

        def set_top(fn):
            def apply(r):
                order = list(r["candidate_order"])
                r["candidate_order"] = fn(order)
            return apply

        pl.fault(f"run-2 candidate_order holds {n - 1} ids", RULE,
                 result_fn=set_top(lambda o: o[:n - 1]))
        pl.fault("run-2 top picks repeat an id", RULE,
                 result_fn=set_top(lambda o: [o[0]] + o[:n - 1] + o[n:]))
        pl.fault("run-2 top pick no finding has", RULE,
                 result_fn=set_top(lambda o: o[:n - 1] + ["Q9-unknown"] + o[n:]))
        pl.fault("run-2 top pick is a finding that is not scored", RULE,
                 result_fn=set_top(lambda o: o[:n - 1] + ["Z-event"] + o[n:]))
        pl.fault("run-2 top pick is a scored finding of run-1 only", RULE,
                 result_fn=set_top(lambda o: o[:n - 1] + ["T1"] + o[n:]))
        pl.fault("run-2 top pick has in_window false", RULE,
                 result_fn=lambda r: h.find_id(r, r["candidate_order"][0]).__setitem__("in_window", False))
    finally:
        pl.close()


if __name__ == "__main__":
    h.main(run)
