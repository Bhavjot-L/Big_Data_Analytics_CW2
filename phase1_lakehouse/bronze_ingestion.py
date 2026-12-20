# Read the file first
# Define file location in your Unity Catalog Managed Volume
filePath = "/Volumes/globalmart_databricks/default/electronic-sales/consumer_electronics_sales_data.csv" 
# Load the text file as a distributed dataset where each line is a row in column "value"
# ( Serverless Spark Connect equivalent to sc.textFile (filePath) )
electronic_sales_df = spark.read.csv (filePath, header=True)
# Trigger an action to inspect the first 5 records in driver memory
electronic_sales_df.take (5)



# Display the original schema
electronic_sales_df.printSchema()
# Count the original records
print("Total records:", electronic_sales_df.count())
# Display the original column names
print("Column names:", electronic_sales_df.columns)


# Add the Bronze Ingestion (basically 3 more fields)
from pyspark.sql.functions import current_timestamp, lit
# Add metadata to the original dataset
bronze_df = electronic_sales_df.withColumn(
    "ingest_timestamp", current_timestamp()
).withColumn(
    "source_file", lit('/Volumes/globalmart_databricks/default/electronic-sales/consumer_electronics_sales_data.csv'.split("/")[-1])
).withColumn(
    "source_provenance", lit("Kaggle - rabieelkharoua")
)
bronze_df.show()


# For verification
bronze_df.printSchema()
print("Original record count:", electronic_sales_df.count())
print("Bronze record count:", bronze_df.count())
print("Original column count:", len(electronic_sales_df.columns))
print("Bronze column count:", len(bronze_df.columns))


# Define Bronze storage path
bronze_path = "abfss://bronze@globalmartlake2026.dfs.core.windows.net/electronics_sales"
# Save Bronze data in Delta format
bronze_df.write.format("delta").mode("overwrite").save(bronze_path)


# Read the saved Delta data to verify
bronze_delta = spark.read.format("delta").load(bronze_path)
# Validate record count
print("Original records:", electronic_sales_df.count())
print("Bronze records:", bronze_delta.count())
display(bronze_delta)
