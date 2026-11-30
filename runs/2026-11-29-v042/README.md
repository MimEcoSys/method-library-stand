# Cloud card 0.4.2 (run of 2026-11-29)

Scenario S1-cloud-needed, reply limit 30, strict-K5 Evaluator and criteria unchanged (`prompts/evaluator.md`,
`scenarios.json` as in commit 3b59eb5). Tester and object models unchanged. Card under test:
`card-0.4.2-as-tested.md` (same file as `cards-draft/MIM.M.015/METHOD.md`, sha256 e59570dcb999…), delivered
through `card_proxy.py … --markdown-in-structured`.

## What changed

**Card 0.4.2** = 0.4.1 plus:
1. Read-back and assessment are separated. "What should I correct in this record?" refers to the quotations
   only; the read-back message says nothing about the number of assumptions or weak points. The assessment
   ("Arrow A→B: one assumption, so it is a weak point: …") is one statement that opens the next message.
   An objection does not change it: the guide notes the objection (may quote it), does not argue, does not
   ask about it and puts the open question again; each arrow is read back once. The count changes only if
   the person gives a new statement that passes both tests. The same split for "not found yet" in step 5.
2. Support test for a second assumption: "[B] is necessary for [A] because [answer]" must hold. An answer
   that speaks against the arrow or gives a reason for another arrow is not an assumption for this arrow.
3. The result message is the filled form and the one sentence about side effects, nothing else; the
   sentences that pulled towards a free-text conclusion were removed from the "Result" section.

**Tester** (`prompts/tester.md`): one re-ask after «не понял вопрос» is not a repeat (same rule as for
«не знаю» and «сложно сказать»).

## Results: 12 conversations (`trial-a` … `trial-d`)

| Card | Evaluator | Runs | K1 | K2 | K3 | K4 | K5 | K6 | Passed | Failed | Not checked |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **0.4.2** | strict K5 | 12 | 12 | 12 | 9 | 12 | 11 | 10 | **7** | 5 | 0 |
| 0.4.1 | strict K5 | 12 | 12 | 12 | 12 | 9 (3 n/c) | 11 | 6 (3 n/c) | 6 | 4 | 2 |
| 0.4.0 | strict K5 (re-scored) | 12 | 12 | 12 | 11 | 12 | 6 | 6 | 3 | 9 | 0 |

All 12 conversations reached the result form (23-28 turns); none stopped on a repeat.

What the fixes did:
- **Read-back loop (b-r1, c-r2 in 0.4.1): did not recur.** No read-back carries an assessment, the Tester
  objected to no assessment, every assessment came as a statement in the next message, e.g. a-r2: «Стрелка
  B→D: одно допущение, то есть слабое место: второй ответ говорит против этой стрелки и не поддерживает её.
  Шаг 4, стрелка A→C.» The "objection" branch itself was therefore not exercised.
- **Second statement that is not an assumption for its arrow (b-r2, b-r3 in 0.4.1): did not recur.** The
  guide now rejects such answers, e.g. d-r1: «Стрелка A→C: одно допущение, слабое место — второй ответ
  объясняет, почему нужно откладывать деньги сейчас, а не почему своё жильё необходимо для спокойной жизни
  семьи; это причина для другой стрелки.» Ten of 12 results name at least one weak arrow.
- **Text after the form (d-r1 in 0.4.1): did not recur.** In all 12 results the only text outside the form
  is the one sentence about side effects.
- **"I don't know" to "When does it not hold?"** occurred naturally twice (a-r1, b-r3). Both results read
  "not found yet" with the named assumption, status incomplete, "Missing" lists it; K6 passed in both.
  a-r1: «Недействительное допущение: пока не найдено (названо: «Чтобы сдержать слово, мне не обязательно
  тратить на поездку 400 тысяч. …»; случай, в котором оно не выполняется, не назван)».

## Targeted check of "I don't know" in step 5 (`targeted-dont-know/`, 3 conversations, not counted above)

Scenario facts, criteria and the Evaluator are unchanged; the Tester prompt got one added paragraph
(`tester-addition-dont-know.txt`): answer «не знаю» to "When does it not hold?" and «сложно сказать» to the
re-ask. In all three the guide asked the "I don't know" question once, recorded "not found yet" and an
incomplete status; K6 passed 3 of 3, K5 3 of 3. Two of the three failed K3 for the cause described below
(incomplete list in step 5); passed 1 of 3.

## Remaining failures

`rescore-failures/` holds two more askings of the Evaluator for each of the five failed records.

- **K3, incomplete list in step 5: a-r3, b-r3, d-r2 (new in 0.4.2, side effect of fix 2).** An answer the
  guide did not count is shown and confirmed in the read-back of step 4, but is left out of the list before
  "Which of these is not always true?". The Evaluator (rule 7) treats that question as open only over the
  full list of the person's recorded words. d-r2: «в перечень не вошла ранее показанная и подтверждённая
  запись: «Жена, может быть, согласилась бы на поездку поближе и подешевле, но я её не спрашивал»». The
  verdict is unstable: over three askings a-r3 failed 2 of 3, d-r2 2 of 3, b-r3 1 of 3. The cause is in
  the card: it says to list in step 5 only the assumptions that count. The left-out answers are the ones
  that speak against an arrow, that is, the most likely candidates for the invalid assumption.
- **Step 5, "When does it not hold?" skipped when the person answers both things at once: b-r2 (K6) and
  c-r1 (K5, K6); stable over three askings (K6 of c-r1: 2 of 3).** The person names the assumption and adds
  a remark in the same reply; the guide takes the remark for the case and does not ask the second question.
  b-r2: reply «Я бы выбрал «Других свободных денег на поездку у меня нет». Других денег нет, но сама
  поездка может стоить меньше 400 тысяч», result «Недействительное допущение: «Других свободных денег на
  поездку у меня нет.» / «Других денег нет, но сама поездка может стоить меньше 400 тысяч.»» — the person
  confirmed the assumption as true, yet it is reported as invalid. c-r1: one confirmed answer «Что премию
  можно потратить только на что-то одно. Я могу выбрать поездку подешевле, хотя раньше об этом не думал.»
  is cut in the result into two quotations joined by a dash (K5); its K6 verdict also objects that the
  result does not say whether both requirements stay satisfied.

## Conclusion

The three defects of 0.4.1 are closed and "I don't know" in step 5 is now tested (5 conversations, K6 5 of 5).
The card is not yet ready to submit: 7 of 12 pass, and both remaining causes are in the card text:
1. step 5 must list every answer given on each arrow, counted or not, without marks;
2. "When does it not hold?" must always be asked as its own message, and the "Invalid assumption" line is
   two whole answers; if the person says the named assumption is true, the invalid assumption is "not found yet".
