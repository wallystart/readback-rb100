# Readback — Specification RB-100

Readback is a controlled English for text that humans and AI models both read:
documentation, prompts, agent instructions, and AI responses.

Specification code: RB-100. Status: draft. Version: 0.4 (draft).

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
[`TERMS.template.md`](TERMS.template.md). If a team uses two or more languages,
TERMS.md has one column for each language and one column for the identifier in code.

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

**W6. Give exact values.** Use numbers, names, units, and inclusive or exclusive bounds. Do not use "some",
"several", "large", "recent", or "soon".

> Wrong: Use a sample of recent rows.
> Right: Use 1,000 rows from the last 7 days.

Name the unit of each count: rows, groups, keys, files.

Dates, numbers, and percentages read differently from one team to the next. Use these forms:

| Value | Write | Do not write |
|---|---|---|
| Date | `2027-01-08` (`YYYY-MM-DD`) | "1/8", "8/1", "next Friday" |
| Deadline | `2027-01-08 17:00 America/New_York` | "by Friday", "EOD", "ASAP" |
| Number | `1000`, `1000.5`, "one thousand" | "1.000", "1,000" (they mean different numbers in English and Spanish) |
| Fraction | `0.5`, "half" | "1/2" (it can be a date) |
| Percentage | "10% of the monthly cost" | "10% more" |

> Wrong: Count the rows with a repeated key.
> Right: Count the keys that appear in 2 or more rows.

**W7. Name the noun.** Do not start a sentence with "it", "this", or "that"
when the reader can connect it to two or more nouns. Repeat the noun.

### S — Sentences

**S1. One instruction per sentence.** Each instruction sentence has one action
verb. Start the instruction with the verb: "Check the key." Put two actions in two sentences, or in two numbered steps.

**S2. Keep sentences short.** Instruction sentences: 20 words or fewer.
Descriptive sentences: 25 words or fewer. Lists and tables do not count.

**S3.** Merged into S1 in v0.3.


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
contains one keyword from section 3. In a text in another language, use the
keywords of its language pack, for example DEBE in Spanish. (Profile: `prompts`, `docs` for policies.)

**K2. State the default.** For each input or option, state the value that
applies when the reader gets no value.

Also state what the reader does when a fact is missing. There are three choices:
ask the user, assume a value and label it (R3), or stop. If the text does not
choose, the reader asks.

**K3. State the stop condition.** Tell the reader when to stop and what to
return. Do not write "continue until done".

> Right: If a step fails 2 times, stop. Report the step and the error.

**K4. State what is not allowed.** If an action has risk, write a MUST NOT
rule for the action. Do not trust the reader to infer the limit.
Give the scope of the rule: "MUST NOT write to any table", not "all of this is read-only".

### T — Structure

**T1. Number the steps.** Put sequential actions in a numbered list. One step
has one action.

**T2. Separate notes from steps.** A step is an action. A note is information.
Do not put a note inside a numbered list of steps. Put warnings before the
step that they apply to.

**T3. State each rule once.** In one document, state a rule in one place.
Refer to the rule by its heading or ID. Two copies of a rule drift apart.
A step and an output section that give different instructions for the same
case are two copies of one rule.

**T4. Define inputs and outputs.** For a task, state the inputs, who reads
the output, the output format and length, and the test that the output must
pass. Give an example of the output. If an output field has a fixed set of
values, list all the values. (Profile: `prompts`.)

**T6. Put checks in the steps.** If a check can stop the task or change the
next step, write it as a numbered step, at the place where it happens. Do not
put it only in a list of rules. A reader cannot know when to run a check that
has no place in the steps.

> Wrong: Rules: If the source table is empty, stop. Steps: 1. Count the keys...
> Right: Steps: 1. Count the rows of the source table. 2. If the count is 0, stop.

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

### L — Languages

Readback works in any natural language. The rules in groups W, S, K, T, and R
apply to all languages. A language pack gives the vocabulary for one language:
approved verbs, words to avoid, strength keywords, and accepted loanwords.
See section 8.

Code is always in English. Prose is in one language. These rules keep the two
layers separate.

**L1. Use one prose language per text.** A prompt SHOULD state its prose
language and its response language in the first lines:
`Language: es. Response language: es. Code: en.` A model responds in the
language of the request, unless the prompt sets another language. Models often
choose the wrong response language when a prompt mixes languages.

