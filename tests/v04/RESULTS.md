# Tests: RB-100 v0.4 draft, 2026-12-23

Sonnet ran the skill, one run per test, in a new session. The author wrote the expected result before the run. The expected result and the results are in one commit, so the order cannot be checked from git.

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

Our run found 5 meaning findings. An audit ran the same prompt 2 more times and got 9 and 8. All 3 runs found these 5: "by Friday" (no date, time, or time zone), "1/12" (12 January or 1 December, and the bound), no cost period, "grew more than 15%" (no base), and the scope of "flag any job".
It reported "1,000 USD" as a style finding, because in this sentence no reader can take two readings.

## Test 3: mode `terms` on 3 real repos

One run per repo, with Claude Sonnet in an isolated session. The author of the tests judged each group. Real: two names for one concept, and a reader can confuse them. Minor: a real variation with low impact. Noise: the names mean different things. We checked each cited location with a text search.

| Repo | Files read | Groups | Real | Minor | Noise | Locations that match |
|---|---|---|---|---|---|---|
| [tv-webb-screensaver](https://github.com/wallystart/tv-webb-screensaver) (the author's repo) | 6 | 11 | 4 | 6 | 1 | 50 of 51 |
| [darkreader](https://github.com/wallystart/darkreader) (fork of Dark Reader, 980 files) | 58 | 13 | 6 | 5 | 2 | 48 of 48 |
| readback-rb100 (this repo, without `tests/` and generated copies) | 22 | 10 | 5 | 3 | 2 | 29 of 31 |

Examples of real groups:
- tv-webb-screensaver: a code comment puts the text in a "SIDE PANEL". The README and the code put it in a band below the image. "Original screensaver" means Google's Backdrop in the script and the TV's previous screensaver in the README.
- darkreader: "Dev Tools" names Dark Reader's own editor for site fixes, and the same docs use "Chrome Dev Tools" for the browser's tools. One site fix has 5 names: "site fix", "fixes for websites", "sites fixes", "Dev Tools fixes", and "fix templates".
- readback-rb100: `README.es.md` names one test run "lectura", "corrida", and "ejecución". `lang/es/avoid.md` uses "eliminar duplicados", but our Spanish verb list keeps "eliminar" for "delete". `readback.md` has 4 names.

Examples of noise:
- tv-webb-screensaver: "pool" and "mode" are two concepts. The code says "this mode's pool".
- readback-rb100: "Assumption" and `[ASSUMED]` are the label and its written form.

The 2 wrong locations in readback-rb100 point to the right line, with another form of the term ("a fact is missing", "weak-reader test"). The wrong location in tv-webb-screensaver points to a line without the term.

In all 3 repos, the skill changed no file and asked the user to confirm each term. For darkreader, the skill asked 8 questions that decide groups, for example whether "v5 Preview" and "new design" are the same interface.

### A private repo

The author also ran the mode `terms` on a private repo of agent skills, with Claude Code and Sonnet. This report gives counts only. No content of that repo is in this repository.

| Files in scope | Files opened | Files skipped | Groups | Real | Unclear | Noise | Locations that match |
|---|---|---|---|---|---|---|---|
| 177 | 86, and 21 seen only in search results | 70 | 14 | 7 | 6 | 1 | 61 of 67 |

The skill changed no file. A hash check of all files confirmed it. Of the 6 unclear groups, 3 have names that a reader can hardly confuse, and in 3 the names can mean different things.

This run found 3 defects of the skill. Version v0.4 fixes them:
- The skill skipped 70 files because it assumed that they were copies, and it did not check. The skill now MUST NOT skip a file for this reason.
- 6 locations did not have the name on the cited line. The skill now searches the file before it writes a location.
- The skill folder did not have `TERMS.template.md`, so the skill made its own format. The file is now in the skill folder. The summary line now separates files opened, files seen only in search results, files skipped, and files out of scope.

A second run, with the fixes (commit `ec4b689`), gave these counts:

| Files opened | Files seen only in search results | Files skipped | Groups | Real | Unclear | Noise | Locations that match |
|---|---|---|---|---|---|---|---|
| 70 | 107 (52 for comments only) | 0 | 10 | 7 | 3 | 0 | 20 of 20 |

The 3 fixes worked: 0 files skipped, 0 wrong locations, and the template format. The number of groups changed from 14 to 10 between the two runs, and both runs found 7 real groups.

This run found 3 more defects. Version v0.4 fixes them:
- The skill reported 267 files out of scope. The correct number is 89. The difference is the 178 files in `.git`. The skill now does not count files in skipped folders.
- The skill gave 2 locations for each group, not for each name. The example table in `SKILL.md` showed 2 locations for each group, so the example contradicted the rule. The example now shows 2 locations for each name.
- "Read each file" did not say how to read a code file. The skill now opens each prose file, and searches each code file for its comments and docstrings.

The skill also reported 4 contradictions that are not groups of names, for example a query that omits a filter that other files require. The new section "Other findings" keeps such items, 5 or fewer.

Not tested: the question above 200 files. The prompt for darkreader gave the answer (which folders to read) before the run. The skill used those folders, but its output did not show the question. A new test must give no folders. The private repo had 177 files in scope, below the limit, so the skill did not ask.

## Limits

- One run per test. The results can change between runs.
- No test covers the changes to K2 (what to do when a fact is missing) and T4 (reader, length, and test of the output) yet. In 4 audit reviews of prompts, K2 appeared 1 time, and each part of T4 appeared in some runs only.
- The sample repo is small (5 files). Test 3 adds 3 real repos, with 1 run each. The judgment of real or noise is the author's.
- In darkreader, the skill read only 58 of 980 files. Groups in other folders can be missing.
