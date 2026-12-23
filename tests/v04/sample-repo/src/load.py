def load_orders(spark, run_date):
    """Load the source table into the gold table for one processing date."""
    # Read the raw data for the business date
    src = spark.table("raw.pos_orders").where(f"order_date = '{run_date}'")
    # Kick off the merge into the sink table
    src.write.mode("append").saveAsTable("gold.orders_daily")
