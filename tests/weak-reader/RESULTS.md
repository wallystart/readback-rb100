# Weak-reader test: Spanish prompt, 2026-12-21

This test applies the weak-reader test of SPEC section 5 to the example in
[`examples/es/prompt.es.md`](../../examples/es/prompt.es.md).

## Method

1. Three prompts with the same task: [before](prompt-before.es.txt), [after v1](prompt-after-v1.es.txt), and [after v2](prompt-after-v2.es.txt).
2. The model is Claude Haiku, a small model. Each prompt ran 3 times, in 3 new sessions.
3. Each run got the same [harness](harness.txt). The harness asks for 5 sections: actions, assumptions, stop conditions, languages, and a PySpark code skeleton. The model does not run anything.
4. A reviewer compared the 3 runs of each prompt. The question: do the 3 runs read the same task?

The test is small: 9 runs, one task, one model. It shows a direction. It does not prove a general result.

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

## Run the test again

1. Put a prompt in the place of `{prompt}` in [harness.txt](harness.txt).
2. Send the result to a small model 3 times, in 3 new sessions.
3. Compare the sections A, B, and E of the 3 answers.
