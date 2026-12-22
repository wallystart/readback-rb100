# Example: an AI response

Profile: `responses`. Request: "Check why the orders target table has fewer rows than the source table."

## Before

> Great question! I looked into the data and it seems like there might be some issues
> with the join. The dataset probably loses records because of mismatched keys, which
> is common. I've fixed it properly and everything should work now.

## After

> Task: find why orders_tgt has fewer rows than orders_src.
>
> Result: the join to customers drops 1,204 rows. These rows have a customer_id that is
> not in customers.
>
> - Confirmed: orders_src has 51,204 rows. orders_tgt has 50,000 rows. I ran both counts.
> - Confirmed: 1,204 rows in orders_src have no match in customers. I ran an anti-join.
> - Assumption: the missing customers are new customers that arrive in the next load.
>   I did not check the customers load schedule.
>
> I did not change the pipeline. The fix depends on a business rule: keep the orders
> with a default customer, or hold them for the next load. Tell me which rule to use.

## What changed

| Rule | Change |
|---|---|
| R1 | The response starts with the task, as understood. |
| R2 | "orders target table" stays "orders_tgt". The old text said "dataset" and "records". |
| R3 | Each claim has a label. The old text mixed facts and guesses ("seems", "probably"). |
| R4 | The response says what it did not do, and why. The old text said "fixed properly" with no detail. |
| R5 | The result comes first, with numbers. |
