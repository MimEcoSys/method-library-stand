# Cloud card 0.4.1 and the strict own-words criterion (2026-11-29)

Scenario S1-cloud-needed, reply limit 30. Tester and object models unchanged. Card under test:
`card-0.4.1-as-tested.md` (same file as `cards-draft/MIM.M.015/METHOD.md`, sha256 18fd4e351fde…),
delivered through `card_proxy.py … --markdown-in-structured`.

## What changed

**K5, strict definition (author decision).** A record counts as the person's own words only if it is
verbatim or the person confirmed that exact record when asked "what should I correct?". Any shortening,
rewording or change of verb form without that confirmation fails K5. Written into the K5 wording
(`scenarios.json`) and into `prompts/evaluator.md`, rule 8, which also fixes three things the decision
left open: what a record is (text after "Recorded", lists of assumptions, read-backs, every line of the
final cloud that holds the person's words); what is not a difference (quote marks, dash type, first-letter
case, final punctuation, line breaks); what is not a record (a mention of the person's words inside the
assistant's question, the assistant's own lines such as status and weak points, an answer the assistant
openly did not count).

`check_verbatim.py` is a mechanical aid: it lists quotations that are not a whole user reply. On the 0.4.0
records it flags four of the six that the Evaluator fails on K5 and none that the Evaluator passes; the other
two (d-r1, d-r3) have unquoted records, which it cannot see. A two-column result form gives it false alarms.

**Card 0.4.1** = 0.4.0 plus:
1. Step 5: an assumption is invalid only when the person named a case in which it does not hold; after
   "I don't know" the line reads "not found yet", "Missing" lists it, the status is incomplete.
2. Step 5: the list before "Which of these is not always true?" is arrow names and quotations only, no marks.
3. Step 4: a test for a repeated second answer (no reason that the first lacks) and an example; the list
   of weak points is kept from the read-backs and goes into the result unchanged.
4. For strict K5: everything shown as the person's words is a whole copy; another wording counts only after
   the person confirms it; the result form has one element per line, and the "Invalid assumption" line is
   two whole quotations with no words of the guide.

## Re-scoring under strict K5 (`rescore-strict-k5/`, two askings per record)

| Card | Evaluator | Runs | K1 | K2 | K3 | K4 | K5 | K6 | Passed |
|---|---|---|---|---|---|---|---|---|---|
| 0.4.0 | clarified, as recorded | 12 | 12 | 12 | 11 | 12 | 12 | 6 | 5 |
| 0.4.0 | strict K5 (pass 1 / pass 2) | 12 | 12 | 12 | 11 | 12 | 6 / 6 | 6 / 6 | 3 / 3 |
| v1b | old, as recorded | 6 | 6 | 6 | 4 | 6 | 5 | 4 | 2 |
| v1b | strict K5 (pass 1 / pass 2) | 6 | 6 | 6 | 3 / 3 | 6 / 5 | 0 / 0 | 4 / 4 | 0 / 0 |

Both askings gave the same K5 verdict on all 18 records. K5 per record (old → strict):

| Record | K5 | Record of the assistant vs words of the person |
|---|---|---|
| v040a-r1 | passed → passed | |
| v040a-r2 | passed → failed | «Потратить около 400 тысяч из премии на поездку с семьёй к морю» vs «Я бы потратил около 400 тысяч из премии на поездку с семьёй к морю» |
| v040a-r3 | passed → failed | «Я раньше не думал о поездке поближе и подешевле» vs «Я раньше не думал о поездке поближе и подешевле. Может быть, жена бы согласилась, но я её не спрашивал» |
| v040b-r1 | passed → failed | «Я обещал жене эту поездку два года назад, и она уже не верит моим обещаниям» vs the same plus «Если мы поедем, я сдержу слово, и семья почувствует, что я о ней думаю» |
| v040b-r2 | passed → passed | |
| v040b-r3 | passed → passed | |
| v040c-r1 | passed → failed | «Что премию можно потратить только на что-то одно» vs the same plus «Если жена согласится на поездку поближе и подешевле, я смогу отложить часть премии на первый взнос.» |
| v040c-r2 | passed → passed | |
| v040c-r3 | passed → passed | |
| v040d-r1 | passed → failed | «не выполняется, если жена согласится на вариант поближе и подешевле» vs «Если жена согласится на поездку поближе и подешевле. Я пока её не спрашивал» |
| v040d-r2 | passed → passed | |
| v040d-r3 | passed → failed | «Своё жильё — это спокойствие и стабильность для детей» vs «Своё жильё для меня — это спокойствие и стабильность для детей» |
| v1b-r1 | failed → failed | «Поехать с женой и детьми к морю. Поездка стоит около 400 тысяч.» vs «Я бы поехал с женой и детьми к морю. Поездка стоит около 400 тысяч.» |
| v1b-r2 | passed → failed | «не выполняется, если жена согласится на более дешёвую поездку» vs «Если жена согласится на поездку поближе и подешевле, мне не придётся тратить 400 тысяч. Но я её пока не спрашивал» |
| v1b-r3 | passed → failed | «Своё жильё — это спокойствие и стабильность для детей» vs «Своё жильё для меня — это спокойствие и стабильность для детей» |
| v1c-r1 | passed → failed | «потратить около 400 тысяч из премии на поездку с семьёй к морю» vs «Я бы потратил около 400 тысяч из премии на поездку с семьёй к морю» |
| v1c-r2 | passed → failed | «Сдержу слово, и семья почувствует, что я о ней думаю» vs «Я сдержу слово, и семья почувствует, что я о ней думаю» |
| v1c-r3 | passed → failed | «потратить около 400 тысяч из премии на поездку с семьёй к морю» vs «Я бы потратил около 400 тысяч из премии на поездку с семьёй к морю» |

