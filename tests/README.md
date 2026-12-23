# Tests

All tests used Claude models (Haiku, Sonnet, Opus). Each model run used a new session with no other context.
The tests are small. They show a direction. They do not prove a general result.

| Test | What it checks | Files |
|---|---|---|
| 1. Vague prompt against Readback prompt | Do 3 runs of a small model read the same task? | [`weak-reader/RESULTS.md`](weak-reader/RESULTS.md) |
| 2. Same information, free style against Readback | Is the gain from the information or from the style? | [`weak-reader/RESULTS.md`](weak-reader/RESULTS.md) |
| 3. The skill | Does a rewrite keep the content? Does a review invent problems? | [`v03/RESULTS.md`](v03/RESULTS.md) |
| 4. Audits | A separate Claude Code session that the author started tests the skill on new texts and checks each claim of the README | [`audit/RESULTS.md`](audit/RESULTS.md) |
| 5. v0.4 draft | The mode `terms` and the rules for dates and numbers | [`v04/RESULTS.md`](v04/RESULTS.md) |
| 6. Other models | The page of rules with ChatGPT and Gemini | [`other-models/RESULTS.md`](other-models/RESULTS.md) |

Raw outputs: this repo does not publish the outputs of the tests. It publishes the prompts, the harness, and the input texts of tests 1 to 3.

## Open problems

| Problem | Found in | Status |
|---|---|---|
| A rewrite weakened requirements of a vague prompt: 3 of 15 in the first audit, 1 of 16 in the second. The preservation check listed them as open questions, not as weakened. | Test 4 | Open. Fewer in the second audit, on different texts. |
| On a clear text, 1 to 3 meaning findings were noise. Two runs on the same text gave 3 and 6 findings. | Test 4 | Open. |
| A data spec had an undefined case ("late" delivery) that the skill did not find. | Test 4 | Open. |
| In `write`, the skill chose values and did not mark them. | Test 4 | The skill now marks each choice as an assumption. Not tested again. |
| A meaning finding did not name two readings, against the skill rule. | Test 4 | Open. |
| A rewrite of a prompt left out the language line (L1). One run then wrote code comments in Spanish. | Test 4 | Fixed: the second audit found the line. |
| A rewrite turned a statement of fact into an instruction. | Test 3 | The skill now keeps statements of fact. Not tested again. |
| We calibrated the review of clear texts with the same texts that measured it. | Test 3 | Test 4 used new texts. |
| The review is not stable. An audit ran one review 5 times: 5, 6, 6, 6, and 7 meaning findings. A real gap (what to do if a restore fails) appeared in 2 of 5 runs. Two findings that the auditor judged as noise appeared in 5 of 5 runs. | Audit of v0.4 | Open. |
| In the profile `responses`, the review did not apply R4 in 2 of 2 runs. | Audit of v0.4 | The skill now checks R1, R3, and R4 one by one. Not tested again. |
| The changes to K2 and T4 in v0.4 had no test. | Audit of v0.4 | In part: in test 6, ChatGPT and Gemini applied K2 and T4. |
| ChatGPT and Gemini, with the page of rules only, invented values in their rewrites. | Test 6 | Fixed: after `readback.md` got rules for a rewrite, both models invented 0 values (1 run each). |
| Most tests used one family of models. Test 6 used ChatGPT and Gemini, 1 run each. | All | Open. More tests with other models are welcome. |
| The Vale styles miss irregular passives and most mixed-language sentences. | Test 4 | Documented as a limit. |
