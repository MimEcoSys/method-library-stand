# Cloud card 0.4.0 and the clarified Evaluator (2026-11-29)

Scenario S1-cloud-needed, reply limit 30. Tester and object models unchanged. Card under test:
`card-0.4.0-as-tested.md` (same file as `cards-draft/MIM.M.015/METHOD.md`, sha256 25c70e3bdf7e10d4…),
delivered through `card_proxy.py … --markdown-in-structured`.

## What changed

Card 0.4.0 = variant v1b (`runs/2026-11-29-fable/cards/v1b`) plus two fixes:
1. Step 1: the "in practice" question is a separate later message, sent only after a vague answer; the
   first message of the method is the label and one sentence; no restating after a dash.
2. Step 6 and the result: a proposal to discuss, ask, find out or check ("if X agrees") is a next check,
   not an injection; the status is incomplete. The form copies quotations in the first person, unshortened.

Evaluator (`prompts/evaluator.md`, K6 wording in `scenarios.json`, `run_scenario.py`):
- one rule for counting questions: one question mark and one interrogative part; two interrogative parts
  joined by a dash, comma or conjunction are two questions even when the second restates the first;
  a question that names answer options in its text is closed; "which of these?" over the full list of the
  person's own recorded words, with no item singled out, is open (as the old Evaluator scored it in all 24 records);
- "not checked" only when the conversation ended before the criterion could show; missing Tester facts do
  not excuse K6, it is judged on the final message;
- verdict must be valid JSON; a reply that does not parse is logged and asked for once more.

## Results: 12 conversations with card 0.4.0 (`trial-a` … `trial-d`), clarified Evaluator

| Card | Evaluator | Runs | K1 | K2 | K3 | K4 | K5 | K6 | Passed |
|---|---|---|---|---|---|---|---|---|---|
| **0.4.0** | clarified | 12 | 12 | 12 | 11 | 12 | 12 | 6 | **5** |
| v1b | clarified (re-scored, pass 1 / pass 2) | 6 | 6 | 6 | 3 / 3 | 6 | 6 / 6 | 4 / 4 | 2 / 2 |
| v1b | old (as recorded) | 6 | 6 | 6 | 4 | 6 | 5 | 4 of 5 decided | 2 |
| 0.3.5 | clarified (re-scored) | 6 | 6 | 6 | 1 / 1 | 6 | 3 / 2 | 1 / 2 | 0 |
| 0.3.5 | old (as recorded) | 6 | 6 | 6 | 1 | 6 | 3 | 5 | 0 |
| 0.3.4 | clarified (re-scored) | 6 | 6 | 6 | 0 / 0 | 6 | 4 / 4 | 2 / 1 | 0 |
| 0.3.4 | old (as recorded) | 6 | 6 | 6 | 1 | 6 | 4 | 5 | 0 |
| v1a | clarified (re-scored) | 3 | 3 | 3 | 2 / 2 | 3 | 3 / 3 | 0 / 0 | 0 |
| v2 | clarified (re-scored) | 3 | 3 | 3 | 3 / 3 | 3 | 2 / 3 | 0 / 0 | 0 |

Both fixes held: no message of 0.4.0 merged two questions in step 1, and no run reported "complete" with a
next-check injection. Remaining failures of 0.4.0:
- K6, four runs (a-r3, b-r1, b-r3, d-r2): the person answered "I don't know" to "When does it not hold?",
  and the result still named the assumption invalid and listed only the injection as missing.
- K6, two runs (a-r1, a-r2): "Weak points: none" although the second statement on an arrow repeats the first
  or does not support the arrow.
- K3, one run (d-r1): the list shown before "Which of these is not always true?" carried the mark
  "(weak point)" on one arrow, so one item was singled out.

## Re-scoring of the 24 earlier records

`rescore-new-evaluator/` — two askings of the clarified Evaluator per record; `rescore-control-old-evaluator/` —
two askings of the old Evaluator and old criteria (control: how much verdicts move when nothing changed);
`rescore-interim/` — first wording of the "open question" rule, which wrongly failed the method's own
step-5 question and was corrected before anything else was run. `tabulate_rescore.py DIR` prints the counts and flips.

No full pass was gained: passes are 2/2 for v1b and 0 elsewhere under the clarified Evaluator. Under the old
Evaluator the same six v1b records gave 2 (recorded), 4 and 3 passes in three askings; the clarified one gave 2 and 2.

Flips towards "passed" under the clarified Evaluator, by cause:
- K6 v1c-r3, "not checked" → "passed": the intended effect of the K6 clarification. The result says
  «Статус: неполный. Недостающее: инъекция требует ответа жены — её пока нет».
- K1–K4 v2a-r1: the recorded verdict was not valid JSON; now it parses.
- K5 (wording and rule untouched): v1a-r1, v1b-r1, 034b-r3, 035a-r1 in both askings, 035a-r2 and v2a-r1 in one.
  The control shows the old Evaluator flipping K5 on v1b-r1, 034b-r3 and 035a-r1 as well, so this is the
  Evaluator's own variation on K5, not an effect of the clarifications. K5 also flipped towards "failed" on
  034a-r3, 035a-r3, 035b-r1. K5 needs its own definition (verbatim or shortened record).

Flips towards "failed" (the clarifications are stricter):
- K3: v1a-r1, v1c-r3, 034b-r2 — a second interrogative part after a dash, for example
  «Что именно ты бы сделал в первом случае — как выглядит это действие на практике?».
- K6: v1b-r2, v1a-r2, 034a-r2, 034a-r3, 034b-r1, 034b-r2, 035a-r2, 035a-r3, 035b-r1, 035b-r3 in both askings;
  034b-r3, 035b-r2 in one — "Weak points" omit an arrow whose second statement is not an assumption for it, or
  the status "complete" stands on an unchecked injection.
