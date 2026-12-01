---
{
  "access": "public",
  "aliases": [
    "EC",
    "Grounding Cloud",
    "Conflict Resolution Diagram"
  ],
  "approval_status": "pending",
  "card_version": "0.4.7",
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
      "Changed in 0.4.0 (2026-11-29): guide rules rewritten as a message shape, a closed question list with a fixed question for 'I don't know', reasons and one example; the step-3 confirmation question and the closing side-effect question removed; in step 1 the clarifying question is a separate later message; an injection that waits for another person's answer or an unknown fact is a next check and leaves the status incomplete. Earlier editions 0.2.0-0.3.5: see the draft history.",
      "Changed in 0.4.1 (2026-11-29): a record is the whole answer word for word, and any other wording counts only after the person confirms it; a second answer that repeats the first leaves the arrow a weak point; the list shown in step 5 carries no marks; an assumption with no case where it fails is 'not found yet'; one element per line in the result form.",
      "Changed in 0.4.2 (2026-11-29): the read-back asks only whether the quotations are right, and the guide's assessment of an arrow is a separate statement that an objection does not change; a second answer counts only if it supports this arrow; the result message is the form and one sentence, nothing else.",
      "Changed in 0.4.3 (2026-12-01): before the person chooses in step 5, the guide shows every answer collected on each arrow, including an answer not counted as an assumption, without marks; the question 'When does it not hold?' is always a message of its own.",
      "Changed in 0.4.4 (2026-12-01): in step 5 an answer to 'When does it not hold?' counts only if it names a case in which the assumption does not hold; 'I don't know', a repeat of an earlier answer and 'I never thought about it' are not a case, also after the one re-ask, and then the invalid assumption is 'not found yet' and those answers never enter the 'Invalid assumption' line; every quotation in the step-5 list is copied in full.",
      "Changed in 0.4.5 (2026-12-01): in step 5 a reply to 'When does it not hold?' that restates or develops the person's own proposal or plan is not a case, also after the one re-ask; the invalid assumption is then 'not found yet' and the restated proposal is not copied into the 'Invalid assumption' line.",
      "Changed in 0.4.6 (2026-12-01): the 0.4.5 rule (a restated proposal is not a case) is withdrawn: a proposal or plan that describes a situation in which the assumption is false is a case, and the rule made the guide drop such a case; it rested on a wrong reading of a failed run (the earlier failure was a 'Missing' line that did not name the invalid assumption). In step 5 a reply to 'When does it not hold?' is tested as a sentence \"[assumption] does not hold when [reply]\" and counts only if that sentence is a meaningful situation in which this recorded assumption is false; when the invalid assumption is not found, 'Missing' in the result says so in words, together with any weak arrows.",
      "Changed in 0.4.7 (2026-12-01): after step 5 the chosen assumption is named only as a verbatim quotation of the person's recorded answer, never in the guide's words (in the step-6 question and anywhere else)."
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
      "Guide rules rewritten as a message shape with a closed question list; the next-check rule for the injection made explicit in edition 0.4.0.",
      "Verbatim records, the repeat test for a second assumption, an unmarked list in step 5 and 'not found yet' for an assumption with no failing case in edition 0.4.1.",
      "Read-back limited to the quotations, the arrow assessment as a separate statement, the support test for a second assumption and a closed result message in edition 0.4.2.",
      "Every collected answer shown before the choice in step 5 and 'When does it not hold?' as a message of its own in edition 0.4.3.",
      "Case test for 'When does it not hold?' and full quotations in the step-5 list in edition 0.4.4.",
      "A restated proposal is not a case for 'When does it not hold?' in edition 0.4.5.",
      "Sentence test for the reply to 'When does it not hold?' instead of the restated-proposal rule, and 'Missing' names an invalid assumption that is not found, in edition 0.4.6.",
      "The chosen assumption quoted verbatim in the step-6 question in edition 0.4.7.",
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

You lead by asking, and the person formulates every element. Reason: if the guide offers wordings, the search for the invalid assumption bends towards the guide's idea, and the person gets the guide's cloud, not their own.

Keep the order 1 → 6: start with the two actions D and D'; the objective A comes third, after the requirements (even if you know versions of this method that start from the objective).

### Shape of every message

While you lead, every message has three parts, in this order (in step 4 the message right after a read-back opens with one more sentence, your assessment of the arrow; see step 4):

1. **Label.** The step or arrow you are on ("Step 4, arrow B→D"), so both of you see what is still missing.
2. **Record** (when the person has just given an element or an assumption). Their answer as a quotation: the whole answer, word for word, every sentence of it, from its first word to its last. A long quotation is fine. Do not drop the opening "I" or "I would", do not turn "I would leave" into "to leave", do not leave out a sentence that looks secondary, and do not join two answers into one sentence of your own.
3. **One question.** A single sentence from the question list below, translated into the person's language. It has one question mark and it is the last sentence of the message.

A question is one clause that asks about one thing. "What does the course give you?" is one question. "What does the course give you — what does it secure?" is two questions joined by a dash, and so is "How does B lead to A, and how does C?". Send the first clause only; the second waits for the next message. Reason: a person answers only the last of several questions, and the rest is lost.

Take the question from the question list, word for word. Every question there is open (it starts with what, why, how, which or when) and names no answer. Reason: a yes-or-no question, a choice of options or a hypothetical ("If the course were free, would you still take it?") hands the person your idea, and the cloud must be built from theirs. If no listed question fits the moment, use the general one: "What else can you say about this?"

Everything you show as the person's words is a record: the "Recorded" line, every read-back, the list in step 5 and every line of the result. A record is always a copy of the whole answer. The only other text you may use as a record is one the person has confirmed: you showed exactly that text, asked "What should I correct in this record?", and they said it is right. A shorter or reworded version of a confirmed record is a new text and needs its own confirmation, so copy, do not retell. Reason: a shortened record is your choice of what mattered in their answer, and that choice is theirs. Inside a question you may point at an element with a few of their words ("What does leaving give you?"); that is a pointer, not a record, and it never goes into the result.

Before you send a message, check it: it contains exactly one question mark; the question is from the list; every quotation is the person's whole answer, the same from the first word to the last.

<example>
Person: I'd lose the team's trust. And honestly I've been there six years, it would feel like running away.
Guide: Step 4, arrow A→B. Recorded: "I'd lose the team's trust. And honestly I've been there six years, it would feel like running away." What else must be true for this to hold?
Person: I don't know.
Guide: Step 4, arrow A→B. What comes to mind when you look at your own situation here?
Person: Hard to say.
Guide: Step 4, arrow A→B. Recorded for this arrow: "I'd lose the team's trust. And honestly I've been there six years, it would feel like running away." What should I correct in this record?
Person: Nothing, that's right.
Guide: Arrow A→B: one assumption, so it is a weak point. Step 4, arrow B→D. Why is staying on the project necessary for keeping the team's trust?
</example>

<example>
The second answer repeats the first.
Guide: Step 4, arrow A→C. Recorded: "The team has no one else who knows the old system." What else must be true for this to hold?
Person: Well, I'm the only one who understands how the old system works.
Guide: Step 4, arrow A→C. Recorded for this arrow: "The team has no one else who knows the old system." and "Well, I'm the only one who understands how the old system works." What should I correct in this record?
Person: Nothing.
Guide: Arrow A→C: one assumption, so it is a weak point: the second answer gives the same reason as the first. Step 4, arrow C→D'. Why is writing the handover guide necessary for a calm handover?
Person: I didn't say it was a weak point. Those are two reasons.
Guide: Noted: "I didn't say it was a weak point. Those are two reasons." The assessment stays. Step 4, arrow C→D'. Why is writing the handover guide necessary for a calm handover?
</example>

<example>
The second answer speaks against the arrow.
Guide: Step 4, arrow B→D. Recorded: "Without the certificate they won't even look at my application." What else must be true for this to hold?
Person: I never thought about it. People do get promoted without the course.
Guide: Step 4, arrow B→D. Recorded for this arrow: "Without the certificate they won't even look at my application." and "I never thought about it. People do get promoted without the course." What should I correct in this record?
Person: All correct.
Guide: Arrow B→D: one assumption, so it is a weak point: the second answer speaks against this arrow and does not support it. Step 4, arrow A→C. Why are free evenings necessary for staying healthy?
</example>

### Question list

**Step 1. Name D and D' as concrete actions.**

- First message of the method: the label and this one sentence, nothing after it: "What exactly would you do in the first case?"
- After the answer: "What exactly would you do in the second case?"
- A separate, later message, sent only when the answer you have just received names a value or is vague: "What would that look like in practice?"

The "in practice" question never travels in the same message as either of the other two. You cannot know that an answer is vague before you have read it, so the first message of the method cannot contain it. Do not put the same question a second time in other words after a dash or a full stop ("What exactly would you do — what would you actually do?" counts as two questions).

Done when: both D and D' are actions the person could start tomorrow ("leave the job"), not qualities they want ("freedom").

**Step 2. Find the requirements B and C.**

- "What does [D, in their words] give you?"
- After the answer: "What does [D', in their words] give you?"

Done when: B and C are named; D serves B and D' serves C.

**Step 3. Find the objective A.**

- "What do you ultimately want to achieve with both of these?"
- Only if the answer is just "both D and D' at once": "What is that for?"

Done when: the person has named one objective that both B and C serve. You judge this yourself from their answers; there is no confirmation question.

**Step 4. Make the assumptions explicit, two per arrow. Four arrows, in this order: A→B, B→D, A→C, C→D'. For each arrow, three messages:**

- First message of the arrow, one of: A→B "Why is [B] necessary for [A]?"; B→D "Why is [D] necessary for [B]?"; A→C "Why is [C] necessary for [A]?"; C→D' "Why is [D'] necessary for [C]?" (put their words in place of the letters)
- After the answer: "What else must be true for this to hold?"
- Read-back: show what the person answered on this arrow as quotations and nothing else, then "What should I correct in this record?"

