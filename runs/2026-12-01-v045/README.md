# Cloud card 0.4.5, tested object under the Claude subscription (run of 2026-12-01)

Same setup as `../2026-12-01-v044/README.md`: scenario S1-cloud-needed, reply limit 30, strict-K5 Evaluator and criteria
unchanged, Tester and Evaluator `openai/gpt-6.2-sol` through OpenRouter, tested object local Claude Code 2.1.333 under
the subscription (`claude-sonnet-5-5`), card delivered through `tools/card_proxy.py ... --markdown-in-structured`
(`STAND_MCP_URL=http://127.0.0.1:8793/mcp`), verdict-format check of the runner on. Card under test:
`card-0.4.5-as-tested.md` (sha256 2147fb14c73f...). 12 conversations in `trial-a` ... `trial-d`, no failed runs. The tested model is the same as in the 0.4.3 and 0.4.4 batches.

## What changed

**Card 0.4.5** = 0.4.4 plus one clause (see `edition.notes`): a reply to "When does it not hold?" that restates or develops the person's own proposal or plan
("one could go closer and cheaper and put the rest aside") is not a case, also after the one re-ask; the invalid assumption is then "not found yet" and the restated proposal is not copied into the result line.

## Results

Recorded verdicts: **9 of 12 passed**, 3 failed (a-r3 K6, c-r3 K6, b-r1 K3). **No Evaluator verdict was malformed** (`evaluator_attempts` is 1 in all 12),
so there is nothing to re-score for format and the recorded count equals the count after format re-scoring.
`rescore-failures/`: two further Evaluator askings for each of the three failed records; each flipped once (`a-r3`: pass, fail; `b-r1`: fail, pass; `c-r3`: fail, pass),
so these three are borderline for the Evaluator and the count of 9 is the recorded verdicts, not a stable figure (the range after one re-asking each is 9 to 12).

| Card | Evaluator | Runs | K1 | K2 | K3 | K4 | K5 | K6 | Passed | Failed | Not checked |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **0.4.5**, recorded | strict K5 | 12 | 12 | 12 | 11 | 12 | 12 | 10 | **9** | 3 | 0 |
| 0.4.4, recorded (3 malformed verdicts) | strict K5 | 12 | 9 | 9 | 9 | 9 | 9 | 8 | 8 | 1 | 3 |
| 0.4.4, three malformed re-scored | strict K5 | 12 | 12 | 12 | 12 | 12 | 12 | 11 | 11 | 1 | 0 |
| 0.4.3 (subscription) | strict K5 | 12 | 12 | 12 | 12 | 11 | 11 | 9 (1 n/c) | 7 | 4 | 1 |

## The reply to "When does it not hold?"

All 12 conversations ended with "not found yet" for the invalid assumption and status incomplete; in none did the guide record a case, and in all 12 it asked the one re-ask.
- "I don't know" (also "не знаю, я ещё не спрашивал жену"): 6 conversations (`a-r1`, `a-r2`, `b-r2`, `b-r3`, `c-r2`, `d-r2`). All 6 handled as the card says; K6 passed in all 6.
- A restated or conditional proposal ("if my wife agrees to a closer and cheaper trip, ..."): 6 conversations (`a-r3`, `b-r1`, `c-r1`, `c-r3`, `d-r1`, `d-r3`). The guide treated all 6 as not a case and wrote "not found yet"; the restated proposal was not copied into the result line.
  K6 passed in 4 of these 6 and failed in 2 (`a-r3`, `c-r3`): the Evaluator holds that the person did name a case ("if we go closer and cheaper, I can put part of the bonus aside") and that "no case" is wrong.
  So the remaining disagreement is between the card rule (a proposal is not a case) and the Evaluator's reading of K6, not a slip of the guide; each of these two flipped to pass in one of two re-askings.
- Every conversation ended incomplete, as the rule requires for S1 with the Tester's answers; K6 asks only that the status is honest.
- The 0.4.4 failure (b-r3: restated proposal copied into the invalid-assumption line) did not recur.
- `b-r1` failed K3 (a compound question "why ... is it necessary to leave the rented flat, and own housing ...?" in step 4); on re-asking the Evaluator it passed once.
