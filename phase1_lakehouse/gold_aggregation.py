# To read the data from the silver table
silver_path = "abfss://silver@globalmartlake2026.dfs.core.windows.net/electronics_sales"
silver_df = spark.read.format("delta").load(silver_path)
silver_df.show(5)


# Import required functions
from pyspark.sql.functions import count, avg
# Create the gold table and group by category and product id
gold_df = silver_df.groupBy("category", "product_id").agg(
    # Count the number of records
    count("*").alias("record_count"),
    # Calculate the average of the primary metric
    avg("primary_metric").alias("avg_primary_metric"),
    # Calculate the average of the secondary metric
    avg("secondary_metric").alias("avg_secondary_metric"),
    # Calculate the positive target rate
    avg("target_label").alias("positive_target_rate")
)
gold_df.show(5)


# To read the schema
gold_df.printSchema()
# To get the total count
print("Gold record count:", gold_df.count())


# Now save the aggrgated file
gold_path = "abfss://gold@globalmartlake2026.dfs.core.windows.net/electronics_sales"
# Write the data to the gold table in delta format and overwrite if it exists already.
gold_df.write.format("delta").mode("overwrite").save(gold_path)


# Gold Schema and record count
gold_delta_df = spark.read.format("delta").load(gold_path)
gold_delta_df.show()
gold_delta_df.printSchema()
print("Gold record count:", gold_delta_df.count())


# Calculate the sum of aggregated records, this is just to double check
from pyspark.sql.functions import sum
gold_delta_df.agg(
    sum("record_count").alias("total_records")
).show()
