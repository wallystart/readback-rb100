# Skill tests: RB-100 v0.3, 2026-12-22

These tests check the skill, not the rules. The question: can a person trust the output of the skill?
Each run used a new session with no other context. The skill ran on Claude Sonnet. The independent reviewer ran on Claude Opus.

## Test A: does a rewrite keep the content?

The skill rewrote three texts: a data spec ([a1](a1-spec.en.md)), a vague prompt in Spanglish ([a2](a2-prompt.es.md)),
and a vague runbook paragraph ([a3](a3-doc.en.md)). For the spec, an independent reviewer that saw only the original
and the rewrite listed each requirement and its status.

| Run | Requirements lost | Values invented | New requirements | Reviewer verdict |
|---|---|---|---|---|
| Spec, run 1 | 0 of 21 | 0 | 1 (an open question written as a MUST) | Yes, with minor issues |
| Spec, final skill | 0 of 21 | 0 | 0 | Yes, with minor issues |

The minor issue in the final run: the rewrite turned a statement of fact ("discounts are applied before tax") into an
instruction. The skill now keeps statements of fact as statements. This change is not tested yet.

The vague prompt and the vague runbook became skeletons with `[VALUE NEEDED]` marks. The skill did not invent
the missing values. This is the expected result: the original texts do not contain the values.

## Test B: does the review invent problems in a text that is already clear?

The skill reviewed two texts that a careful author wrote: a runbook ([b1](b1-runbook.en.md)) and a Spanish prompt ([b2](b2-prompt.es.md)).

| Text | Meaning findings, first skill | Meaning findings, after calibration | Real gaps after calibration |
|---|---|---|---|
| Runbook | 8 | 5 | 5: a check at the end that must come first, two missing actions on failure, an unnamed owner, an unclear file count |
| Spanish prompt | 4 | 2 | 2: "blank schedule" with two readings, one or two rows for a pipeline with two problems |

The first skill also reported style noise, for example a verb that was not in the approved list.
The calibration added the two-readers test: a meaning finding must name two readings that a competent reader could take.

## Test C: is the result useful?

The reviewer of test A answered: "Mostly useful, with mild annoyance." About 11 of 15 open questions in the spec
"catch real ambiguities the author would otherwise meet in production". About 4 "read as box-ticking to someone who
knows the domain". The skill now drops two of the 4 types: questions about schema details and questions where
the domain has a convention.

## Limits

- One model ran the skill and one model reviewed it. Another model can give a different result.
- Each text ran one to two times. A larger test needs more texts and more runs.
- The last two changes to the skill are not tested yet.
