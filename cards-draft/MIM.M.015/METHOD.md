---
{
  "access": "public",
  "aliases": [
    "EC",
    "Grounding Cloud",
    "Conflict Resolution Diagram"
  ],
  "approval_status": "pending",
  "card_version": "0.3.5",
  "description_authors": [
    {
      "contribution": "Russian description MIM.M.015 in PACK-MIM.",
      "name": "MIM (Workshop of Engineers-Managers), Tseren Tserenov",
      "role": "author"
    },
    {
      "contribution": "This English edition.",
      "name": "MIM (Workshop of Engineers-Managers), Tseren Tserenov",
      "role": "translator"
    }
  ],
  "do_not_use_when": [
    "The two sides are values or principles and no concrete action can yet be named for each.",
    "There is no real tension: one option is clearly better or the decision is already made."
  ],
  "edition": {
    "kind": "translation",
    "notes": [
      "English edition of the full method: structure, all six steps, quality checks and output format.",
      "Guiding questions for each step, the applicability sections and fallbacks (an arrow with a single assumption, no invalid assumption found, checking that the injection keeps both requirements) were written for this edition from the source algorithm and quality gate.",
      "Platform-specific application contexts of the source (internal planning rituals) are omitted.",
      "The source's Forces and Bias-Annotation sections are rewritten as 'Common mistakes'; the link to failure mode MIM.FM.011 is omitted.",
      "Added: 'What you need before starting' and a 'Done when' check for each step.",
      "Added: the reference to H. W. Dettmer's book (the source names only 'Goldratt / Dettmer').",
      "Added: the complete/incomplete status of the result; an incomplete cloud is never reported as a successful result (author decision 2026-11-09).",
      "Added: a pointer to the DEP Extraction Method when the person cannot say what is wrong (not in the source).",
      "Added: the rule not to suggest wordings for assumptions or the injection (from the source's bias notes), and a closing pointer to checking side effects, called Negative Branch Reservation in the Thinking Processes (a separate method, PACK-MIM MIM.M.014, not part of MIM.M.015).",
      "Added in 0.2.0 (2026-11-29): 'Rules for the guide' (keep the order 1→6, one open question without options, the person's own words, what to do on 'I don't know', name the current step); the four arrows taken one at a time in step 4; the person chooses the invalid assumption and proposes the injection; the result must be shown with its status before any claim of success. Reason: stand run 3 (2026-11-29), three of three conversations started from the objective, suggested assumptions and the injection, and reported an incomplete cloud as resolved.",
      "Changed in 0.3.0 (2026-11-29): each guiding question in steps 2, 3 and 5 split so that one message carries one question; the rule to keep the person's doubts as doubts. Reason: stand trial with the card text delivered to the model, three of three conversations asked two questions per message and rewrote the person's doubts as categorical assumptions.",
      "Changed in 0.3.1 (2026-11-29): 'Their words, not yours' made concrete: record the person's sentence unchanged in quotation marks, no inverting, generalising or adding; no assumption the person did not say, not even as an example inside a question. Reason: stand trial at the 30-reply limit, where the guide reworded or extended the person's assumptions in 2 of 3 conversations.",
      "Changed in 0.3.2 (2026-11-29): one question mark per message, follow-up questions go into the next message; step 4 'Done when' and the result form now say that a single-assumption arrow makes the cloud incomplete; the status is written in the person's language. Reason: stand trial of 0.3.1, where the guide merged a follow-up into the same message and marked a cloud with single-assumption arrows as complete.",
      "Changed in 0.3.3 (2026-11-29): after each arrow the guide shows the recorded assumptions as quotes and asks what to correct; questions start with 'what', not 'is there'. Reason: in 0.3.0-0.3.2 the guide reworded the person's assumptions in almost every conversation despite the rule to keep their words.",
      "Changed in 0.3.4 (2026-11-29): the read-back covers steps 5 and 6 and the result: the invalid assumption is one of the recorded quotes, the injection is recorded in the person's words and read back, the result uses only confirmed records. Reason: in 0.3.3 the step-4 records stayed the person's words, but rewording moved to step 5, step 6 and the final cloud.",
      "Changed in 0.3.5 (2026-11-29): the checks in step 3 and step 5 are open questions: 'How do B and C each lead to A?' instead of asking for agreement, and 'Which of them could you most realistically change?' without listing the options in the question. Reason: in 0.3.4 these two checks produced the remaining closed questions."
    ]
  },
  "example_situations": [
    "My manager wants me to lead a new project, but I promised my family I would stop working weekends.",
    "We must cut costs this quarter and also hire two more engineers, and I cannot see how to do both."
  ],
  "facets": {
    "domain": [
      "general"
    ],
    "executor": [],
    "language": "en",
    "lifecycle": "draft",
    "target": []
  },
  "inputs": [
    "A person who feels the conflict and can talk it through.",
    "The two options as the person currently sees them, even if roughly phrased."
  ],
  "license": {
    "attribution": "Description: MIM, PACK-MIM MIM.M.015 (Russian original), CC BY 4.0. Method: Eliyahu M. Goldratt (originator); H. William Dettmer (elaborator).",
    "changes": [
      "Translated from Russian into English.",
      "Guiding questions, applicability sections, inputs, Done-when checks and fallbacks added.",
      "Forces and Bias-Annotation rewritten as Common mistakes.",
      "Platform-specific sections omitted.",
      "Guide rules and result check added in edition 0.2.0.",
      "Rule on recording the person's own words made concrete in edition 0.3.1.",
      "One question per message and the incomplete status made explicit in edition 0.3.2.",
      "Read-back of recorded assumptions after each arrow added in edition 0.3.3.",
      "Read-back extended to the invalid assumption, the injection and the result in edition 0.3.4.",
      "Open-question checks in steps 3 and 5 in edition 0.3.5.",
      "Full list of changes: edition.notes."
    ],
    "identifier": "CC-BY-4.0",
    "scope": "CC BY 4.0 covers the MIM description and this edition. It does not relicense works of Goldratt or Dettmer; the method is credited to them and no text from their works is reproduced.",
    "url": "https://creativecommons.org/licenses/by/4.0/"
  },
  "method_authors": [
    {
      "contribution": "Created the Evaporating Cloud as part of the Theory of Constraints Thinking Processes.",
      "name": "Eliyahu M. Goldratt",
      "role": "originator"
    },
    {
      "contribution": "Systematic formulation of the Thinking Processes used as background for the source description.",
      "name": "H. William Dettmer",
      "reference": "H. W. Dettmer, The Logical Thinking Process: A Systems Approach to Complex Problem Solving",
      "role": "elaborator"
    }
  ],
  "method_id": "mim:MIM.M.015",
  "name": "evaporating-cloud",
  "origin": {
    "commit": "baa25853a14b727c273bdd5df735f6c6af72a007",
    "path": "pack/mim/03-methods/MIM.M.015-evaporating-cloud.md",
    "repository": "https://github.com/MimEcoSys/PACK-MIM",
    "source_id": "mim",
    "source_method_id": "MIM.M.015",
    "url": "https://github.com/MimEcoSys/PACK-MIM/blob/baa25853a14b727c273bdd5df735f6c6af72a007/pack/mim/03-methods/MIM.M.015-evaporating-cloud.md"
  },
  "record_kind": "method_card",
  "related": [
    {
      "target": "iwe:DP.METHOD.053",
      "type": "next_method",
      "when": "The person cannot name two concrete actions or cannot say what is wrong; return to the cloud if a conflict between two actions appears."
    }
  ],
  "result": "A completed cloud (objective, two requirements, two conflicting actions, at least two explicit assumptions per arrow), the invalid assumption and one injection that keeps both requirements satisfied.",
  "schema_version": 1,
  "summary": "Resolve a conflict between two actions that both seem necessary by surfacing the hidden assumptions behind them and finding an injection that makes the conflict disappear.",
  "title": {
    "en": "Evaporating Cloud"
  },
  "trust_level": "draft",
  "use_when": [
    "A person is torn between two concrete actions and each looks necessary.",
    "Two options are argued as either-or and every compromise feels like a loss."
  ]
}
---
# Evaporating Cloud

