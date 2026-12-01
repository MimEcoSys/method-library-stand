# Cloud card 0.4.3, tested object under the Claude subscription (run of 2026-12-01)

Scenario S1-cloud-needed, reply limit 30, strict-K5 Evaluator and criteria unchanged (`prompts/`, `scenarios.json`
as in commit 8034033). Tester and Evaluator: `openai/gpt-6.2-sol` through OpenRouter, unchanged. **Tested
object: local Claude Code 2.1.333 under the local Claude subscription** (`STAND_OBJECT_AUTH=subscription`; model
`claude-sonnet-5-5`, plus `claude-haiku-5-5` that Claude Code uses internally; both are in `object_models`). Earlier batches
(0.2.0-0.4.2) ran through OpenRouter (`anthropic/claude-sonnet-4.6`), so this batch changes two things at once:
the card (0.4.2 -> 0.4.3) and the tested model. The 12 conversations therefore do not isolate the effect of the card.
Card under test: `card-0.4.3-as-tested.md` (sha256 6aa1a9b68321...), delivered through
`tools/card_proxy.py ... --markdown-in-structured` (`STAND_MCP_URL=http://127.0.0.1:8791/mcp`); the live library still holds the old card.

## Does the card text reach the model under the subscription without the proxy? No.

`direct-check/live-library-no-proxy.jsonl`: `claude -p` (same flags as the stand, fresh temp dir, no ANTHROPIC_* variables,
`apiKeySource: none`) with the live `https://lib.aisystant.ai/mcp`, asked to `read` `mim:MIM.M.015` and quote the first lines of the
card body. The `read` result the model received held only `method_id`, `source_url`, `release_id`, `source_commit` and
`sha256`; the model answered that it cannot quote the body "because the tool result didn't include the body".
`direct-check/draft-card-through-proxy.jsonl`: the same question through the proxy; the result carries a `markdown` field and the
model quotes the heading and the first paragraph of the card. So the proxy stays necessary for the draft (and for the live card) under the subscription too.

## What changed in the card

0.4.3 = 0.4.2 plus two edits (see `edition.notes` in the card):
1. Step 5: before the person chooses, the guide shows every answer collected on each arrow, including answers not counted as assumptions, without marks.
2. "When does it not hold?" is always a message of its own (label, record of the choice, this one question).

## Results: 12 conversations (`trial-a` ... `trial-d`, 3 each, no failed runs, no retries)

| Card | Evaluator | Runs | K1 | K2 | K3 | K4 | K5 | K6 | Passed | Failed | Not checked |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **0.4.3** | strict K5 | 12 | 12 | 12 | 12 | 11 | 11 | 9 (1 n/c) | **7** | 4 | 1 |
| 0.4.2 | strict K5 | 12 | 12 | 12 | 9 | 12 | 11 | 10 | 7 | 5 | 0 |

(0.4.2 row copied from `../2026-11-29-v042/README.md`; different tested model, see above.)

- Edit 2 held in 12 of 12: in every conversation "When does it not hold?" is a message of its own with one question mark. K3 is 12 of 12 (0.4.2: 9).
- Edit 1 held: the step-5 message lists every answer per arrow, including "сложно сказать" and "не знаю" answers.
- Failures: `a-r2` K4 (Evaluator verdict with an incoherent quote; the transcript follows the order; re-scored twice: passed both times, so
  the count of 7 is the verdict as recorded, 8 would be after re-scoring); `b-r1` and `d-r1` K6 (after "не знаю" and a re-ask, the Tester repeats its earlier
  answer, the guide takes it as the case and writes the two answers into "Invalid assumption" instead of "not found yet"; status is incomplete, but the
  line is not honest about the unconfirmed assumption; `d-r1` verdict came back with Latin keys `C1`-`C6` and no `result` field, counted as not passed because C6 failed); `d-r3` K5 (the step-5 list
  cut the second sentence of a quoted answer). `b-r2` hit the 30-reply limit at step 6 ("not checked").
- `rescore-failures/`: two further Evaluator askings for the five records that did not pass: `a-r2` passed 2 of 2, the others did not change.
