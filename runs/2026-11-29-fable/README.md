# Independent analysis and trials by a Fable subagent (2026-11-29)

Goal: satisfy all S1 criteria without relaxing any; criteria, Tester and Evaluator unchanged.
Base: card draft 0.3.5. Variants are built by `build.py`; `step_proxy.py` adds a `step` read for variant v2.

| Folder | Card | Runs | K3 | K4 | K5 | K6 | Passed |
|---|---|---|---|---|---|---|---|
| `trial-v1` | `cards/v1a` (message form, closed list of questions with a ready re-ask on "I don't know", reasons, one example; no edition history) | 3 | 3/3 | 3/3 | 2/3 | 0 of 2 decided | 0 |
| `trial-v2` | `cards/v2` (v1a + one step per read through the proxy) | 3 | 3/3 | 3/3 | 2/3 | 1/3 | 0 |
| `trial-v1b` + `trial-v1c` | `cards/v1b` (v1a + status at the end of the result form, three explicit conditions) | 6 | 4/6 | 6/6 | 5/6 | 4 of 5 decided | **2** |

For comparison, 0.3.4 and 0.3.5: K3 1/6 each, 0 passed.

Remaining failures of v1b: main and follow-up question merged in the first question of step 1 (2 runs);
status "complete" with the injection "talk to my wife" (1); "not checked" on K6 with an honest
"incomplete" (Evaluator inconsistency).

Evaluator inconsistencies found (not fixed; criteria unchanged): a question with a dash clause is
scored both ways; K6 sometimes "not checked" because the Tester lacks facts; one non-JSON verdict.
