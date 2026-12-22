# Audits, 2026-12-22

A separate Claude Code session that the author started ran two audits. It is not an independent third party.

## First audit

The session audited the repo at commit `2d58c3d`. The session wrote 4 new test texts before it read
`examples/` and `tests/v03/`. The session had read an earlier version of `tests/weak-reader/`, so its texts were not fully
independent of the earlier tests. Each model run used `claude -p` in a new session. In total: 12 runs.

The texts and the raw outputs stay with the auditor. They are not published here.

## Results of the skill on new texts

| Text | Mode | Meaning findings | Style findings | Requirements lost or changed | Values invented |
|---|---|---|---|---|---|
| Clear runbook | review | 5 | 3 | — | — |
| Prompt in Spanish with English words | review | 8 | 4 | — | — |
| Vague prompt | rewrite | 13 | 4 | 0 lost, 3 weakened, 1 changed, of 15. The skill listed the 3 weakened requirements as open questions, not as weakened. | 0 values. 1 new requirement: the order of the steps |
| Data spec | rewrite | 6 | 4 | 0 of 18 | 0 |

- The auditor judged 3 of the 5 meaning findings on the clear runbook as real gaps. The auditor wrote the runbook and had not
  seen one of the gaps: two steps always used the database user `billing_b`, but the next rotation used `billing_a`.
  The auditor judged 2 as noise.
- On the vague prompt, the self-check of the skill did not see its own changes. Example: the word "recent" left the
  exchange-rate rule, and the skill reported it only as an open question.

## Weak-reader test on the new vague prompt

Haiku, 3 runs on the original and 3 runs on the rewrite.

| Measure | Original | Rewrite |
|---|---|---|
| Same order of the main steps | No (14, 18, and 14 actions) | Yes, 3 of 3 (15, 12, and 12 actions) |
| Threshold for a large invoice | Invented in 3 of 3 runs: 50,000, 50,000, and 100,000 USD | Not invented, 3 of 3 |
| Stops for missing values | No | Yes, 3 of 3 |

The rewrite did not make the 3 runs agree on every detail. Two runs removed duplicates by `invoice_id`, and one run by the
full row. All 3 runs assumed 3 retries, because one step had no limit. The rewrite left out the language line, and one run
wrote code comments in Spanish.

## Claims of the README, first audit

The audit found that the README said more than the tests showed. The README of v0.3.1 fixes each of these claims:

- "Every answer reads back the task": the rule R1 applies only to long or risky tasks.
- The first example showed values that the skill does not invent. The README now shows the question of the skill.
- "An independent reviewer compared each rewrite": Claude Opus compared 1 of 3 rewrites.
- The numbers after the calibration came from the texts that we used to calibrate.
- "Two models": the tests used three models.
- "In our test on a real spec": the repo has no evidence for this claim. The README no longer says it.
- The Vale styles found less than the README said, and the Spanish install steps failed.

## Second audit

The session audited commit `4b79619` (v0.3.1) with 4 new texts. In total: 15 runs with `claude -p`.
Verdict of the auditor: safe to publish, after 5 fixes to the README. Version v0.3.2 makes these fixes.

| Text | Mode | Meaning findings | Style findings | Requirements lost or changed | Values invented |
|---|---|---|---|---|---|
| Clear runbook | review | 3 | 1 | — | — |
| Prompt in Spanish with English words | review | 13 | 4 | — | — |
| Vague prompt | rewrite | 11 | 2 | 1 weakened of 16 | 0 |
| Data spec | rewrite | 8 | 5 | 1 weakened of 19 | 0 |

- Noise on the clear runbook: 1 of 3 meaning findings, in the auditor's judgment. A second run on the same text, with no mode,
  gave 6 findings, and the auditor judged 3 of them as noise. The results of the skill change between runs.
- The skill did not find an undefined case in the data spec: the spec never defines a "late" delivery. Opus found it.
- In mode `write`, the skill chose 2 values (a limit of 10 examples and the handling of NULL values). It said so, but it did not mark them.
- Weak-reader test on the new vague prompt: with the original, 2 of 3 runs invented a threshold. With the rewrite, 0 of 3.
  The 3 runs of the rewrite followed the same order of steps. They still differed on one decision, which the rewrite left as an open question.
