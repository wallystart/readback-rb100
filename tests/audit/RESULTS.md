# External audit, 2026-12-22

A separate Claude Code session audited the repo at commit `2d58c3d`. The session wrote 4 new test texts before it read
`examples/` and `tests/v03/`. The session had read an earlier version of `tests/weak-reader/`, so its texts were not fully
independent of the earlier tests. Each model run used `claude -p` in a new session. In total: 12 runs.

The texts and the raw outputs stay with the auditor. They are not published here.

## Results of the skill on new texts

| Text | Mode | Meaning findings | Style findings | Requirements lost or changed | Values invented |
|---|---|---|---|---|---|
| Clear runbook | review | 5 | 3 | — | — |
| Prompt in Spanish with English words | review | 8 | 4 | — | — |
| Vague prompt | rewrite | 13 | 4 | 0 lost, 3 weakened, 1 changed, of 15 | 0 values. 1 new requirement: the order of the steps |
| Data spec | rewrite | 6 | 4 | 0 of 18 | 0 |

- The auditor judged 3 of the 5 meaning findings on the clear runbook as real gaps. The author had not seen one of them.
  Two steps always used the same server, but the next rotation used the other server.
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

## Claims of the README

The audit found that the README said more than the tests showed. The README of v0.3.1 fixes each of these claims:

- "Every answer reads back the task": the rule R1 applies only to long or risky tasks.
- The first example showed values that the skill does not invent. The README now shows the question of the skill.
- "An independent reviewer compared each rewrite": Claude Opus compared 1 of 3 rewrites.
- The numbers after the calibration came from the texts that we used to calibrate.
- "Two models": the tests used three models.
- "In our test on a real spec": the repo has no evidence for this claim. The README no longer says it.
- The Vale styles found less than the README said, and the Spanish install steps failed.
