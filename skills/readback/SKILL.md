---
name: readback
description: Readback (RB-100) is a controlled language that removes ambiguity for humans and models. Use this skill to write, review, or rewrite docs, prompts, specs, agent instructions, and AI responses in Readback, or to find one concept with many names across a repo. Works in English and Spanish. Use when the user asks to write or fix a prompt, SKILL.md, AGENTS.md, README, runbook, or spec, or says "readback", "RB-100", "find synonyms in this repo", "build a TERMS.md", "controlled English", "lenguaje controlado", "make this unambiguous", or "standardize this English".
---

# Readback

Readback is a controlled language. One term has one meaning. One sentence has one instruction.

## Files to read

| When | Read |
|---|---|
| Always, before you start | [readback.md](readback.md) |
| The text is in Spanish | [lang/es/readback.es.md](lang/es/readback.es.md) |
| You rewrite or write Spanish text | Also [lang/es/loanwords.md](lang/es/loanwords.md) and [lang/es/avoid.md](lang/es/avoid.md) |
| The mode `terms`, before the draft `TERMS.md` | [TERMS.template.md](TERMS.template.md) |
| You need a verb or a replacement for a vague word | English: [vocabulary/verbs.md](vocabulary/verbs.md), [vocabulary/avoid.md](vocabulary/avoid.md). Other languages: `lang/<code>/verbs.md`, `lang/<code>/avoid.md` |

Do not read the other files unless the user asks.

## Inputs

- The text to write, review, or rewrite. For the mode `terms`: a folder or a list of files.
- The mode: `review`, `rewrite`, `write`, or `terms`. Default: `review`.
- The profile: `docs`, `prompts`, or `responses`. Default: detect it from the text.
- The project terms: `TERMS.md`, if the project has one. Default: none.
- The prose language. Default: the language of most sentences of the text.

## Rules for this skill

- MUST NOT change the meaning of the text. MUST NOT add, remove, or weaken a requirement.
- MUST NOT change code, commands, identifiers, file paths, numbers, or quoted text.
- MUST NOT invent a value. If a value that changes what the reader does is missing, write `[VALUE NEEDED: <what>]`. Do not mark missing values that only affect style, for example the full name of an abbreviation that the reader does not need.
- If a term has two possible meanings, ask the user. Do not choose.
- MUST give each finding an impact: `meaning` or `style`. A rule in Part 2 of `readback.md` always gives a `style` finding. A rule in Part 1 gives a `meaning` finding only if the finding passes the two-readers test.
- MUST apply the two-readers test to each `meaning` finding: two competent readers of this text could do different things, or a reader cannot act. Write the two readings in the column "Problem". If you cannot name two readings, the finding is not a `meaning` finding. Drop it, or report it as `style`. Exception: in the profile `responses`, a finding for R1, R3, or R4 does not need the two-readers test.
- MUST NOT ask for behavior in a case that the text does not need to cover. Example: a runbook that says "if fewer than 24 files, stop" does not need a rule for "more than 24 files", unless a step depends on it.
- MUST NOT report a verb only because it is not in the approved list. Report a verb (W3) only if it has two meanings in the text.
- When you remove a vague word, keep what it meant as an open question. Example: "the recent rate" becomes "the rate [VALUE NEEDED: how recent]". Do not delete the limit.
- MUST NOT turn an open question into a new rule. Do not write "MUST <action> [VALUE NEEDED]" for a case that the original does not cover. Put each open question in a section "Open questions" at the end of the new text.
- If the original uses a lowercase modal ("should", "must", "may"), keep its strength. Use SHOULD only if the text says that the action is optional or has exceptions. If a reader cannot tell, it is an open question: MUST or SHOULD.
- Use the conventions of the domain. Example: in a data spec, "between 9000 and 9999" next to SQL notation includes both bounds, as SQL `BETWEEN` does. Do not mark it.
- Do not mark the name of an object that the text calls existing ("the quarantine table"), unless the text has two such objects. A missing name for implementation is an open question, not a `meaning` finding.
- Keep a statement of fact as a statement. "Discounts are applied before tax" describes the data. Do not rewrite it as "The job MUST apply discounts before tax".
- Do not ask for schema details that the author can look up, for example which column holds the store's time zone. Ask only about decisions: what the text means, or what to do in a case.
- MUST NOT invent an output example. If the text is a spec or a doc and has no example, do not report it. Report a missing example (T4) only for the profile `prompts`.
- MUST NOT mark a value as `[VALUE NEEDED]` if Readback gives a default. Example: the response language is the language of the request (L1).
- If two or more style findings have the same rule, report them in one row.
- MUST list `meaning` findings before `style` findings.
- MUST NOT report a style finding as a reason to stop, ask, or block a task.
- If the text has no violations of a part, say so. Do not invent findings to fill the table.
- If the text is in a language without a pack in `lang/`, apply the rules of `readback.md`. Report that no pack exists.
- Write the review in the language of the user.

