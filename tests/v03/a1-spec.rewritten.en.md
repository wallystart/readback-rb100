# Spec: daily_sales

## Description
`daily_sales` is a cleaned, daily table of store sales. The finance dashboards use this table.

The job should refresh `daily_sales` every morning. The job SHOULD complete the refresh before 7 AM [VALUE NEEDED: time zone of 7 AM]. The goal is that the managers see yesterday's numbers when they log in.

## Source
The job reads from `raw.pos_transactions`. Each record is a line item of a receipt. The same table contains returns, with negative quantities.

If netting is possible [VALUE NEEDED: when netting is possible], the job SHOULD net each return against the original sale.

## Rules
1. The job MUST count only completed transactions (`status = 'C'`). The job MUST exclude voided transactions.
2. The job MUST exclude test stores (`store_id` between 9000 and 9999).
3. The job MUST convert amounts from the store's local currency to USD. Use the rate of the transaction date.
    - If no rate exists for that date, use the most recent previous rate that is 3 days old or less.
    - If that previous rate does not exist, the job MUST send the row to the quarantine table.
4. The job MUST apply discounts before tax.
5. The job MUST exclude tips, because tips are not part of sales. Tips exist only for the cafe stores.
6. A day is the store's local calendar day, not the UTC day.
7. If the total of `net_sales_usd` differs by more than 0.5% from the finance control total, the job MUST fail. [VALUE NEEDED: scope of the total, for example one day or the full table]

## Output
One row per store and day, with these values:

- `gross_sales_usd`: [VALUE NEEDED: formula, including discounts and tax]
- `net_sales_usd`: [VALUE NEEDED: formula, including discounts, tax, and returns]
- `returns_usd`: [VALUE NEEDED: formula and sign]
- `transaction_count`: [VALUE NEEDED: what one transaction is (receipt or line item), and whether returns count]

## Open questions
- Is the refresh every morning a MUST or a SHOULD?
- If a return and the original sale have different days, which day's row shows the return?
- What does the job do with a return that it cannot net?
- If the total check fails, can the dashboards see the new data?
- Where do the exchange rates and the finance control total come from?
- Which columns or tables give the transaction time, the store's time zone, and the store's currency?
- How does the job identify cafe stores and tips?
- In rule 3, is "the row" one line item of `raw.pos_transactions`?
