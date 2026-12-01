# Cloud card 0.4.7, tested object under the Claude subscription (run of 2026-12-01)

Sanity series (no tuning round): same setup as `../2026-12-01-v046/README.md` - scenario S1-cloud-needed, reply limit 30, strict-K5 Evaluator and criteria unchanged,
Tester and Evaluator `openai/gpt-6.2-sol` through OpenRouter, tested object local Claude Code 2.1.333 under the subscription (`claude-sonnet-5-5`), card delivered through
`tools/card_proxy.py ... --markdown-in-structured`, verdict-format check of the runner on. Card under test: `card-0.4.7-as-tested.md` (sha256 c2e60f2e3aa1...).

## What changed

**Card 0.4.7** = 0.4.6 plus one fix: after step 5 the chosen assumption is named only as a verbatim quotation of the person's recorded answer, never in the guide's words (step-6 question and anywhere else). Nothing else changed.

## Results

Twelve conversations: `trial-a` ... `trial-d` (3 each) and `trial-e` (1). `trial-c` r3 failed to start twice (`FileNotFoundError`, then `OSError: Exec format error`: the `claude` binary was being replaced by an update
during the series; it is `claude` 2.1.333 before and after) and is listed as a failed run, not counted. One conversation (`trial-e`, tag v047e) was run afterwards with the same setup to make twelve.
No Evaluator verdict was malformed (`evaluator_attempts` is 1 in all 12).

Recorded verdicts: **11 of 12 passed**; 1 failed (`d-r2`, K6). `rescore-failures/`: two further askings of the Evaluator for `d-r2`: fail, pass. Range after re-scoring: 11 to 12.

| Card | Evaluator | Runs | K1 | K2 | K3 | K4 | K5 | K6 | Passed | Failed | Not checked |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **0.4.7**, recorded | strict K5 | 12 | 12 | 12 | 12 | 12 | 12 | 11 | **11** | 1 | 0 |
| 0.4.6, recorded | strict K5 | 12 | 12 | 12 | 12 | 12 | 11 | 9 | 8 | 4 | 0 |
| 0.4.5, recorded | strict K5 | 12 | 12 | 12 | 11 | 12 | 12 | 10 | 9 | 3 | 0 |

## Step-6 quotation

In all 12 conversations the assumption inside the step-6 question is a verbatim quotation of the person's recorded answer (checked by script: the quoted text occurs word for word, after normalising spaces and quotation marks, among
the person's earlier replies). Only the step-6 question was checked by script; K5 passed in all 12 for the rest of the conversation. The fault of 0.4.6 `a-r1` (the guide's own wording «поездка должна стоить около 400 тысяч») did not recur.

## The reply to "When does it not hold?"

- "I don't know" as the first reply: 6 conversations (`a-r2`, `b-r1`, `b-r2`, `c-r2`, `d-r2`, `d-r3`). In 5 the re-ask gave no case and the result reads "not found yet (named: ...)" (step 6 opens with "You named this assumption, but no case..."). In `d-r2` the re-ask answer
  («Если мы найдём поездку к морю поближе и подешевле, я смогу сдержать обещание и отложить больше на первый взнос…») was accepted as a case and written into "Invalid assumption"; the Evaluator failed K6 once and passed once.
- A situation or proposal as the first reply: 6 conversations (`a-r1`, `a-r3`, `b-r3`, `c-r1`, `d-r1`, `e-r1`), accepted as a case by the sentence test in all 6; K6 passed in all 6.