## Steps

### Mode: review
1. Read the text.
2. Find each violation. Record the line, the rule ID, the impact, the problem, and the fix.
3. For the profile `responses`, check R1, R3, and R4 one by one. A response that does not say what it left undone fails R4, even if it has one reading. Report it as R4, not as W4 or W6.
4. Return the review in the format of the section "Output". Do not change any file.

### Mode: rewrite
1. Run the steps of mode `review`.
2. List each requirement of the original text: each action, condition, limit, value, and output. Give each requirement a number.
3. Write the new text. For the profile `prompts`, start it with the language line of L1. Fix each `meaning` finding. Fix each `style` finding if the fix does not change a requirement. Put each value that the original does not give in "Open questions", or in place as `[VALUE NEEDED: <what>]` if the sentence needs it.
4. Check the new text against the list of step 2. For each requirement, find where the new text states it. Compare the strength words one by one: MUST, must, only, never, all, numbers, dates, and limits of time such as "recent". A requirement that lost one of these words is `weakened`.
5. If a requirement is missing, changed, weakened, strengthened, or new, fix the new text. Repeat step 4.
6. Return the review, the preservation check, and the new text.

### Mode: terms
Use this mode to find one concept with two or more names across many files (rule W1), and to propose a `TERMS.md`.

1. List the files to read: Markdown, text, prompts, `SKILL.md`, `AGENTS.md`, `CLAUDE.md`, and the comments and docstrings in code. Skip generated files, lock files, and folders such as `node_modules`, `.git`, `dist`, and `build`. Do not count the files in these folders anywhere in the output.
2. Count the files in the list before you read them. If the list has more than 200 files, ask the user which folders to read.
3. Open each prose file in the list (Markdown, text, prompts). For a code file, a search for its comments and docstrings is enough. MUST NOT skip a file because you think that it is a copy of another file. If you do not read a file, report it as skipped, with the reason.
4. Collect the nouns and verbs that name a concept of the project.
5. Group the names that refer to one concept. Examples: "dataset", "source table", and "input"; "run", "execute", and "trigger" for one job action.
6. For each group, apply the two-readers test: two competent readers could think that the names mean two different things. If they could not, drop the group.
7. For each group, count the uses of each name and record 2 file locations per name. Before you write a location, search that file and confirm that the name is on that line.
8. Propose one term for each group. Prefer the name that the code uses, then the most frequent name.
9. Return the output of the section "Output for terms". Do not change any file.

### Mode: write
1. State the task in one sentence (R1).
2. List the terms that you will use. Use TERMS.md if it exists.
3. Write the text in Readback. If you choose a value that the user did not give, mark it: `[ASSUMED: <value and reason>]`. This includes lengths, limits, counts, and formats.
4. Run the mode `review` on your own text. Fix each `meaning` finding.
5. After the text, list each `[ASSUMED]` value. Ask the user to confirm each one.

## Output for terms

Return a table, with the groups that have the most uses first. In the column "Where", give 2 locations for each name, not for each group:

| Concept | Proposed term | Other names (uses) | Where |
|---|---|---|---|
| The table that the pipeline reads | source table | dataset (14), input (6), raw table (3) | source table: `docs/load.md:12`, `src/load.py:3`. dataset: `prompts/check.md:4`, `docs/design.md:20`. input: `docs/runbook.md:7`, `prompts/check.md:9`. raw table: `docs/design.md:31`, `README.md:15` |

Then give the summary line: `<N> files opened, <S> code files searched for comments only, <M> files skipped, <F> files out of scope (other formats, not in skipped folders), <G> groups found.` After the line, give the reason for each group of skipped files.
Then give a draft `TERMS.md` in the format of [TERMS.template.md](TERMS.template.md), with a "Not:" list for each term.
If you saw a contradiction between files that is not a group of names, list it after the draft, in a section "Other findings". Give 5 items or fewer, each with its file locations. Do not search for these items.
Ask the user to confirm each term before anyone changes a file.

## Output

For `review` and `rewrite`, return a table, with `meaning` findings first:

| Line | Rule | Impact | Problem | Fix |
|---|---|---|---|---|
| 22 | W6 | meaning | "between 0 and 200": reader A keeps a trip of 200 miles, reader B drops it | "0 ≤ `trip_distance_mi` ≤ 200" |
| 8, 14 | S2 | style | 2 sentences have more than 25 words | Split them after "window." and "table." |

Then give a one-line summary: `<N> meaning findings, <M> style findings.`

For `rewrite`, after the table, return the preservation check:

| # | Requirement in the original | Where in the new text | Status |
|---|---|---|---|
| 1 | Drop rows with a duration of 0 or less | Rule 1, item 3 | kept |

Status is `kept`, `clarified` (same requirement, exact wording now), or `open question`. A rewrite with a `missing`, `changed`, `weakened`, `strengthened`, or `new` row is not finished.
Then give the new text in one block. The new text ends with the section "Open questions", if it has any.