**L2. Write code in English.** Identifiers, table and column names, file names,
commands, configuration keys, and code comments are in English, in every
language of prose. Commit messages SHOULD be in English.
Values that code compares, for example status codes, are code: English.
Messages that a person reads are prose: they use the response language (L1).

**L3. Put identifiers in backticks.** Do not translate an identifier. Do not
change its form. In a text in Spanish, write "la tabla `orders`", not
"la tabla órdenes" and not "la tabla orders".

> Wrong (es): Carga los datos en la tabla órdenes.
> Right (es): Carga los datos en la tabla `orders`.

**L4. Do not mix languages in a sentence.** Use words of the prose language.
The exceptions are identifiers in backticks (L3) and the loanwords in the
language pack. A loanword is an English technical word that the prose language
uses without translation, for example "pipeline". Write each loanword in the
form that the pack gives. Do not use a loanword and a translation for the same concept (W1). Mixed-language prompts get worse results, and the effect is
larger for small models. Reference: [CodeMixBench](https://arxiv.org/abs/2505.05063).

> Wrong (es): Hacé el merge del dataset con el lookup as needed y validá los records.
> Right (es): Combina la tabla de origen con la tabla de referencia. Valida cada fila.

**L5.** Merged into L4 in v0.3.


**L6.** Merged into L1 in v0.3: a prompt states the prose language and the response language. A model responds in the language of the request, unless the prompt sets another language.


**L7.** Merged into K1 in v0.3.


**L8.** Merged into W2 in v0.3.


## 4b. Impact and layers

Each rule has an impact level.

| Impact | Meaning | Rules |
|---|---|---|
| Meaning | A violation can change what the reader does: two competent readers could do different things. | W1, W2, W4, W6, S5, K1, K2, K3, K4, T3, T4, T6, L1, L2, L3, R1, R3, R4 |
| Style | A violation makes the text slower to read. It does not change what the reader does. | W3, W5, W7, S1, S2, S4, S6, T1, T2, T5, L4, R2, R5, and the rules of each language pack |

A style violation is never a reason to stop a task, ask a question, or block a review.

Readback has three layers. A model reads a layer only when it needs it.

| Layer | Files | When a model reads it |
|---|---|---|
| Core | `readback.md`, or `lang/<code>/readback.<code>.md` | Always. Keep it to one page. |
| Vocabulary | `vocabulary/`, `lang/<code>/verbs.md`, `avoid.md`, `loanwords.md` | When it writes or rewrites a text. |
| Reference | `SPEC.md`, `examples/`, `tests/` | When a person or a model changes the standard. |

A model follows fewer instructions as the number of instructions grows, and it follows early
instructions more often than late ones. For this reason, the core lists the meaning rules first,
and the vocabularies stay out of the core. Reference: [IFScale](https://arxiv.org/abs/2507.11538).

## 5. Tests

Use these tests to check a text.

1. **The weak-reader test.** Give the text to a small model. Ask it to list
   each instruction. If the list differs from what you meant, the text fails.
2. **The swap test.** Replace each term with its definition from `Terms`. If a
   sentence changes meaning, a term has two meanings (W1).
3. **The count test.** Count the action verbs in each instruction sentence. If
   a sentence has more than one, split it (S1).
4. **The contradiction test.** Compare each step with the rules and the output
   section. If two parts give different instructions for the same case, the
   text fails (T3).

## 6. Conformance

A text conforms to RB-100 v0.3 if it follows all rules for its profile.
A text MAY state conformance with this line:

```
Written in Readback (RB-100, v0.3), profile: prompts.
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

## 8. Language packs

The English text of this specification is the reference. A language pack is a
folder in `lang/<code>/`, for example `lang/es/`. A pack contains:

| File | Content |
|---|---|
| `readback.<code>.md` | The core rules in the language of the pack. |
| `verbs.md` | Approved verbs, with the English verb for each one. |
| `avoid.md` | Words to avoid, with a replacement for each one. |
| `loanwords.md` | Accepted English loanwords, with the form and the gender if the language has gender. |
| `rules.md` | Rules that apply only to this language. Each rule has an ID with the language code, for example `ES1`. |

If the text of a pack and the English text are different, the English text applies.
To start a new pack, copy `lang/_template/`.
