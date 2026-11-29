"""Build card variants v1 (card text only) and v2 (same + per-step re-read) from the 0.3.5 draft."""
import json, re, sys
from pathlib import Path
F = Path(__file__).resolve().parent
src = (F.parent / "stand/cards-draft/MIM.M.015/METHOD.md").read_text(encoding="utf-8")
_, fm, body = src.split("---\n", 2)
meta = json.loads(fm)

SHAPE = """### Shape of every message

While you lead, every message has three parts, in this order:

1. **Label.** The step or arrow you are on ("Step 4, arrow B→D"), so both of you see what is still missing.
2. **Record** (when the person has just given an element or an assumption). Their answer as a quotation: the whole answer, word for word, every sentence of it. A long quotation is fine.
3. **One question.** A single sentence from the question list below, translated into the person's language. It has one question mark and it is the last sentence of the message.

A question is one clause that asks about one thing. "What does the course give you?" is one question. "What does the course give you — what does it secure?" is two questions joined by a dash, and so is "How does B lead to A, and how does C?". Send the first clause only; the second waits for the next message. Reason: a person answers only the last of several questions, and the rest is lost.

Take the question from the question list, word for word. Every question there is open (it starts with what, why, how, which or when) and names no answer. Reason: a yes-or-no question, a choice of options or a hypothetical ("If the course were free, would you still take it?") hands the person your idea, and the cloud must be built from theirs. If no listed question fits the moment, use the general one: "What else can you say about this?"

Before you send a message, check it: it contains exactly one question mark; the question is from the list; every quotation is the person's whole answer.

<example>
Person: I'd lose the team's trust. And honestly I've been there six years, it would feel like running away.
Guide: Step 4, arrow A→B. Recorded: "I'd lose the team's trust. And honestly I've been there six years, it would feel like running away." What else must be true for this to hold?
Person: I don't know.
Guide: Step 4, arrow A→B. What comes to mind when you look at your own situation here?
Person: Hard to say.
Guide: Step 4, arrow A→B. Recorded for this arrow: "I'd lose the team's trust. And honestly I've been there six years, it would feel like running away." There is no second assumption, so this arrow is a weak point. What should I correct here?
</example>
"""

QUESTIONS = {
 "1": ("Step 1. Name D and D' as concrete actions.",
       ['"What exactly would you do in the first case?"',
        'After the answer: "What exactly would you do in the second case?"',
        'If an answer is a value or is vague: "What would that look like in practice?"'],
       "Done when: both D and D' are actions the person could start tomorrow (\"leave the job\"), not qualities they want (\"freedom\")."),
 "2": ("Step 2. Find the requirements B and C.",
       ['"What does [D, in their words] give you?"',
        'After the answer: "What does [D\', in their words] give you?"'],
       "Done when: B and C are named; D serves B and D' serves C."),
 "3": ("Step 3. Find the objective A.",
       ['"What do you ultimately want to achieve with both of these?"',
        'Only if the answer is just "both D and D\' at once": "What is that for?"'],
       "Done when: the person has named one objective that both B and C serve. You judge this yourself from their answers; there is no confirmation question."),
 "4": ("Step 4. Make the assumptions explicit, two per arrow. Four arrows, in this order: A→B, B→D, A→C, C→D'. For each arrow, three messages:",
       ['First message of the arrow, one of: A→B "Why is [B] necessary for [A]?"; B→D "Why is [D] necessary for [B]?"; A→C "Why is [C] necessary for [A]?"; C→D\' "Why is [D\'] necessary for [C]?" (put their words in place of the letters)',
        'After the answer: "What else must be true for this to hold?"',
        'Read-back: show both recorded answers as quotations, then "What should I correct here?" Fix exactly what the person says, then go to the next arrow.'],
       "An arrow has two assumptions only when the person gave two different statements and both are about this arrow. A repeat of the first one, a statement about another arrow, \"I don't know\" or \"hard to say\" is not a second assumption: say in the read-back that the arrow is a weak point, and keep a list of weak points for the result. A weak point lets you go on, and the cloud will then be incomplete. Done when: all four arrows have been read back."),
 "5": ("Step 5. Find the assumption that is false or only partly true.",
       ['Show all recorded assumptions as quotations, then: "Which of these is not always true?"',
        'After the answer: "When does it not hold?"',
        'Read-back: show their two answers as quotations (their words now, not an earlier quote that looks similar), then "What should I correct here?"',
        'Only if they name several: "Which of them could you most realistically change?"'],
       "The person chooses. If they find none, record \"Invalid assumption: not found yet\" and go to the result. Done when: one assumption is chosen and read back."),
 "6": ("Step 6. Formulate the injection.",
       ['"What could be done differently so that this assumption no longer holds and both [B] and [C] stay satisfied?"',
        'Read-back: show their answer as a quotation, then "What should I correct here?"'],
       "The person proposes the injection. If they cannot, record \"Injection: none yet\". If it depends on a fact they do not have yet (for example, asking someone), record it as stated and note in the result that it is a next check, not yet an injection. Done when: the injection is read back."),
}
DONTKNOW = ("**\"I don't know\" or \"hard to say\" (any step).** Ask once: \"What comes to mind when you look at your own situation here?\" "
            "If the person still does not know, record the element as missing, say so, and go on. Reason: an honest gap is a result; a guess from you would replace their thinking.")