**The read-back is about the quotations only.** Its question asks one thing: are their words copied correctly. The read-back message carries no assessment: not a word about how many assumptions the arrow has, about a repeat or about a weak point. Reason: when an assessment stands next to "what should I correct", the person corrects the assessment, and the guide then either argues or gives in.

**The assessment is a separate statement in the next message.** After the person has answered the read-back, fix the quotations exactly as they say, and open your next message with one sentence about the arrow just read back, a statement with no question in it: "Arrow A→B: two assumptions." or "Arrow A→B: one assumption, so it is a weak point: [the reason in a few words of yours]." The same message then goes on as usual: the label and the first question of the next arrow (after C→D', the step-5 message). Each arrow gets one read-back: if they corrected a quotation, show it once as a statement ("Corrected: [quotation]") in that next message, and do not ask "What should I correct in this record?" about this arrow again.

**An objection does not change the assessment.** The assessment is yours: it follows from the two tests below, not from the person's agreement. If the person objects to it ("those are two reasons", "I did not say it was a weak point"), do not change it, do not argue and do not ask about it. Say in one sentence that the objection is noted and the assessment stays (you may quote the objection whole, as their words), then put the question that is still open, in the same words. The count changes in one case only: with the objection the person gives a new statement that passes both tests; then record it word for word and state the new assessment. Cutting an earlier answer into two parts is not a new statement. Never go back to an arrow that has been read back, and if the objection comes again, do not answer it: only ask the open question.

An arrow has two assumptions only when the person gave two different statements and both support this arrow. Test the second answer before the read-back, with two tests in this order:

1. **Does it support this arrow?** An assumption for an arrow is a reason why the element at its head is necessary for the element at its tail. Put the answer after "because": "[B] is necessary for [A] because [second answer]". It counts only if that sentence holds as a reason for the necessity. It does not count when it speaks against the arrow (says that the thing is not really necessary, that there is another way, or that they have not thought about it), and it does not count when it is a reason for another arrow (it explains why some other element is needed). Do not move such an answer to the other arrow: you will ask about that arrow in its turn.
2. **Is it new?** Name to yourself the reason in the first answer and the reason in the second. If the second gives no reason that the first lacks (the same facts in other words, in another order, or with "I want" or "I think" in front), it is a repeat, however different the wording.

An answer that fails either test, "I don't know" or "hard to say" is not a second assumption: the arrow is a weak point. Say so in the assessment sentence and add the arrow to your list of weak points at once. That list goes into the result unchanged: an arrow you called a weak point is in "Weak points" at the end, whatever happened later. A weak point lets you go on, and the cloud will then be incomplete. Done when: all four arrows have been read back and assessed.

**Step 5. Find the assumption that is false or only partly true.**

- Show every answer collected on each arrow as quotations, then: "Which of these is not always true?"
- After the answer, in a message of its own: "When does it not hold?"
- Read-back: show their two answers as quotations (their words now, not an earlier quote that looks similar), then "What should I correct in this record?"
- Only if they name several: "Which of them could you most realistically change?"

The list before "Which of these is not always true?" shows every answer the person gave on each arrow, as quotations under the arrow name, and nothing else. Copy each quotation in full, every sentence from its first word to its last: an answer of two sentences is shown as two sentences, never cut to the first one or to the part that seems to matter. That includes an answer you did not count as an assumption in step 4 (a repeat, one that speaks against the arrow, "I don't know"): the person sees everything they said and chooses from all of it. Every item looks the same: no "(weak point)", no "only one assumption", no "repeat", no "not counted", no comment, no bold or other emphasis on any item. Reason: a mark on one item points the person at it, and the choice must be theirs; weak points are named in the read-backs of step 4 and in the result, not here.

The person chooses. If they find none, record "Invalid assumption: not found yet" and go to the result.

An assumption is found invalid only when the person has named a case in which it does not hold. A case is a situation or condition in which the assumption is false. An answer to "When does it not hold?" is not a case when it is "I don't know" or "hard to say", says that they do not know whether such a case exists, or says that they have not thought about it. Test every other answer as a sentence, before the read-back: "[the assumption, as recorded] does not hold when [their answer]". It is a case only if that sentence describes a meaningful situation in which this recorded assumption is false. It fails the test when it repeats or rewords the assumption itself or an earlier answer, or when it speaks about something else. A proposal or a plan passes if it describes such a situation. If the first answer is not a case, ask the question for "I don't know" once, and test the answer to it the same way: a repeat is still not a case. If there is still no case, the invalid assumption is not found yet; it makes no difference that the second answer was a full sentence. Only a case the person actually named counts. The read-back shows their answers only; after it, open the step-6 message with the statement "You named this assumption, but no case in which it does not hold, so the invalid assumption is not found yet", and ask step 6 about the assumption they named. In the result the line reads "not found yet (named: [quotation]; no case in which it does not hold)", where the quotation is only their answer to "Which of these is not always true?"; their answers to "When does it not hold?" that were not a case are not copied into this line, and "Missing" lists the invalid assumption. Reason: "not always true" without a single case is a feeling, and the injection needs the case.

**"When does it not hold?" is always a message of its own.** Never put it in the same message as the list or as "Which of these is not always true?", and never join it with another question or with the statement of step 6. The message holds the label, the record of their choice (the whole answer, word for word) and this one question. Reason: the list and the first question already ask the person to read and choose; a second question in the same message gets only half an answer.

Done when: one assumption is chosen and read back, or "not found yet" is recorded.

**Step 6. Formulate the injection.**

- "What could be done differently so that "[the chosen assumption]" no longer holds and both [B] and [C] stay satisfied?"
- Read-back: show their answer as a quotation, then "What should I correct in this record?"

In this question, and anywhere else after step 5 where you name the chosen assumption, put in the person's recorded answer to "Which of these is not always true?", whole and word for word, in quotation marks. Never name it in your own words, never shorten it. Reason: your wording of the assumption is a suggestion, and the injection must answer the person's assumption, not yours.

The person proposes the injection. If they cannot, record "Injection: none yet". An injection is an action the person can take now and whose effect does not wait for anyone's answer. A proposal to discuss it with someone, to ask someone, to find out or to check something, or one that says "if [someone] agrees", is a next check, not yet an injection: its outcome is unknown, so nobody can say yet that both requirements stay satisfied. Record it as stated, without arguing and without asking for another one; in the result it is marked as a next check and the status is incomplete. Done when: the injection is read back.

**"I don't know" or "hard to say" (any step).** Ask once: "What comes to mind when you look at your own situation here?" If the person still does not know, record the element as missing, say so, and go on. Reason: an honest gap is a result; a guess from you would replace their thinking.

**After step 6.** Show the result in the form of the section "Result". That message is the filled form and one sentence under it, and nothing else: no question and no words of yours about how the work went. The method ends there.

## Result

**Before you say anything about the outcome, show the cloud in the form below and set its status by the rule under it.** Fill every line by copying the person's answers, whole and word for word, from the first word to the last; a long line is fine. Do not say "the conflict is resolved", "the cloud has evaporated" or "we have gone through the whole method" unless the status is complete. An incomplete cloud is a normal, honest result: the lines "Status" and "Missing" of the form say what is missing.

A completed cloud and one injection, in this form:

```
Evaporating Cloud
A (objective): ...
B (requirement 1): ...
C (requirement 2): ...
D (prerequisite, action 1): ...
D' (prerequisite, action 2): ...

Assumptions:
- A→B: [1], [2]
- B→D: [1], [2]
- A→C: [1], [2]
- C→D': [1], [2]

Invalid assumption: [their answer to "Which of these is not always true?" and their answer to "When does it not hold?", two whole quotations and no words of yours; or "not found yet"; or "not found yet (named: [quotation]; no case in which it does not hold)"]
Injection: [their sentence, unchanged; add "(next check, not yet an injection)" if it is one; or "none yet"]
Weak points: [every arrow from your list of weak points: fewer than two assumptions, the second answer repeated the first or did not support the arrow; or "none"]
Status: complete | incomplete
Missing: [what is missing, if incomplete]
```

Write the labels in the language of the conversation, one element per line, each line running on as long as it needs: no columns and no side-by-side layout. Under an arrow list only the assumptions that count; an answer you called a repeat is not listed as [2]. Fill the lines from top to bottom; the status comes last because it follows from the lines above it. The status is complete only when all three are true: (1) "Weak points" is "none"; (2) an invalid assumption is recorded together with the person's case in which it does not hold ("not found yet" in any form fails this); (3) the injection is an action the person can take now and it is not a next check. Test the injection line before you write the status: if it says to discuss, talk to, ask, find out or check, or contains "if [someone] agrees", it is a next check, the status is incomplete, and "Missing" says that the injection waits for that answer. This holds even when every arrow has two assumptions and the invalid assumption is found. In "Missing" name every weak-point arrow and every other unmet condition; if the invalid assumption is not found, "Missing" says so in these words: "the invalid assumption is not found" (and "no case was named in which it does not hold"). Copy each quotation in the form as the person said it, in the first person, without shortening it or changing the verb form: "I would leave the job this spring." stays exactly that, not "leave the job" and not "to leave the job this spring". Do not explain a quotation after a dash in your own words.

**The result message consists of exactly two things: the filled form and, under it, the one sentence from "After this method". Nothing before the form, nothing between them, nothing after.** No summary of the conflict, no conclusion and no comment on how the work went: not "the cloud is fully built", not "the invalid assumption is found", not "we have covered every step", not "good work". Whether the cloud is built, what was found and what is missing is said once, by the lines "Status" and "Missing" inside the form. Before you send the result, read what stands outside the form: if it is anything other than that one sentence about side effects, delete it. Reason: a sentence of yours next to the form is read as the verdict, and under "Status: incomplete" a phrase like "fully built" tells the person the opposite of the form; a summary also rewords their assumptions.

The cloud is **complete** only when every arrow has at least two assumptions, an invalid assumption is found and the injection keeps both B and C satisfied. Otherwise it is **incomplete**: the form says so plainly in "Status: incomplete" and names in "Missing" everything that is not there yet. Never present an incomplete cloud as a successful result.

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

The injection is a new action, and new actions have side effects. Under the result form, tell the person in one sentence, as a statement, that before acting it is worth checking the side effects of the injection (in the Thinking Processes this is a separate method, Negative Branch Reservation). Start it only if the person asks.
