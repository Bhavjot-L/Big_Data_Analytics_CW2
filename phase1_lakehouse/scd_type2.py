# 1. To read the file (silver is chosen because it contains cleaned, validated and standarised data)
# Including the product ID, scd value and event timestamp.
silver_path = "abfss://silver@globalmartlake2026.dfs.core.windows.net/electronics_sales"
silver_df = spark.read.format("delta").load(silver_path)
silver_df.show()


# 2. Importing the necessary libraries
from pyspark.sql.functions import col, lit
scd_df = silver_df.select(
    "product_id",
    "scd_value",
    "event_timestamp"
)
scd_df.show()
print("Total records:", scd_df.count())


# 3. Creating the dimension table using the SCD table
dim_df = scd_df.withColumns({
    "valid_from": col("event_timestamp"),
    "valid_to": lit(None).cast("timestamp"),
    "is_current": lit(True)
})
# Dropping the event_timestamp column
dim_df = dim_df.drop("event_timestamp")
dim_df.show()
dim_df.printSchema()


# 4. Save the file before syntheticly changing up to 500 batch distint products
dim_path = "abfss://gold@globalmartlake2026.dfs.core.windows.net/Dim_ProductState"
dim_df.write.format("delta").mode("overwrite").save(dim_path)


# 5. To inspect or verify the saved data
dim_delta_df = spark.read.format("delta").load(dim_path)
dim_delta_df.show(5)
print("Total records:", dim_delta_df.count())
print("Active records:", dim_delta_df.filter(col("is_current") == True).count())


# 6. Syntheticly changing up to 500 batch distinct products
from pyspark.sql.functions import expr, round
changes_df = dim_delta_df.orderBy("product_id").limit(500) # Selecting 500 distinct products
changes_df = changes_df.withColumns({ # changing the SCD value and the valid_from date
    "scd_value": round(col("scd_value") * 1.10, 2), # Increasing the SCD value by 10
    "valid_from": expr("valid_from + INTERVAL 30 DAYS") # Increasing the valid_from date by 30 days
})
changes_df.show()
print("Number of synthetic changes:", changes_df.count())
# Keeping the original Kaggle dataset unchanged.


# 7. 
from delta.tables import DeltaTable
dim_table = DeltaTable.forPath(spark, dim_path)
# Create Rows for Updating Old Records
staged_updates = changes_df.withColumn(
    "merge_key", col("product_id")
)
# Create Rows for Inserting New Records
staged_inserts = changes_df.withColumn(
    "merge_key", lit(None).cast("string")
)
# Combine both sets of records
staged_df = staged_updates.unionByName(staged_inserts)
staged_df.show()
print("Staged records:", staged_df.count())


# 8. Match the source to the target
dim_table.alias("target").merge(
    staged_df.alias("source"),
    "target.product_id = source.merge_key AND target.is_current = true"
).whenMatchedUpdate( # Removing the old version (merge keys)
    condition="target.scd_value <> source.scd_value",
    set={
        "valid_to": "source.valid_from",
        "is_current": "false"
    }
).whenNotMatchedInsert( # Inserting the new version (merge keys)
    values={
        "product_id": "source.product_id",
        "scd_value": "source.scd_value",
        "valid_from": "source.valid_from",
        "valid_to": "source.valid_to",
        "is_current": "source.is_current"
    }
).execute()

# 9. To preview and check the row count
updated_dim_df = spark.read.format("delta").load(dim_path)
updated_dim_df.show()
print("Total records:", updated_dim_df.count())


# 10. Validating current and historical records
print("Current records:", updated_dim_df.filter(col("is_current") == True).count())
print("Historical records:", updated_dim_df.filter(col("is_current") == False).count())


# 11. To display current and historical prices distinctively
changed_products = changes_df.select("product_id").distinct()
history_df = updated_dim_df.join(changed_products, "product_id", "inner")
history_df.orderBy("product_id", "valid_from").show()


# 12. Verify one active record per product
active_df = updated_dim_df.filter(col("is_current") == True) 
active_counts = active_df.groupBy("product_id").count() # Checking for multiple active records by product
invalid_products = active_counts.filter(col("count") != 1) # Checking for invalid products
print("Products with multiple active records:", invalid_products.count())
print("Distinct active products:", active_df.select("product_id").distinct().count())
print("Total distinct products:", updated_dim_df.select("product_id").distinct().count())
