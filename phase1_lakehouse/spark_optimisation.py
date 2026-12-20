# Installing necessary libraries
from pyspark.sql import SparkSession
# Creating a Spark Session with local Compute CPU Cores
spark = SparkSession.builder.appName("SparkOptimisation").master("local[2]").getOrCreate()


print(spark.version)

# To read the file
silver_df = spark.read.csv("silver_electronicssales.csv", header=True, inferSchema=True)

# To verify and validate the data
silver_df.show(5)
print(silver_df.count())
silver_df.printSchema()

# Select the required columns
selected_df = silver_df.select("category", "ProductBrand", "CustomerSatisfaction")
selected_df.show(5)

# Covert dataframe into RDD
rdd = selected_df.rdd

# Filter low customer satisfaction
filtered_rdd = rdd.filter(lambda row: row.CustomerSatisfaction <= 2)

# Map each row a key value pair and reducebykey adds these values together to calculate the record count for each combination
mapped_rdd = filtered_rdd.map(lambda row: ((row.category, row.ProductBrand), 1))
# Sum the count by key
result_rdd = mapped_rdd.reduceByKey(lambda a, b: a + b)

# Display result and runtime
import time
start_time = time.perf_counter()
# To collect the result; collect is a spark action
rdd_results = result_rdd.collect()
end_time = time.perf_counter()
print(rdd_results)
print("RDD runtime:", end_time - start_time, "seconds")

# To display RDD lineage
print(result_rdd.toDebugString().decode())

# Filter low customer satisfaction
from pyspark.sql.functions import col
filtered_df = selected_df.filter(col("CustomerSatisfaction") <= 2)

# Get result by group and count the records
result_df = filtered_df.groupBy("category", "ProductBrand").count()

# Record the exact start time using a high-precision performance timer
start_time = time.perf_counter()
# Trigger Spark execution (action) and bring all aggregated DataFrame rows
df_results = result_df.collect()
end_time = time.perf_counter()
# Print the collected results and calculate total
print(df_results)
print("DataFrame runtime:", end_time - start_time, "seconds")

# Now to display the dataframe's execution plan
result_df.explain(extended=True)

# Now another validation just to check or verify if both result match or not
rdd_comparison = dict(rdd_results)
df_comparison = {(row.category, row.ProductBrand): row["count"] for row in df_results}
print("Results match:", rdd_comparison == df_comparison)

"""Spark UI has become very a big issue.
To solve it we used Spark REST API as an alternative because Colab was unable to display it in my browser.
"""

# Since everything is ready except it not showing it in the webpage, using an alternative seemed appropriate.
# First Spark application ID is retrieved 
import requests
ui_url = "http://localhost:4040"
applications = requests.get(ui_url + "/api/v1/applications").json()
app_id = applications[0]["id"]
print(app_id)

# Now retrieving Spark Jobs
import pandas as pd
jobs = requests.get(ui_url + "/api/v1/applications/" + app_id + "/jobs").json()
jobs_df = pd.DataFrame(jobs)
jobs_df[["jobId", "name", "stageIds", "status"]].show()

# Retrieving Spark stages
stages = requests.get(ui_url + "/api/v1/applications/" + app_id + "/stages").json()
stages_df = pd.DataFrame(stages)
stages_df[["stageId", "name", "numTasks", "shuffleReadBytes", "shuffleWriteBytes"]].show()

# Those jobs and stages shows that both approaches performed shuffle operations during aggregation
# So now display only the relevant stages instead of the entire table.
comparison_stages = stages_df[stages_df["stageId"].isin([30, 31, 32, 33, 34])]
comparison_stages[["stageId", "name", "numTasks", "shuffleReadBytes", "shuffleWriteBytes"]].show()