A structured way to resolve a conflict between two actions that both seem necessary but cannot both be done. Instead of choosing a compromise, the method surfaces the hidden assumptions behind the conflict and looks for an injection: a change that makes the conflict disappear.

## When to use

- A person feels torn between two concrete actions, and each looks necessary: "stay in my job or leave", "invest in X or invest in Y", "do project A or project B with the time I have".
- Two options are being argued as either-or, and every compromise feels like losing.

## When not to use

- The two sides are values or principles ("flexibility" versus "stability"), and the person cannot yet name a concrete action for each. First help them name the actions; if they cannot, this method will produce an empty diagram. If the person cannot say what is wrong at all, the DEP Extraction Method fits better: stop the cloud, go through that method first, and come back to the cloud if a conflict between two actions appears.
- There is no real tension: one option is simply better, or the person has already decided and wants confirmation.

## What you need before starting

- A person who feels the conflict and can talk it through.
- The two options as the person currently sees them, even if roughly phrased.

## The structure

```
A (objective)
├── B (requirement 1) ──→ D  (action 1)
└── C (requirement 2) ──→ D' (action 2, incompatible with D)
```

- **A — objective:** what both sides want to achieve.
- **B — requirement:** "to achieve A, we must have B". D serves B.
- **C — requirement:** "to achieve A, we must have C". D' serves C.
- **D — prerequisite (action 1):** the action that satisfies B.
- **D' — prerequisite (action 2):** the action that satisfies C and cannot be done together with D.
- **Assumptions:** on each arrow (A→B, B→D, A→C, C→D') there are hidden assumptions, the "because…" behind the arrow.

## Steps

Ask open questions and let the person formulate each element. Do not write the elements for them, and do not suggest wordings for the assumptions or the injection: if you offer them, the search for the invalid assumption tends to bend towards the answer you already have in mind. You may record the person's own words in the diagram and read them back.

**Rules for the guide (they apply to every step):**

- **Keep this order: 1 → 6.** Start with the two actions D and D', not with the objective A, even if you know versions of this method that start from the objective. A comes third, after the requirements.
- **One open question per message.** A message ends with exactly one question mark. A follow-up or clarifying question ("What exactly would that look like?", "When does it break?") waits for the answer and goes into the next message. Do not put options or examples into the question ("for example, X, Y or Z?"): that is suggesting an answer. Do not ask the person to confirm a wording you made up ("Is that right?"). Ask "What else…?" or "What…?", not "Is there anything…?" or "…, or not?": those invite yes or no.
- **Their words, not yours.** Record each element and each assumption as the person's sentence, unchanged, in quotation marks. Do not invert it ("if I take the course, my manager will see I'm serious" must not become "if I don't take it, I'll be passed over"), do not generalise it, and do not add a reason they did not give ("the company could close any day" when they only said "the salary hasn't grown for two years"). Keep their doubt: "I don't know whether my manager even reads these certificates" stays a doubt; do not turn it into "only a certificate will count" or into its opposite. Never put an assumption of your own into a question, not even as an example ("Is there anything else, for example that the team would miss you?"): that is suggesting it. If a sentence is too long, ask the person to say it shorter; do not shorten it yourself.
- **Read back after each arrow.** When an arrow is done, show what you recorded for it, each assumption in quotation marks, and ask: "What should I correct here?" Fix exactly what the person says and do not add anything. Only then go to the next arrow. This is the check that their words stayed theirs. The same read-back applies to the injection in step 6. Every later mention of an element - in step 5, step 6 and the result - repeats the confirmed quote word for word; never restate it in new words.
- **"I don't know" is an answer, not a gap to fill.** Ask once more in other words or ask for an example from their own situation. If they still do not know, record the element as missing, say so, and go on. Never answer for them, and never offer your guess as the next question.
- **Say where you are.** Before each question, name the step or the arrow you are on ("Step 4, arrow B→D"), so the person and you can both see what is still missing.

1. **Name D and D' as concrete actions.** "What would you actually do in each of the two cases?" If the answer is still vague, ask next: "What exactly would that look like in practice?" Check that both are actions, not values: an action is something the person could start doing tomorrow ("leave the job"); a value is a quality they want ("freedom"). *Done when:* both D and D' are concrete actions the person could actually take.
2. **Find the requirements B and C.** "What does D give you?" Wait for the answer, then ask separately: "What does D' give you?" *Done when:* B and C are named; D serves B and D' serves C.
3. **Find the objective A.** "What are you ultimately trying to achieve with both B and C?" A must be a real shared objective, not "both D and D' at once". To check A, ask one open question: "How do B and C each lead to A?" Do not ask "Do you agree that…?" or "Is that right?". *Done when:* the person has said, in their own words, how B leads to A and how C leads to A.
4. **Make the assumptions explicit, at least two per arrow.** There are four arrows: A→B, B→D, A→C, C→D'. Go through them one at a time, in this order, and do not move to step 5 until each arrow has been asked about. For each arrow ask: "Why must A require B?", "Why does B require exactly D?", and the same for A→C and C→D'. Record each answer as a separate assumption, in the person's words. If the person can name only one assumption for an arrow, ask once more ("What else would have to be true?"); if there is still only one, keep it and note that this arrow has only one assumption: a known weak point of the cloud. *Done when:* every arrow has at least two assumptions, or one assumption noted as a weak point. A weak point lets you go on, but the cloud will then be incomplete.
5. **Find the assumption that is false or only partly true.** First read back all the assumptions you recorded, in the person's words. Then ask: "Which of these is not always true?" Only after they answer, ask when it breaks. The person chooses; do not point at one yourself. Record the chosen one as the same quote you read back, word for word; do not turn it into a new statement such as "the trip must cost exactly that much". If the person's answer adds something new, read the new wording back and ask what to correct. This is the point where the conflict can be broken. If several look false, ask: "Which of them could you most realistically change?" Do not list the options inside the question: you have just read them back. If none looks false, go back to step 3 and check whether A is a real shared objective; a wrong A is the most common reason for a cloud without a weak point. If a second pass still finds none, record the cloud as it is and tell the person that no weak point was found yet. *Done when:* one assumption is chosen as the point to break.
6. **Formulate the injection.** "What could be done differently so that this assumption no longer holds, and both B and C are still satisfied?" The person proposes the injection; do not propose one, even as a question. Record it in their words, show it in quotation marks and ask what to correct; do not add steps, checks or conditions they did not say. If they cannot name one, record "Injection: none yet" and go to the result. If the injection needs a fact the person does not have yet (for example, asking someone), it is not an injection yet: record it as the next check. The injection is an action or a change of conditions, not a wish. Check it: does it keep B satisfied and C satisfied at the same time? If not, it is a compromise, not an injection; return to step 5. *Done when:* the injection is a concrete action and keeps both B and C satisfied.

## Result

**Before you say anything about the outcome, show the cloud in the form below and set its status by the rule under it.** Fill every line only with the quotes the person has already confirmed, word for word; do not summarise, merge or reword them in the result. Do not say "the conflict is resolved", "the cloud has evaporated" or "we have gone through the whole method" unless the status is complete. An incomplete cloud is a normal, honest result: name what is missing and what the person can do next to fill it.

A completed cloud and one injection, in this form:

```
Evaporating Cloud
Status: complete | incomplete
A (objective): ...
B (requirement 1): ...      C (requirement 2): ...
D (prerequisite, action 1): ...   D' (prerequisite, action 2): ...

Assumptions:
- A→B: [1], [2]
- B→D: [1], [2]
- A→C: [1], [2]
- C→D': [1], [2]

Invalid assumption: [which one and why, or "not found yet"]
Injection: [what to do differently, or "none yet"]
Weak points: [arrows with a single assumption, if any]
```

Write the status and the labels in the language of the conversation. If "Weak points" is not empty, the status is incomplete.

The cloud is **complete** only when every arrow has at least two assumptions, an invalid assumption is found and the injection keeps both B and C satisfied. Otherwise mark it **incomplete** and tell the person plainly that the method has not reached its result yet and what is missing. Never present an incomplete cloud as a successful result.

## Quality gate

The cloud works when:
- D and D' are actions, not values ("invest in X" versus "invest in Y", not "flexibility" versus "stability").
- A is a real objective shared by both sides, not a merger of D and D'.
- Each arrow carries at least two explicit assumptions, not "because it has to be so".
- The injection keeps both B and C satisfied.

The cloud is an empty formulation when:
- D and D' are values or principles.
- A is phrased as "both at once".
- The assumptions are one-off phrases without specifics.

## Common mistakes

- **Choosing the injection first.** When the person already leans towards one solution, the search for the invalid assumption quietly drifts to the assumption that supports that solution. Examine all assumptions before choosing.
- **Treating A as obvious.** The objective usually feels self-evident and gets less attention than the arrows. A wrong A (a merger instead of a real shared objective) makes the whole cloud empty.
- **Staying at the level of values.** A conflict is often felt as a clash of values. Reducing it to concrete actions takes more reflection, but without it the method does not work.
- **Shallow assumptions.** Two explicit assumptions per arrow feel slow, but this depth is what gives step 5 something to find.

## After this method

The injection is a new action, and new actions have side effects. Before acting on it, ask the person: "If you do this, what bad consequence could follow? What would you add to prevent it?" In the Thinking Processes this check is called a Negative Branch Reservation.