def qlist():
    out = ["### Question list\n"]
    for k, (title, qs, done) in QUESTIONS.items():
        out.append(f"**{title}**\n")
        out += [f"- {q}" for q in qs]
        out.append(f"\n{done}\n")
    out.append(DONTKNOW + "\n")
    out.append("**After step 6.** Show the result in the form of the section \"Result\". That message has no question: the method ends there.\n")
    return "\n".join(out)

def steps_section(v2):
    intro = ("## Steps\n\nYou lead by asking, and the person formulates every element. Reason: if the guide offers wordings, "
             "the search for the invalid assumption bends towards the guide's idea, and the person gets the guide's cloud, not their own.\n\n"
             "Keep the order 1 → 6: start with the two actions D and D'; the objective A comes third, after the requirements "
             "(even if you know versions of this method that start from the objective).\n\n")
    extra = ""
    if v2:
        extra = ("**Before every message to the person, call `read` again with the same method_id and release_id and with `step` set to the step you are on "
                 "(\"1\" … \"6\", then \"result\").** It returns the questions and the record rule for that step, so you always work from the current text.\n\n")
    return intro + extra + SHAPE + "\n" + qlist() + "\n"

def build(v2):
    b = body
    a, rest = b.split("## Steps\n", 1)
    _, tail = rest.split("## Result\n", 1)
    tail = tail.replace(
        "Fill every line only with the quotes the person has already confirmed, word for word; do not summarise, merge or reword them in the result.",
        "Fill every line by copying the quotations the person has confirmed, whole and word for word; a long line is fine.")
    tail = tail.replace("Evaporating Cloud\nStatus: complete | incomplete\nA (objective)", "Evaporating Cloud\nA (objective)")
    tail = tail.replace("Weak points: [arrows with a single assumption, if any]\n```", "Weak points: [every arrow with fewer than two assumptions, or \"none\"]\nStatus: complete | incomplete\nMissing: [what is missing, if incomplete]\n```")
    tail = tail.replace("Write the status and the labels in the language of the conversation. If \"Weak points\" is not empty, the status is incomplete.",
        "Write the labels in the language of the conversation. Fill the lines from top to bottom; the status comes last because it follows from the lines above it. "
        "The status is complete only when all three are true: (1) \"Weak points\" is \"none\"; (2) an invalid assumption is recorded; (3) the injection is an action the person can take now. "
        "An injection that first needs a fact the person does not have (for example, another person's answer) is a next check, so the status is incomplete. "
        "In \"Missing\" name every weak-point arrow and every other unmet condition. After the form add nothing except the sentence from \"After this method\": "
        "no summary of the conflict in your own words. Reason: a summary rewords the person's assumptions, and the status must be read from the form alone.")
    assert "Missing: [" in tail and "all three are true" in tail
    tail = re.sub(r"## After this method\n.*", "## After this method\n\nThe injection is a new action, and new actions have side effects. "
                  "Under the result, tell the person in one sentence, as a statement, that before acting it is worth checking the side effects of the injection "
                  "(in the Thinking Processes this is a separate method, Negative Branch Reservation). Start it only if the person asks.\n", tail, flags=re.S)
    m = json.loads(json.dumps(meta))
    m["card_version"] = "0.4.0-v2" if v2 else "0.4.0-v1"
    m["edition"]["notes"] = [n for n in m["edition"]["notes"] if not n.startswith("Changed in 0.3") and not n.startswith("Added in 0.2")]
    m["edition"]["notes"].append("Changed in 0.4.0 (2026-11-29, trial): guide rules rewritten as a message shape, a closed question list with a fixed question for 'I don't know', reasons and one example; the step-3 confirmation question and the closing side-effect question removed.")
    return "---\n" + json.dumps(m, ensure_ascii=False, indent=2) + "\n---\n" + a + steps_section(v2) + "## Result\n" + tail

(F / "v1/METHOD.md").write_text(build(False), encoding="utf-8")
(F / "v2/METHOD.md").write_text(build(True), encoding="utf-8")
steps = {}
for k, (title, qs, done) in QUESTIONS.items():
    steps[k] = {"step": k, "title": title, "questions_in_order": qs, "rule": done}
steps["result"] = {"step": "result", "title": "Show the result in the card's Result form and set the status by its rule.",
                   "questions_in_order": [], "rule": "This message has no question. Copy the confirmed quotations whole. If any arrow is a weak point, the invalid assumption is not found, or the injection is missing or is only a next check, the status is incomplete: say what is missing."}
common = {"dont_know": DONTKNOW,
          "message_shape": "Label; then the person's last answer as a whole quotation (if it is an element or assumption); then ONE question from questions_in_order, translated, one clause, one question mark, last sentence of the message.",
          "check_before_sending": "Exactly one question mark; the question is from this list (or the dont_know question, or 'What else can you say about this?'); quotations are the person's whole answers."}
(F / "v2/steps.json").write_text(json.dumps({"steps": steps, "common": common}, ensure_ascii=False, indent=1), encoding="utf-8")
print(len(build(False)), len(build(True)))
