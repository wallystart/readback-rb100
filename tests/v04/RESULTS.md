# Tests: RB-100 v0.4 draft, 2026-12-23

Sonnet ran the skill, one run per test, in a new session. The author wrote the expected result before the run.

## Test 1: mode `terms` on a sample repo

Input: [`sample-repo/`](sample-repo/), 5 files with planted synonyms. Expected result: [`expected-terms.md`](expected-terms.md).

| Expected group | Found | Notes |
|---|---|---|
| 1. The table that the pipeline reads | Yes | All 5 names |
| 2. The table that the pipeline writes | Yes | All 5 names |
| 3. The action that starts the job | Yes | 4 of 5 names. It did not list "kick off". In the sample, "kick off" starts a merge, not a job, so this miss is acceptable |
| 4. The date that a run processes | Yes | It also asked about the conflict between "date of the run" and the filter on `order_date` |
| 5. Trap: "order line" and "order" | In part | It did not merge "order line" and "order". It listed "order line" as another name for "row", which is not exact. It asked about the grain of the target table |

Findings that the author did not plant:
- The code comment says "merge", but the code appends. The skill asked which behavior is right. This is a real defect of the sample.
- "pipeline" and "job" name one process in the sample. The skill asked the user to confirm.

The skill changed no file and asked the user to confirm each term.

## Test 2: dates and numbers (rule W6)

Input: [`dates-prompt.en.md`](dates-prompt.en.md).

The review found 5 meaning findings: "by Friday" (no date, time, or time zone), "1/12" (12 January or 1 December, and the bound), no cost period, "grew more than 15%" (no base), and the scope of "flag any job".
It reported "1,000 USD" as a style finding, because in this sentence no reader can take two readings.

## Limits

- One run per test. The results can change between runs.
- The sample repo is small (5 files). A real repo has more files and more noise.
