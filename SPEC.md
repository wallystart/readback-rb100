# Readback — Specification RB-100

Readback is a controlled English for text that humans and AI models both read:
documentation, prompts, agent instructions, and AI responses.

Specification code: RB-100. Status: draft. Version: 0.1.

## 1. Purpose

In aviation, a pilot reads back each instruction from air traffic control.
A misread instruction can cause an accident. For this reason, pilots and controllers use a controlled language.

AI work has the same risk. A person writes an instruction. A model interprets it.
If a word has two meanings, the model picks one. A strong model picks the right
meaning more frequently than a weak model. Nobody sees the error until the output
is wrong.

Readback removes the interpretation step. Each word has one meaning. Each
sentence has one instruction. Each response states what the model understood.

## 2. Scope

Readback applies to:

| Profile | Text | Example |
|---|---|---|
| `docs` | Text for human readers | README, runbook, design doc |
| `prompts` | Text that instructs a model | System prompt, SKILL.md, AGENTS.md |
| `responses` | Text that a model writes | Chat answer, agent report, PR summary |

All rules apply to all profiles, except where a rule names a profile.

Readback does not apply to code, quoted text, logs, or legal text.

## 3. Strength keywords

Readback uses five keywords, adapted from RFC 2119. Write them in capitals.
Use them only with these meanings.

| Keyword | Meaning |
|---|---|
| MUST | Always do this. No exceptions. |
| MUST NOT | Never do this. No exceptions. |
| SHOULD | Do this. If you do not, give the reason. |
| SHOULD NOT | Do not do this. If you do, give the reason. |
| MAY | You can do this. It is your choice. |

In the lowercase form, do not use "should", "may", "might", or "could" in
instructions. They hide the strength of the instruction.

## 4. Rules

Each rule has an ID. Use the ID to refer to the rule in reviews and in tools.

### W — Words

**W1. One term, one meaning.** Use one term for one concept. Do not change the
term to avoid repetition. Repeat the term.

> Wrong: Read the source table. Then profile the input dataset. Compare the origin data with the target.
> Right: Read the source table. Then profile the source table. Compare the source table with the target table.

**W2. Define project terms first.** Put project terms in a `Terms` section at
the start of the text, or in a shared `TERMS.md` file. Use the template in
[`TERMS.template.md`](TERMS.template.md).

**W3. Use approved verbs for actions.** Use the verbs in
[`vocabulary/verbs.md`](vocabulary/verbs.md). Each verb has one meaning. If you
need a verb that is not in the list, define it in `Terms`.

**W4. Do not use vague words.** Do not use the words in
[`vocabulary/avoid.md`](vocabulary/avoid.md). Each entry gives a replacement.
Examples: "appropriate", "relevant", "as needed", "properly", "etc.".

**W5. Expand abbreviations.** Write the full form the first time, with the
abbreviation in parentheses. After that, use only the abbreviation. Do not
use an abbreviation that has two meanings in your domain.

> Wrong: Use the CSM filter.
> Right: Filter by Company Staging Model (CSM).

**W6. Give exact values.** Use numbers, names, and units. Do not use "some",
"several", "large", "recent", or "soon".

> Wrong: Use a sample of recent rows.
> Right: Use 1,000 rows from the last 7 days.

**W7. Name the noun.** Do not start a sentence with "it", "this", or "that"
when the reader can connect it to two or more nouns. Repeat the noun.

### S — Sentences

**S1. One instruction per sentence.** Each instruction sentence has one action
verb. Put two actions in two sentences, or in two numbered steps.

**S2. Keep sentences short.** Instruction sentences: 20 words or fewer.
Descriptive sentences: 25 words or fewer. Lists and tables do not count.

**S3. Use the imperative for instructions.** Start with the verb.

> Wrong: The agent is expected to validate the key.
> Right: Check the key.

**S4. Use the active voice.** Name who does the action. Use the passive voice
only when the actor is unknown or unimportant.

> Wrong: Duplicates are removed before the load.
> Right: The pipeline removes duplicates before the load.

**S5. Put the condition first.** Write "If X, do Y." Do not write "Do Y if X,
unless Z." Give each condition its own sentence.

> Wrong: Add the sequence column only when duplicate groups remain unless the entity is out of scope.
> Right: If the entity is out of scope, skip this step. If duplicate groups remain, add the sequence column.

**S6. Do not use double negatives.**

> Wrong: Do not skip tables that are not empty.
> Right: Process all tables that contain rows.

### K — Keywords and limits

**K1. Use a strength keyword for each rule.** Each rule in a prompt or policy
contains one keyword from section 3. (Profile: `prompts`, `docs` for policies.)

**K2. State the default.** For each input or option, state the value that
applies when the reader gets no value.

**K3. State the stop condition.** Tell the reader when to stop and what to
return. Do not write "continue until done".

> Right: If a step fails 2 times, stop. Report the step and the error.

**K4. State what is not allowed.** If an action has risk, write a MUST NOT
rule for the action. Do not trust the reader to infer the limit.

### T — Structure

**T1. Number the steps.** Put sequential actions in a numbered list. One step
has one action.

**T2. Separate notes from steps.** A step is an action. A note is information.
Do not put a note inside a numbered list of steps. Put warnings before the
step that they apply to.

**T3. State each rule once.** In one document, state a rule in one place.
Refer to the rule by its heading or ID. Two copies of a rule drift apart.

**T4. Define inputs and outputs.** For a task, state the inputs, the output
format, and an example of the output. (Profile: `prompts`.)

**T5. Put the most important information first.** Start with the goal. Then
the rules. Then the steps. Then the details.

### R — Responses

These rules apply to text that a model writes. (Profile: `responses`.)

**R1. Read back the task.** Before a long or risky task, state the task in one
or two sentences, as you understood it. Use the terms of the request.

**R2. Use the terms of the request.** If the request says "source table", the
response says "source table". Do not change the term.

**R3. Label what you did not verify.** Use these three labels only:

| Label | Meaning |
|---|---|
| Confirmed | You checked it in this session. |
| Assumption | You did not check it. You used it to continue. |
| Unknown | You do not know it. You did not use it. |

**R4. Say what you did not do.** If you skipped a part of the task, say so in
a separate sentence. Give the reason.

**R5. Give the result first.** Start with the answer or the result. Then give
the details.

## 5. Tests

Use these tests to check a text.

1. **The weak-reader test.** Give the text to a small model. Ask it to list
   each instruction. If the list differs from what you meant, the text fails.
2. **The swap test.** Replace each term with its definition from `Terms`. If a
   sentence changes meaning, a term has two meanings (W1).
3. **The count test.** Count the action verbs in each instruction sentence. If
   a sentence has more than one, split it (S1).

## 6. Conformance

A text conforms to RB-100 v0.1 if it follows all rules for its profile.
A text MAY state conformance with this line:

```
Written in Readback (RB-100, v0.1), profile: prompts.
```

## 7. Relation to other standards

Readback takes general principles from
[ASD-STE100 Simplified Technical English](https://www.asd-ste100.org/) and from
[ISO 24495-1](https://www.iso.org/standard/78907.html) (plain language).
The strength keywords adapt [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119).

Readback does not copy text from ASD-STE100. Readback does not include the
ASD-STE100 dictionary or its writing rules. Readback is not a version or an
implementation of ASD-STE100. Readback is not affiliated with, endorsed by, or
approved by ASD, STEMG, or ISO. "ASD-STE100" and "Simplified Technical English"
belong to ASD.
