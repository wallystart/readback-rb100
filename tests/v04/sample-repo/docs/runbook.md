# Runbook

If the nightly job fails, open the job in the Jobs UI and execute it again with "Repair run".

Before you re-run, check that the source table has rows for the business date. If the raw table is empty, the upstream extract did not land; tell the data owner.

After the load, the output table must have one record per order.
