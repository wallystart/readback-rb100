# Weak-reader tests: Spanish prompt, 2026-12-21

This test applies the weak-reader test of SPEC section 5 to the example in
[`examples/es/prompt.es.md`](../../examples/es/prompt.es.md).

## Method

1. Three prompts with the same task: [before](prompt-before.es.txt), [after v1](prompt-after-v1.es.txt), and [after v2](prompt-after-v2.es.txt).
2. The model is Claude Haiku, a small model. Each prompt ran 3 times, in 3 new sessions.
3. Each run got the same [harness](harness.txt). The harness asks for 5 sections: actions, assumptions, stop conditions, languages, and a PySpark code skeleton. The model does not run anything.
4. A reviewer compared the 3 runs of each prompt. The question: do the 3 runs read the same task?

The tests are small: one task, one model, 15 runs in total. They show a direction. They do not prove a general result.

## Results

| Measure | Before (Spanglish, vague) | After v1 (RB-100 v0.2 draft) | After v2 (RB-100 v0.2) |
|---|---|---|---|
| Runs with the same sequence of actions | 0 of 3 (11, 12, and 16 actions, different order) | 3 of 3 | 3 of 3 |
| Meaning of "merge" | Guessed in 3 of 3 (left join, with invented dedup rules) | Defined | Defined |
| Deploy target | 3 different readings (production with approval, test, unknown) | `staging`, 3 of 3 | `staging`, with the exact command, 3 of 3 |
| Invented columns (`updated_at`, `ingested_at`) | 3 of 3 | 0 of 3 | 0 of 3 |
| Values of `status` | — | 3 different sets: OK/STOP, PASS/FAIL, PASSED/STOPPED | `PASS`/`FAIL`, 3 of 3 |
| Unit of the duplicate count | — | Guessed in 3 of 3 (rows or keys) | Keys, 3 of 3 |
| Place of the empty-table check | — | Guessed in 3 of 3 | Step 2, 3 of 3 |
| Spanish text inside code values | — | 2 of 3 runs put "tabla de origen vacía" in a status value | 0 of 3 |
| Response language | Spanish, 3 of 3 (1 run: "español rioplatense") | Spanish, 3 of 3 | Spanish, 3 of 3 |
| Code identifiers and comments in English | 3 of 3 | 3 of 3 | 3 of 3 |

The number of listed assumptions did not drop much (10 to 11 per run before, 8 to 11 after).
The type of assumption changed. Before: assumptions about the task itself (which tables, which keys,
what "merge" means, where to deploy). After v2: assumptions about details (the function signature,
where the listed rows go).

## Changes to the spec from this test

The after-v1 runs found 5 gaps. Each gap became a rule change in RB-100 v0.2:

| Gap in after v1 | Change |
|---|---|
| A check was in the rules list, with no place in the steps. All 3 runs guessed when to run it. | New rule T6: put checks in the steps. |
| "Count the rows with a repeated key" can count rows or keys. | W6: name the unit of each count. |
| The output had no list of status values. Each run invented a set. | T4: list all values of a fixed field. |
| Two runs put a Spanish message inside a code value. | L2: values that code compares are code, in English. Messages for people use the response language. |
| The function signature was not defined. 2 runs used DataFrames, 1 run used a SparkSession. Found in after v2. | The example now gives the signature (rule T4: state the inputs). |

## Test 2: same information, different style

Test 1 has a weakness: the Readback version also has more information than the vague version.
Test 2 separates the two variables.

1. Two prompts with the same facts: [free style](prompt-same-info-free-style.es.txt) and [Readback v3](prompt-after-v3.es.txt).
   The free-style prompt is one paragraph in Spanglish, with synonyms ("records", "keys", "dataset") and conditions in the middle of sentences.
   It contains every fact of the Readback version: tables, key, null rule, order of checks, deploy command, signature, columns, and values.
2. Same model (Claude Haiku), same harness, 3 runs for each prompt.

| Measure | Free style, same information | Readback v3 |
|---|---|---|
| Unit of the duplicate count (keys) | 3 of 3 | 3 of 3 |
| Null `customer_id` counts as no customer | 3 of 3 | 3 of 3 |
| `status` values `PASS`/`FAIL` | 3 of 3 | 3 of 3 |
| Function signature as given | 3 of 3 | 3 of 3 |
| Deploy outside the function | 3 of 3 | 3 of 3 |
| The function stops after the first failed check | 0 of 3 (all runs compute all 3 checks) | 3 of 3 |
| Runs that report a conflict between "read-only" and the deploy | 3 of 3 | 0 of 3 |
| Order of actions is coherent (deploy is the last action) | 1 of 3 | 3 of 3 |
| Runs that report a contradiction between "list the rows" and "the function does not list rows" | 0 of 3 | 3 of 3 |

### What test 2 shows

- **Most of the gain comes from the information.** With the same facts, the free-style prompt and the Readback prompt
  give the same answer on 5 of 9 measures. The rules of Readback (W6, T4, K2, K3) make the author write these facts.
  The checklist is the main value.
- **The style still changes the result on control flow and scope.** The free style says "stop" in the middle of a
  paragraph: 0 of 3 runs put the stops in the function. The numbered steps of Readback (T1, T6): 3 of 3.
  The free style says "all of this is read-only": 3 of 3 runs saw a conflict with the deploy.
  The Readback rule names its scope, "MUST NOT write to any table": 0 of 3.
- **Readback made the contradiction visible.** Both prompts said "list the rows" and "the function does not list rows".
  In the free style, the runs resolved the conflict silently. In the numbered steps, 3 of 3 runs reported it.
  The author fixed it in [v4](prompt-after-v4.es.txt). v4 is not tested yet.

### Changes to the spec from test 2

| Finding | Change |
|---|---|
| A step and the output section gave different instructions. | T3: a step and an output section that disagree are two copies of one rule. New contradiction test in SPEC section 5. |
| "All of this is read-only" had no clear scope. | K4: give the scope of each rule. |

## Run the test again

1. Put a prompt in the place of `{prompt}` in [harness.txt](harness.txt).
2. Send the result to a small model 3 times, in 3 new sessions.
3. Compare the sections A, B, and E of the 3 answers.
