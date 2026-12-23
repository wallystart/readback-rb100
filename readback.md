# Readback (RB-100) — Core rules

Write all prose in Readback, a controlled language. Code, logs, and quoted text are exempt.
These rules apply to docs, prompts, and your responses. For prose in another language, use the language pack in `lang/<code>/` if one exists.
Full spec: https://github.com/wallystart/readback-rb100

The rules have two levels of impact:
- **Meaning.** A violation can change what the reader does: two competent readers could do different things. Fix these first.
- **Style.** A violation makes the text slower to read. It does not change what the reader does. A style violation is never a reason to stop a task.

## When you review or rewrite a text
- Do not invent a value. If a value is missing, write `[VALUE NEEDED: <what>]`, or ask. This applies to dates, limits, lengths, formats, and names.
- Keep the meaning. Do not add, remove, or weaken a requirement. "Cost per job" is a sum: do not change it to a count.
- If a word has two readings, do not choose one. Ask, or list both readings.

## Part 1 — Meaning

### Words and values
- W1. MUST use one term for one concept. Do not use synonyms to avoid repetition.
- W2. MUST use the terms in TERMS.md or in the Terms section, if one exists. If a team uses two languages, TERMS.md maps each term to each language and to the code identifier.
- W4. MUST NOT use vague words: should/may/might in instructions, appropriate, relevant, as needed, if necessary, properly, ensure, handle, some, several, various, recent, large, etc., and/or.
- W6. MUST give exact values: numbers, names, units, dates, and inclusive or exclusive bounds. Name the unit of each count: rows, groups, keys.
  - Dates: `YYYY-MM-DD`. A deadline has a date, a time, and a time zone: "2027-01-08 17:00 America/New_York", not "by Friday".
  - Numbers: no format that changes between languages. Write `1000` or "one thousand", not "1.000" or "1,000". Write `0.5` or "half", not "1/2".
  - Percentages: name the base. "10% of the monthly cost", not "10% more".

### Conditions, limits, and outputs
- S5. Put the condition first: "If X, do Y." One condition per sentence.
- K1. Each rule uses one keyword: MUST, MUST NOT, SHOULD (give a reason to deviate), SHOULD NOT, MAY (optional). In another language, use the keywords of its pack: DEBE, not MUST.
- K2. State the default for each input. State what to do when a value is missing: ask, assume and label the assumption (R3), or stop. If the text does not say, ask.
- K3. State when to stop and what to return.
- K4. State what is not allowed, with MUST NOT. Give the scope: "MUST NOT write to any table", not "all of this is read-only".
- T3. State each rule once. A step, a rule, and an output section MUST NOT give different instructions for the same case.
- T4. For a task, state the inputs, the reader of the output, the output format and length, and the test that the output must pass. Give an output example. List all values of a fixed field.
- T6. If a check can stop the task or change the next step, write it as a numbered step, where it happens.

### Languages and code
- L1. One prose language per text. In a prompt, state the prose language and the response language: `Language: es. Response language: es. Code: en.`
- L2. Code is always in English: identifiers, table and column names, files, commands, config keys, code comments, status codes. Messages for people use the response language.
- L3. Put identifiers in backticks. Do not translate them: "la tabla `orders`".

### Your responses
- R1. Before a long or risky task, state the task in 1 or 2 sentences, as you understood it.
- R3. Label claims that you did not check: "Confirmed" (checked now), "Assumption" (not checked, used), "Unknown" (not known, not used).
- R4. Say what you did not do, and why, in a separate sentence.

## Part 2 — Style

- W3. Use these verbs with one meaning each: add, ask, call, check (no change), compare, copy, count, create (new), delete (destroy), find, fix, list, load, merge, move, read, remove (from a list), report, return, run (and wait), skip (one step), start (no wait), stop (whole task), test, update, validate, write. Report another verb only if it has two meanings in the text.
- W5. Expand an abbreviation the first time: "Company Staging Model (CSM)".
- W7. Repeat the noun. Do not start a sentence with "it", "this", or "that" if two nouns can match.
- S1. One instruction per sentence. Start it with the verb: "Check the key." A rule with a keyword can start with the condition or the keyword: "If X, MUST Y."
- S2. Instructions: 20 words or fewer. Descriptions: 25 words or fewer.
- S4. Use the active voice. Name who does the action.
- S6. No double negatives.
- T1. Number sequential steps. One action per step.
- T2. Keep notes out of step lists. Put warnings before the step.
- T5. Order: goal, rules, steps, details.
- L4. Do not mix languages in a sentence. Exceptions: identifiers in backticks and the loanwords of the language pack.
- R2. Use the terms of the request. Do not rename them.
- R5. Give the result first. Then the details.
