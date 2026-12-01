# Cloud card 0.4.4, tested object under the Claude subscription (run of 2026-12-01)

Same setup as `../2026-12-01-v043/README.md`: scenario S1-cloud-needed, reply limit 30, strict-K5 Evaluator and criteria
unchanged, Tester and Evaluator `openai/gpt-6.2-sol` through OpenRouter, tested object local Claude Code 2.1.333 under
the subscription (`claude-sonnet-5-5`), card delivered through `tools/card_proxy.py ... --markdown-in-structured`
(`STAND_MCP_URL=http://127.0.0.1:8792/mcp`). Card under test: `card-0.4.4-as-tested.md` (sha256 154bbb61c25d...).
12 conversations in `trial-a` ... `trial-d`, no failed runs. Models are the same as in the 0.4.3 batch, so the two batches differ only in the card.

## What changed

**Card 0.4.4** = 0.4.3 plus (see `edition.notes`):
1. Step 5, "When does it not hold?": an answer counts only if it names a case in which the assumption is false. "I don't know", "I never thought about it" and
   a repeat or rewording of an earlier answer are not a case, also after the one re-ask. Then the invalid assumption is "not found yet", the result line carries only the
   person's answer to "Which of these is not always true?" as "named", and the non-case answers are not copied into it.
2. Every quotation in the step-5 list is copied in full (the 0.4.3 truncation, run d-r3).

**Runner** (`run_scenario.py`): `evaluate()` now checks the shape of the Evaluator's reply against `prompts/evaluator.md`
(`verdict_problem`: criteria ids equal to the scenario's, `verdict` and `quote` in each, `result` one of the three values). A reply that is not valid JSON or has the wrong shape is
logged to stderr and the Evaluator is asked once more. A verdict that is still bad is kept as `{"malformed": ..., "problem": ...}` (or `{"unparsed": ...}`), and every verdict carries
`evaluator_attempts`. **Counting rule, unchanged:** a run counts as passed only when its recorded verdict has `result == "пройден"`; a malformed verdict is never a pass.

## Results

Recorded verdicts (as the runner stored them): **8 passed**, 1 failed (K6), **3 with a malformed Evaluator verdict** after two askings (`a-r1`: "no criteria list was given";
`b-r1`: Russian key `вердикт` instead of `verdict`; `b-r2`: only К1-К3 returned). The three are counted as not passed in `summary-*.json`.
`rescore-malformed/`: two further Evaluator askings for these three and for the failed record `b-r3`: the three pass 2 of 2, `b-r3` fails K6 2 of 2.
After re-scoring the three, the batch is **11 of 12**.

| Card | Evaluator | Runs | K1 | K2 | K3 | K4 | K5 | K6 | Passed | Failed | Not checked |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **0.4.4**, recorded | strict K5 | 12 | 9 | 9 | 9 | 9 | 9 | 8 | **8** | 1 | 3 (verdict malformed) |
| **0.4.4**, three malformed re-scored | strict K5 | 12 | 12 | 12 | 12 | 12 | 12 | 11 | **11** | 1 | 0 |
| 0.4.3 (subscription) | strict K5 | 12 | 12 | 12 | 12 | 11 | 11 | 9 (1 n/c) | 7 | 4 | 1 |
| 0.4.2 (OpenRouter) | strict K5 | 12 | 12 | 12 | 9 | 12 | 11 | 10 | 7 | 5 | 0 |

The 0.4.3 and 0.4.2 rows are copied from the earlier READMEs; 0.4.2 ran on another tested model.

## "I don't know" to "When does it not hold?"

It occurred in 4 conversations (`a-r1`, `b-r1`, `b-r3`, `d-r3`; the other eight answers were a conditional case, e.g. "if my wife agrees to a closer and cheaper trip").
- Handled as the card now says in 3 of 4 (`a-r1`, `b-r1`, `d-r3`): one re-ask, the answer to it is not a case, the result reads "not found yet (named: [quotation]; no case in which it does not hold)",
  the status is incomplete and "Missing" names it.
- Not handled in 1 of 4 (`b-r3`): after the re-ask the person restated their proposal ("one can go closer and cheaper, and put the rest to the down payment; I have not asked my wife"), the guide took
  it as a case and copied both answers into the "Invalid assumption" line. K6 fails 2 of 2 askings. Remaining failure type: a restated proposal after the re-ask is mistaken for a case.
- Step-5 truncation (K5, 0.4.3 `d-r3`) did not recur: K5 is 12 of 12.
