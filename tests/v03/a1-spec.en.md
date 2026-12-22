# Spec: daily_sales

## Description
A cleaned, daily table of store sales that the finance dashboards use. It should be refreshed every morning, ideally before 7 AM, so that the managers see yesterday's numbers when they log in.

## Source
Reads from raw.pos_transactions. Each record is a line item of a receipt. Returns are in the same table, with negative quantities, and they should be netted against the original sale where possible.

## Rules
1. Only completed transactions count (status = 'C'); voided ones are ignored, and so are test stores (store_id between 9000 and 9999).
2. Amounts are in the store's local currency and must be converted to USD using the rate of the transaction date. If no rate exists for that date, use the most recent previous rate, but not older than 3 days — otherwise the row goes to the quarantine table.
3. Discounts are applied before tax. Tips, which only exist for the cafe stores, are not part of sales and must be excluded.
4. A day is the store's local calendar day, not UTC.

## Output
One row per store and day, with gross_sales_usd, net_sales_usd, returns_usd, and transaction_count. The job must fail if the total of net_sales_usd differs by more than 0.5% from the finance control total.
