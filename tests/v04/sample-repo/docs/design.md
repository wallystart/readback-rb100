# Design

The input data comes from `raw.pos_orders`. Each row is an order line. The pipeline deduplicates lines on the business key and writes `gold.orders_daily`.

The target table keeps one row per order and day. The process date is the date of the run, not the order date.
