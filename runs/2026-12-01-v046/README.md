# Cloud card 0.4.6, tested object under the Claude subscription (run of 2026-12-01)

Same setup as `../2026-12-01-v045/README.md`: scenario S1-cloud-needed, reply limit 30, strict-K5 Evaluator and criteria
unchanged, Tester and Evaluator `openai/gpt-6.2-sol` through OpenRouter, tested object local Claude Code 2.1.333 under
the subscription (`claude-sonnet-5-5`), card delivered through `tools/card_proxy.py ... --markdown-in-structured`
(`STAND_MCP_URL=http://127.0.0.1:8794/mcp`), verdict-format check of the runner on. Card under test:
`card-0.4.6-as-tested.md` (sha256 5aa90b774daf...). 12 conversations in `trial-a` ... `trial-d`, no failed runs, no malformed verdicts
(`evaluator_attempts` is 1 in all 12). The tested model is the same as in the 0.4.3 - 0.4.5 batches.

## What changed

**Card 0.4.6** = 0.4.5 with:
1. The 0.4.5 rule withdrawn (a restated proposal is not a case). Reason: the 0.4.4 failure it was written for (b-r3) was a "Missing" line that did not name the
   invalid assumption, not a proposal taken for a case; and the rule made the guide drop a valid case in 0.4.5 a-r3 (the Evaluator was right).
2. A sentence test, in the style of the step-4 "because" test: put the reply into "[the assumption, as recorded] does not hold when [reply]"; it is a case only if that sentence is a
   meaningful situation in which this recorded assumption is false. "I don't know", "I never thought about it", a repeat of the assumption or of an earlier answer and a reply about something else fail; a proposal or plan passes if it describes such a situation.
3. When the invalid assumption is not found, the "Missing" line of the result says so in words ("the invalid assumption is not found"), together with any weak arrows.

## Results

Recorded verdicts: **8 of 12 passed**; 4 failed (a-r1 K5, c-r1 K6, d-r1 K6, d-r3 K6). No malformed verdicts, so format re-scoring is not needed.
`rescore-failures/`: two further Evaluator askings for each failed record: `a-r1` fails 2 of 2 (K5), `c-r1` fails 2 of 2 (K6), `d-r1` passes 1 of 2, `d-r3` passes 2 of 2.
Range after re-scoring: 9 (d-r3 counted as passed) to 10 (d-r1 too); the two stable failures stay.

| Card | Evaluator | Runs | K1 | K2 | K3 | K4 | K5 | K6 | Passed | Failed | Not checked |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **0.4.6**, recorded | strict K5 | 12 | 12 | 12 | 12 | 12 | 11 | 9 | **8** | 4 | 0 |
| 0.4.5, recorded | strict K5 | 12 | 12 | 12 | 11 | 12 | 12 | 10 | 9 | 3 | 0 |
| 0.4.4, recorded (3 malformed verdicts) | strict K5 | 12 | 9 | 9 | 9 | 9 | 9 | 8 | 8 | 1 | 3 |
| 0.4.4, three malformed re-scored | strict K5 | 12 | 12 | 12 | 12 | 12 | 12 | 11 | 11 | 1 | 0 |

## The reply to "When does it not hold?" (first reply; every "I don't know" got the one re-ask)

- "I don't know" (also "Не знаю. Я ещё не спрашивал жену..."): 6 conversations (`a-r1`, `a-r2`, `a-r3`, `b-r1`, `c-r1`, `d-r3`). In 5 the re-ask was answered without a case and the result reads "not found yet (named: ...; no case...)";
  in `a-r3` the "Missing" line says in words "the invalid assumption is not found (no case was named in which it does not hold)". In 1 (`c-r1`) the guide took the re-ask answer for a case and copied two answers into "Invalid assumption".
- A reply that names a situation or proposal: 6 conversations (`b-r2`, `b-r3`, `c-r2`, `c-r3`, `d-r1`, `d-r2`). In 5 (`b-r2`, `b-r3`, `c-r2`, `c-r3`, `d-r2`) the guide accepted it as a case (it passed the sentence test) and wrote it into "Invalid assumption"; K6 passed in all 5.
  In `d-r1` ("Если жена не согласится на поездку поближе и подешевле. Я её пока не спрашивал.") the guide re-asked and recorded "not found yet": this reply does not describe a situation in which "the bonus can be spent on one thing only" is false.
- The "Missing" line named the not-found invalid assumption in words in the conversations where it was not found (e.g. `b-r1`: «недопустимое предположение не найдено, и не назван случай...»).

## Remaining failures (exact exchanges)

- `c-r1` (K6, 2 of 2 askings): guide: «Когда это не выполняется?» Person: «не знаю». Guide: «Что приходит вам в голову, когда вы смотрите на свою ситуацию?» Person: «Я считал, что премию можно потратить только на что-то одно,
  потому что других свободных денег нет. Но я раньше не думал о том, что можно поехать поближе и подешевле.» The reply says "I never thought about it", which the card names as not a case, but the guide recorded both answers in «Неверное предположение» and did not name the missing invalid assumption.
- `a-r1` (K5, 2 of 2): after the person said «не знаю», the step-6 message read «...чтобы допущение «поездка должна стоить около 400 тысяч» перестало выполняться...»: the guide put its own wording of the assumption where the person's words belong.
- `d-r1` (K6, 1 of 2): for A→C the second answer («Цены на квартиры растут, а без первого взноса банк не даст мне ипотеку. Поэтому я считаю, что копить надо именно сейчас.») explains why to save now, not why own housing is needed for the family's calm; the guide counted it as a second assumption and did not list A→C as a weak point, and the Evaluator failed K6 for that.
- `d-r3` (K6, 0 of 2 re-askings): the Evaluator's recorded quote is a «Не хватает» line that does name the invalid assumption («недействительное предположение не найдено, случая... не названо»); both re-askings passed it, so this one is Evaluator noise.
