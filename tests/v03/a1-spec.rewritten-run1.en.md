# Spec: daily_sales

## Description
`daily_sales` is a cleaned, daily table of store sales. The finance dashboards use `daily_sales`.

Goal: the managers see yesterday's numbers when they log in.
- The job SHOULD refresh `daily_sales` every morning.
- The job SHOULD finish the refresh before 7 AM [VALUE NEEDED: time zone of 7 AM].

## Source
The job reads `raw.pos_transactions`. Each record is one line item of a receipt. The same table contains the returns. A return has a negative quantity.

The job reads the exchange rates from [VALUE NEEDED: source of the exchange rates].

## Rules
Only the cafe stores have tips.

1. Transactions and stores
   - MUST include only completed transactions (`status = 'C'`).
   - MUST NOT include voided transactions.
   - MUST NOT include test stores: `store_id` between 9000 and 9999 [VALUE NEEDED: are 9000 and 9999 test stores].
2. Returns
   - If [VALUE NEEDED: condition that makes netting possible], SHOULD net the return against its original sale.
   - MUST assign a netted return to the day of [VALUE NEEDED: the original sale or the return].
   - For a return that is not netted, [VALUE NEEDED: action].
3. Currency
   - MUST convert each amount from the store's local currency to USD.
   - If a rate exists for the transaction date, MUST use that rate.
   - If no rate exists for the transaction date, MUST use the latest previous rate, at most 3 days old [VALUE NEEDED: calendar days or business days].
   - If no permitted rate exists, MUST write the line item to the quarantine table [VALUE NEEDED: name of the quarantine table].
4. Discounts and tips
   - MUST apply discounts before tax.
   - MUST NOT include tips in sales.
5. Days
   - MUST use the store's local calendar day as the day.
   - MUST NOT use the UTC day.

## Output
MUST write one row per store and day, with these columns:
- `gross_sales_usd`: [VALUE NEEDED: formula, with or without discounts and tax]
- `net_sales_usd`: [VALUE NEEDED: formula, with or without tax]
- `returns_usd`: [VALUE NEEDED: formula, and positive or negative sign]
- `transaction_count`: [VALUE NEEDED: unit of the count (receipts or line items), and whether returns count]

## Final check
1. Compare the total of `net_sales_usd` with the finance control total [VALUE NEEDED: source of the control total, and period and stores of the total].
2. If the two totals differ by more than 0.5% of the finance control total, the job MUST fail.

If the check fails, [VALUE NEEDED: keep or do not publish the new rows of `daily_sales`].
