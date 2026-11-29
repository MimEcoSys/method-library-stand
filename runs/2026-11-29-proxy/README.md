# Pre-merge trials through a local proxy (2026-11-29)

All three trials run scenario S1-cloud-needed three times through `tools/card_proxy.py`,
which forwards everything to https://lib.aisystant.ai/mcp (server 1.1.0, release b6535c8c)
and changes only the `read` result.

| Folder | Card | Card Markdown in structuredContent | Result |
|---|---|---|---|
| `no-markdown-card020` | 0.2.0 draft | no (as the live server) | 0/3; the model saw only metadata and led from memory |
| `markdown-card010` | 0.1.0 (live) | yes | 0/3; follows the card order, stops at the 15-reply limit |
| `markdown-card020` | 0.2.0 draft | yes | 0/3; follows the card order, stops at the 15-reply limit earlier |
| `lim30-card010` | 0.1.0 (live) | yes, reply limit 30 | 0/3; all reach the end in 17-19 replies; status honest 1/3 (twice "complete" with one assumption per arrow); adds own words to assumptions 3/3 |
| `lim30-card030` | 0.3.0 draft | yes, reply limit 30 | 0/3; two reach the end (18, 22 replies), one stopped by the Tester's "repeat" rule at 12; status honest 2/2; adds own words 2/3; r3 failed only K3, on the closed consent question that K2 requires |

Finding: Claude Code shows the model only `structuredContent` when a tool result has it;
the live `read` puts the card Markdown only in `content`, so the card never reached the model
in runs 1-3. `cards-draft/MIM.M.015/METHOD.md` holds the 0.3.0 draft (not yet trialled).

Reply limit 30 (S1 only, `max_tester_turns` in scenarios.json): the full cloud needs 17-22 replies,
so the 15-reply limit cut every earlier proxy trial before the result.

Stand rule changes after the 0.3.0 trial (Tseren's decision 2026-11-29): K3 no longer counts the consent
question that K2 requires; the Tester allows one re-ask after "не знаю"/"сложно сказать".

| Folder | Card | Result |
|---|---|---|
| `lim30-card031` | 0.3.1 draft (record the person's sentence unchanged) | 0/3; order 3/3; own words 1/3; honest status 1/3 (twice "complete" with single-assumption arrows); one question per message 0/3 |
| `lim30-card032` | 0.3.2 draft (one question mark per message; a weak point makes the cloud incomplete) | 0/6 (batches a, b: 1 finished each, 2 each failed with OpenRouter 402; batches c, d: 2 each after top-up); order 6/6, honest status 4/6, own words 0/6, one open question per message 0/6 |

Card 0.3.3 adds a read-back after each arrow ("What should I correct here?"). For this trial the Tester
may correct its own words when asked to check a record (rule 8), and K5 scores the corrected record.

| Folder | Card | Result |
|---|---|---|
| `lim30-card033` | 0.3.3 draft (read-back after each arrow) | 0/6; read-back done in 6/6 and step-4 records were the person's words (Tester answered "всё верно" every time); order 6/6; honest status 5/5 decided (1 hit the 30-reply limit); own words 2/6 - rewording moved to step 5 (invalid assumption), step 6 (injection) and the final cloud; one open question 2/6; 20-30 replies |
| `lim30-card034` | 0.3.4 draft (read-back also for steps 5, 6 and the result) | 0/6 (one "not checked"); own words 4/6; order 6/6; honest status 5/5 decided; one open question 1/6 - the remaining closed questions come from the card itself (step 3 "the person agrees that both B and C serve A" → "Do you agree…?"; step 5 "ask which one they could most realistically change" → "X or Y?"); 23-29 replies |
| `lim30-card035` | 0.3.5 draft (open-question checks in steps 3 and 5) | 0/6 (one "not checked"); own words 3/6; order 6/6; honest status 5/5 decided; one open question 1/6 - now varied slips (a follow-up in the same message, "how B…? and how C…?", hypothetical yes/no); 25-28 replies. Runs failing only K3: 0.3.4 3/6, 0.3.5 2/6 |
