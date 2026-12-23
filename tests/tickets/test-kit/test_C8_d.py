"""C8 (part d): every score-out-of-range fault fails.

On invented 3-run sets (invented companies), with scripts/kit-check.py from
the PR folder and the PR's tests/kit/pass-bar.md (its 'status:', 'score:',
'threat:', 'threat by score:', 'grade:', 'certainty:' and 'origin:' lines).
Each fault is planted in run-2 only, checked against the tests' own reading
of the contract, and must give exit 1, a 'FAIL score-out-of-range run-2'
line, no other rule, and 'Result: fail':
- on a scored finding: score above and below the range, null, 4.5, the
  text "4"; threat, grade and certainty outside their sets;
- a status not in the 'status:' set ("scord");
- a finding that is not scored with a score, threat or grade set, or with a
  certainty outside the 'certainty:' set (a certainty from the set, or
  null, is allowed there: certainty belongs to the source,
  rules/analysis-rules.md 2.2; both pass, with and without U+FE0F);
- a threat that does not match the score by 'threat by score:' (the lowest
  score with the highest score's threat, the highest with the lowest's, the
  middle with a symbol spelling of the highest's, the lowest with that
  symbol followed by U+FE0F);
- origin outside the 'origin:' set, on a scored finding and on one that is
  not scored, and a null origin;
- fewer scored findings than the top picks (picks-too-different may fail
  too, as a top pick is then not scored).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

RULE = "score-out-of-range"


def setter(fid, **kv):
    def fn(r):
        h.find_id(r, fid).update(kv)
    return fn


def run(root):
    pl = h.Plant(root)
    bar = pl.bar
    lo, hi = bar.score_lo, bar.score_hi
    try:
        folder, res = pl.new_set()
        r2 = res["run-2"]
        top_id = r2["candidate_order"][0]
        rest_id = r2["candidate_order"][bar.top]  # scored, not a top pick
        h.need(rest_id in h.scored_ids(r2), "test bug: the id after the top picks is not scored")

        for label, v in [(f"score {hi + 1}", hi + 1), (f"score {lo - 1}", lo - 1), ("a null score", None),
                         ("score 4.5", 4.5), ("score as text '4'", "4")]:
            pl.fault(f"run-2 scored finding with {label}", RULE, result_fn=setter(top_id, score=v))
        for k, v in [("threat", "Extreme"), ("grade", "Maybe"), ("certainty", "Guessed")]:
            pl.fault(f"run-2 scored finding with {k} {v!r}", RULE, result_fn=setter(top_id, **{k: v}))

        pl.fault("run-2 status 'scord'", RULE, result_fn=setter(rest_id, status="scord"))

        filled = {"score": 3, "threat": bar.threat_for(3), "grade": bar.alt("grade", "Talk")}
        for k, v in filled.items():
            pl.fault(f"run-2 finding that is not scored has {k} {v!r}", RULE,
                     result_fn=setter("Z-event", **{k: v}))
        for fid in ("Z-event", "Z-window"):
            pl.fault(f"run-2 finding that is not scored ({fid}) has certainty 'Guessed'", RULE,
                     result_fn=setter(fid, certainty="Guessed"))
        for label, form in (("word", "word"), ("symbol", "symbol"), ("symbol with U+FE0F", "fe0f")):
            v = bar.alt("certainty", "Confirmed", form)
            pl.passes_after(f"run-2 finding that is not scored has certainty {label} {v!r}",
                            result_fn=setter("Z-window", certainty=v))
        pl.passes_after("run-2 finding that is not scored has a null certainty",
                        result_fn=setter("Z-event", certainty=None))

        mid = (lo + hi) // 2
        pl.fault(f"run-2 score {lo} with threat {bar.by_score[hi]}", RULE,
                 result_fn=setter(rest_id, score=lo, threat=bar.threat_for(hi)))
        pl.fault(f"run-2 score {hi} with threat {bar.by_score[lo]}", RULE,
                 result_fn=setter(top_id, score=hi, threat=bar.threat_for(lo)))
        pl.fault(f"run-2 score {mid} with the symbol of {bar.by_score[hi]}", RULE,
                 result_fn=setter(rest_id, score=mid, threat=bar.threat_for(hi, "symbol")))
        pl.fault(f"run-2 score {lo} with the symbol of {bar.by_score[hi]} and U+FE0F", RULE,
                 result_fn=setter(rest_id, score=lo, threat=bar.threat_for(hi, "fe0f")))

        pl.fault("run-2 scored finding with origin 'Rumour'", RULE, result_fn=setter(top_id, origin="Rumour"))
        pl.fault("run-2 finding that is not scored with origin 'Rumour'", RULE,
                 result_fn=setter("Z-window", origin="Rumour"))
        pl.fault("run-2 finding with a null origin", RULE, result_fn=setter("Z-event", origin=None))

        def fewer(r):
            ids = h.scored_ids(r)
            for fid in ids[bar.top - 1:]:
                h.find_id(r, fid).update(status=bar.unscored[0], score=None, threat=None,
                                         grade=None, certainty=None, on_sheet=False)
        pl.fault(f"run-2 has {bar.top - 1} scored findings, top is {bar.top}", RULE,
                 result_fn=fewer, also=("picks-too-different",))
    finally:
        pl.close()


if __name__ == "__main__":
    h.main(run)
