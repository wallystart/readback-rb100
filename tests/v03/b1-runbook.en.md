# Runbook: restart the ingestion job

Use this runbook when the job `ingest_orders` fails.

1. Open the job run in the Jobs UI. Read the error of the first failed task.
2. If the error is `PERMISSION_DENIED`, stop. Send the error to the platform team in #data-platform.
3. Check that the folder `/Volumes/raw/orders/landing/` has 24 files for the run date.
4. If the folder has fewer than 24 files, stop. Report the missing hours to the data owner.
5. Click "Repair run". Select only the failed tasks.
6. Wait for the run to finish. The run takes 10 to 15 minutes.
7. Run the query in `checks/orders_count.sql` for the run date. The result must be greater than 0.

Do not run this runbook for dates more than 3 days old. Those runs are backfills and follow the backfill runbook.
