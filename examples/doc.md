# Example: a runbook paragraph

Profile: `docs`.

## Before

> If the nightly job fails, it should usually be re-run, but be careful with large
> backfills since they may cause duplicates. Ideally check the logs first and make
> sure the source is OK before retrying, i.e. the files have landed properly.

## After

> Note: the author wrote the values in the After text. The skill does not invent values: it asks for them, or it marks them `[VALUE NEEDED]`.

> If the nightly job fails, do these steps:
>
> 1. Read the job log. Find the first error.
> 2. Check that the source folder has 24 files for the run date.
> 3. If the source folder has fewer than 24 files, stop. Report the missing files to the data owner.
> 4. If the run date is more than 3 days old, stop. This is a backfill. Follow the backfill runbook.
> 5. Run the job again.
>
> Warning: A backfill can write duplicate rows. Do not run a backfill from this runbook.

## What changed

| Rule | Change |
|---|---|
| W4 | Removed "should", "usually", "be careful", "large", "may", "ideally", "make sure", "properly", "i.e.". |
| W6 | "landed properly" is now "24 files for the run date". "large backfills" is now "more than 3 days old". |
| T1 | The steps are numbered. |
| T2 | The warning is separate from the steps. |
| K3 | Steps 3 and 4 say when to stop and who to tell. |
