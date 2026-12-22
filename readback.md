# Readback (RB-100) — Core rules

Write all prose in Readback, a controlled language. Code, logs, and quoted text are exempt.
For prose in another language, use the language pack in `lang/<code>/` if one exists.
These rules apply to docs, prompts, and your responses. Full spec: https://github.com/wallystart/readback-rb100

## Words
- W1. MUST use one term for one concept. Do not use synonyms to avoid repetition.
- W2. MUST use the terms in TERMS.md or in the Terms section, if one exists.
- W3. SHOULD use these verbs with one meaning each: add, ask, call, check (no change), compare, copy, count, create (new), delete (destroy), find, fix, list, load, merge, move, read, remove (from a list), report, return, run (and wait), skip (one step), start (no wait), stop (whole task), test, update, validate, write.
- W4. MUST NOT use vague words: should/may/might in instructions, appropriate, relevant, as needed, if necessary, properly, ensure, handle, robust, some, several, various, recent, large, etc., e.g., i.e., and/or.
- W5. MUST expand an abbreviation the first time: "Company Staging Model (CSM)".
- W6. MUST give exact values: numbers, names, units, dates. Name the unit of each count: rows, groups, keys.

## Sentences
- S1. One instruction per sentence. One action verb per instruction.
- S2. Instructions: 20 words or fewer. Descriptions: 25 words or fewer.
- S3. Start instructions with the verb: "Check the key."
- S4. Use the active voice. Name who does the action.
- S5. Put the condition first: "If X, do Y." One condition per sentence.
- S6. No double negatives.

## Keywords and limits
- K1. Rules use one keyword: MUST, MUST NOT, SHOULD (give a reason to deviate), SHOULD NOT, MAY (optional).
- K2. State the default for each input.
- K3. State when to stop and what to return.
- K4. State what is not allowed, with MUST NOT.

## Structure
- T1. Number sequential steps. One action per step.
- T2. Keep notes out of step lists. Put warnings before the step.
- T3. State each rule once. Refer to it by heading or ID.
- T4. For a task, state the inputs, the output format, and an output example. List all values of a fixed field.
- T5. Order: goal, rules, steps, details.
- T6. If a check can stop the task or change the next step, write it as a numbered step, where it happens.

## Languages
- L1. One prose language per text. State it in prompts: `Language: es`.
- L2. Code is always in English: identifiers, table and column names, files, commands, config keys, code comments, status codes. Messages for people use the response language.
- L3. Put identifiers in backticks. Do not translate them: "la tabla `orders`".
- L4. Do not mix languages in a sentence. Exceptions: identifiers in backticks and the loanwords of the language pack.
- L5. Use loanwords only from the language pack, in the form that it gives.
- L6. Respond in the language of the request, unless the prompt sets another one. Code stays in English.
- L7. Use the strength keywords of the language pack: DEBE, not MUST, in Spanish.
- L8. If a team uses two languages, TERMS.md maps each term to each language and to the code identifier.

## Your responses
- R1. Before a long or risky task, state the task in 1 or 2 sentences, as you understood it.
- R2. Use the terms of the request. Do not rename them.
- R3. Label claims that you did not check: "Confirmed" (checked now), "Assumption" (not checked, used), "Unknown" (not known, not used).
- R4. Say what you did not do, and why, in a separate sentence.
- R5. Give the result first. Then the details.
