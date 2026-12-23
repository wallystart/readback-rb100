# Test with other models, 2026-12-23

The author pasted `readback.md` (v0.4 draft, commit `ef8bc8d`) and [`../v04/dates-prompt.en.md`](../v04/dates-prompt.en.md) into ChatGPT and Gemini,
and asked for a review. One run per model. The skill was not used: only the page of rules.

## What both models found

| Problem in the prompt | ChatGPT | Gemini |
|---|---|---|
| `by Friday` has no date, time, or time zone | Yes | Yes |
| `1/12` can read in two ways | Yes | Yes |
| "grew more than 15%" has no base | Yes | Yes |
| No rule for a missing fact (K2) | Yes | Yes |
| No stop condition (K3) | Yes | Yes |
| No output format, length, or test (T4) | Yes | Yes |

This is the first test of the rules with models that are not Claude. It is also the first test of the v0.4 changes to K2 and T4.

## What went wrong in the rewrites

Both models invented values in their rewrites:

- ChatGPT chose `2026-12-01` for `1/12`. In the same answer, it said that `1/12` needs confirmation and that it did not assume any value.
- Gemini invented a date range, a deadline with a time zone, a limit of 50 words, and an error code.
  It also changed "cost per job" (a sum) to "count cost per job".

Both models also gave the wrong impact or rule to 1 or more findings. For example, ChatGPT reported "add a note" as a W3 problem.

## Cause and fix

The rule "do not invent a value" was in the skill (`SKILL.md`) only, not in `readback.md`.
A model that gets only the page of rules does not get this rule.
The fix: `readback.md` now has a section "When you review or rewrite a text", with 3 rules.
The rules: do not invent a value, keep the meaning, and do not choose between two readings. This fix is not tested yet.

## Limits

- One run per model, and one prompt.
- The author ran the test by hand and copied the answers. The raw answers are not published.
