# Read the bronze ingested python file.
bronze_path = "abfss://bronze@globalmartlake2026.dfs.core.windows.net/electronics_sales"
bronze_df = spark.read.format("delta").load(bronze_path)
bronze_df.show()


# To verify or inspect the data
bronze_df.printSchema()
print("Total records:", bronze_df.count())
print("Column names:", bronze_df.columns)



# To check the uniqueness of the product ID
print("Total records:", bronze_df.count())
print("Distinct Product IDs:", bronze_df.select("ProductID").distinct().count())


from pyspark.sql.functions import col
# Cast original columns to appropriate data types
silver_df = bronze_df \
    .withColumn("ProductID", col("ProductID").cast("string")) \
    .withColumn("ProductCategory", col("ProductCategory").cast("string"))\
    .withColumn("ProductBrand", col("ProductBrand").cast("string"))\
    .withColumn("ProductPrice", col("ProductPrice").cast("double"))\
    .withColumn("CustomerAge", col("CustomerAge").cast("int"))\
    .withColumn("CustomerGender", col("CustomerGender").cast("string"))\
    .withColumn("PurchaseFrequency", col("PurchaseFrequency").cast("int")) \
    .withColumn("CustomerSatisfaction", col("CustomerSatisfaction").cast("int"))\
    .withColumn("PurchaseIntent", col("PurchaseIntent").cast("int"))


# Now to inspect the data
silver_df.printSchema()
silver_df.show()
print("Total records:", silver_df.count())


# Create standardised Silver columns
silver_df = silver_df.withColumns({
    "record_id": col("ProductID").cast("string"),
    "product_id": col("ProductID").cast("string"),
    "category": col("ProductCategory"),
    "primary_metric": col("ProductPrice").cast("double"),
    "secondary_metric": col("CustomerSatisfaction").cast("double"),
    "target_label": col("PurchaseIntent").cast("int"),
    "scd_value": col("ProductPrice").cast("double")
})


# To double check the data
silver_df.show()
silver_df.printSchema()


from pyspark.sql.functions import expr
silver_df = silver_df.withColumn(
    "event_timestamp",
    expr("timestampadd(SECOND, CAST(ProductID AS INT), TIMESTAMP '2026-01-01 00:00:00')")
)


from pyspark.sql.functions import concat, lit
silver_df = silver_df.withColumn(
    "summary_context", concat(
        lit("Brand: "), col("ProductBrand"),
        lit(", Category: "), col("ProductCategory"),
        lit(", Price: "), col("ProductPrice").cast("string"),
        lit(", Customer satisfaction: "), col("CustomerSatisfaction").cast("string")
    )
)



silver_df.select(
        "record_id",
        "event_timestamp",
        "summary_context"
).show()
silver_df.printSchema()


# Identify invalid or empty product IDs
invalid_df = silver_df.filter(
    col("product_id").isNull() |
    (col("product_id") == "")
)
print("Invalid or Null product IDs:", invalid_df.count())
# Retain valid records
silver_df = silver_df.filter(
    col("product_id").isNotNull() &
    (col("product_id") != "")
)


# To compare the number of records and unique record IDs in the Silver DataFrame
total_records = silver_df.count()
unique_records = silver_df.select("record_id").distinct().count()
print("Total valid records:", total_records)
print("Unique record_IDs:", unique_records)
print("Duplicate record_IDs:", total_records - unique_records)


# Now to save the file
silver_path = "abfss://silver@globalmartlake2026.dfs.core.windows.net/electronics_sales"
# Save the file in delta format, overwrite it if there is any existing file and partition by category
silver_df.write.format("delta").mode("overwrite").partitionBy("category").save(silver_path)


# To read the file
silver_delta_df = spark.read.format("delta").load(silver_path)
display(silver_delta_df)
# To check the schema
silver_delta_df.printSchema()
# To check the number of records
print("Silver record_ID count:", silver_delta_df.count())
