---
name: readback
description: Write, review, or rewrite docs, prompts, agent instructions, and AI responses in Readback (RB-100), a controlled language that removes ambiguity for humans and models. Works in English and Spanish. Use when the user asks to write or fix a prompt, SKILL.md, AGENTS.md, README, runbook, or spec, or says "readback", "RB-100", "controlled English", "lenguaje controlado", "make this unambiguous", or "standardize this English".
---

# Readback

Readback is a controlled language. One term has one meaning. One sentence has one instruction.
The rules are in [readback.md](readback.md). Read that file before you start.
If the text is in Spanish, also read [lang/es/readback.es.md](lang/es/readback.es.md),
[lang/es/loanwords.md](lang/es/loanwords.md), and [lang/es/avoid.md](lang/es/avoid.md).

## Inputs

- The text to write, review, or rewrite.
- The mode: `write`, `review`, or `rewrite`. Default: `rewrite`.
- The profile: `docs`, `prompts`, or `responses`. Default: detect it from the text.
- The project terms: `TERMS.md`, if the project has one. Default: none.
- The prose language. Default: the language of the text. If the text mixes languages, use the language of most sentences.

## Rules for this skill

- MUST keep the meaning of the original text. Do not add requirements.
- MUST NOT change code, commands, identifiers, file paths, or quoted text.
- MUST NOT invent values to satisfy W6. If a value is missing, mark it `[VALUE NEEDED: <what>]`.
- If a term has two possible meanings, ask the user. Do not choose.
- If the text has no `Terms` section and uses 3 or more project terms, propose one.
- MUST keep code, identifiers, and code comments in English (L2).
- MUST NOT translate an identifier. Put it in backticks (L3).
- If you rewrite a text in a language without a pack in `lang/`, apply the rules W, S, K, T, L, and R. Report that no pack exists.
- Write the review table in the language of the text.

## Steps

### Mode: write
1. Read the request. Read back the task in one sentence (R1).
2. List the terms that you will use. Use TERMS.md if it exists.
3. Write the text in Readback.
4. Run the checks in the section "Checks".

### Mode: review
1. Read the text.
2. Find each violation. Record the rule ID, the line, and the problem.
3. Return the review in the format in the section "Output".
4. Do not rewrite the text.

### Mode: rewrite
1. Run the steps of mode `review`.
2. Rewrite the text. Fix each violation.
3. Return the review, then the rewritten text.

## Checks

1. Each instruction sentence has one action verb (S1).
2. Each concept has one term in the whole text (W1).
3. Each rule has one strength keyword (K1). Profile `prompts` only.
4. The text states the stop condition and the output (K3, T4). Profile `prompts` only.
5. Each sentence uses one language. English words appear only in backticks or in the loanword list (L4, L5).
6. A prompt states its language and its response language (L1, L6). Profile `prompts` only.
7. No two parts of the text contradict each other. Compare each step with the rules and the output (T3).
8. Each rule states its scope. "All of this is read-only" fails: name what is read-only (W7).

## Output

For `review` and `rewrite`, return a table:

| Line | Rule | Problem | Fix |
|---|---|---|---|
| 4 | W4 | "as needed" hides the condition | "If the table has more than 1M rows, ..." |

Then give a one-line summary: `<N> violations. Top rule: <ID>.`

For `rewrite`, put the rewritten text after the table, in one block.