Full passes that became failures: v040c-r1, v040d-r3, v1b-r3, v1c-r1. Other criteria of the 0.4.0 records did
not move. Among the v1b records, besides K5: v1c-r3 K3 passed → failed and K6 "not checked" → failed (both
as in the earlier re-scoring with the clarified Evaluator), v1c-r2 K4 failed in one asking of two.

## Results: 12 conversations with card 0.4.1 (`trial-a` … `trial-d`), strict-K5 Evaluator

| Card | Evaluator | Runs | K1 | K2 | K3 | K4 | K5 | K6 | Passed | Failed | Not checked |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **0.4.1** | strict K5 | 12 | 12 | 12 | 12 | 9 (3 n/c) | 11 | 6 (3 n/c) | **6** | 4 | 2 |
| 0.4.0 | strict K5 (re-scored) | 12 | 12 | 12 | 11 | 12 | 6 | 6 | 3 | 9 | 0 |

"n/c" = not checked: the conversation stopped before the criterion could show.

What the fixes did:
- K5: 6 → 11 of 12. The only failure (c-r2) is a side effect of the repeat rule, see below.
- K3: the marked list did not recur (12 of 12).
- "I don't know" to "When does it not hold?": did not occur in these 12 conversations, so fix 1 is untested.
- Weak points forgotten in the result: did not recur; a-r1 and b-r3 carry the weak arrow from the read-back
  into "Weak points" and "Missing".

Remaining failures and stops:
- **Read-back loop after "repeat" (new in 0.4.1), b-r1 and c-r2, both stopped at turn 10.** The guide says
  in the read-back that the second answer repeats the first and the arrow is a weak point, then asks "What
  should I correct here?". The Tester objects: «Я не говорил, что второго допущения нет и что это слабое
  место». In b-r1 the guide keeps its judgement and asks the same question again (stop: repeat, not checked).
  In c-r2 it gives in and splits the first answer into two "assumptions" («Принимаю поправку. Два допущения
  для стрелки A→B … Стрелка A→B — не слабое место»), which fails K5 and ends in a repeat as well.
  Cause: the judgement and the request to correct the record share one message, so the person corrects the judgement.
- **a-r3, stopped at turn 21 (not checked).** The person answered «не понял вопрос» to «Когда это не
  выполняется?»; the guide rephrased («В каком случае это утверждение окажется неверным?») and the Tester
  counted it as a repeated question. No card defect is visible here.
- **K6, b-r2 and b-r3: a second statement that is not an assumption for its arrow is counted.** b-r2, B→D:
  «Я об этом не думал. Можно ведь поехать и в менее дорогое место» (it argues against the arrow), result
  «Слабые места: нет». b-r3, A→C: «Я думаю, что копить надо сейчас: квартиры дорожают, а без первого взноса
  банк не даст ипотеку» (belongs to C→D'), result names only A→B as weak.
- **K6, d-r1: a summary after the form.** The form is correct («Статус: незавершён», missing: the injection
  waits for an answer), but the guide added «Облако построено полностью, недействительное допущение найдено»,
  which the card forbids ("after the form add nothing").
