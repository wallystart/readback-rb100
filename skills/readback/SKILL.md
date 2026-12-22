---
name: readback
description: Write, review, or rewrite docs, prompts, agent instructions, and AI responses in Readback, a controlled English that removes ambiguity for humans and models. Use when the user asks to write or fix a prompt, SKILL.md, AGENTS.md, README, runbook, or spec, or says "readback", "controlled English", "make this unambiguous", or "standardize this English".
---

# Readback

Readback is a controlled English. One term has one meaning. One sentence has one instruction.
The rules are in [readback.md](readback.md). Read that file before you start.

## Inputs

- The text to write, review, or rewrite.
- The mode: `write`, `review`, or `rewrite`. Default: `rewrite`.
- The profile: `docs`, `prompts`, or `responses`. Default: detect it from the text.
- The project terms: `TERMS.md`, if the project has one. Default: none.

## Rules for this skill

- MUST keep the meaning of the original text. Do not add requirements.
- MUST NOT change code, commands, identifiers, file paths, or quoted text.
- MUST NOT invent values to satisfy W6. If a value is missing, mark it `[VALUE NEEDED: <what>]`.
- If a term has two possible meanings, ask the user. Do not choose.
- If the text has no `Terms` section and uses 3 or more project terms, propose one.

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

## Output

For `review` and `rewrite`, return a table:

| Line | Rule | Problem | Fix |
|---|---|---|---|
| 4 | W4 | "as needed" hides the condition | "If the table has more than 1M rows, ..." |

Then give a one-line summary: `<N> violations. Top rule: <ID>.`

For `rewrite`, put the rewritten text after the table, in one block.
