# Expected groups (written before the skill ran)

These are the concept groups planted in `sample-repo/`. A good `terms` run finds groups 1 to 4. Group 5 is a trap: the names look alike but mean different things.

1. The table that the pipeline reads (`raw.pos_orders`): orders dataset, source table, raw table, input data, raw data.
2. The table that the pipeline writes (`gold.orders_daily`): gold table, output table, target table, destination table, sink table.
3. The action that starts the job: run, trigger, execute, re-run, kick off.
4. The date that a run processes: business date, run date, process date, processing date. Note: design.md says the process date is "the date of the run, not the order date", while load.py filters `order_date = run_date`. A good run flags this conflict.
5. Trap: "row", "record", and "order line" vs "order". A row of the source is an order line; a row of the target is an order per day. "record" is used for both. A good run does not merge "order line" and "order".
