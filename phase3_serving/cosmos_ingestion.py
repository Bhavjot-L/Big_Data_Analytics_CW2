# 1. Read the Silver dataset
import pandas as pd
df = pd.read_csv("silver_electronicssales.csv")
display(df.head())
print("Total records:", len(df))


# 2. Select the required fields for Cosmos DB
cosmos_df = df[[
    "record_id",
    "product_id",
    "category",
    "primary_metric",
    "secondary_metric",
    "target_label"
]].copy()
# Rename record_id to id
cosmos_df = cosmos_df.rename(columns={"record_id": "id"})
# Convert identifiers to strings
cosmos_df["id"] = cosmos_df["id"].astype(str)
cosmos_df["product_id"] = cosmos_df["product_id"].astype(str)
print(cosmos_df.head())


# 3. Select a reproducible sample of 1000 records
cosmos_df = cosmos_df.sample(n=1000, random_state=20)
# Random state 20 is to ensure the same sample is selected every time, using the same seed as Phase 2
# To confirm and verify the selected records
print("Total records:", len(cosmos_df))
print("Unique product IDs:", cosmos_df["product_id"].nunique())
print("Total columns:", len(cosmos_df.columns))
print(cosmos_df.head())


# 4. Import the required libraries
import os
from azure.cosmos import CosmosClient
# Retrieve connection details securely
endpoint = os.environ("Cosmos_Endpoint")
key = os.environ("Cosmos_Key")
# Connect to the Cosmos DB
client = CosmosClient(endpoint, credential=key)
# Access the database and container
database = client.get_database_client("globalmart-db")
container = database.get_container_client("products")
# Verify the connection
container.read()
print("Connected to Cosmos DB successfully")


# 5. Convert the DataFrame into JSON-compatible documents
documents = cosmos_df.to_dict(orient="records")
# Display the first document
print(documents[0])
# Verify the document count
print("Total documents:", len(documents))


# 6. Upload documents into Cosmos DB
success_count = 0
failed_count = 0
for document in documents:
    try:
        container.upsert_item(document)
        success_count += 1
    except Exception as e:
        failed_count += 1
        print("Upload failed:", e)
# Display ingestion results
print("Successfully uploaded:", success_count)
print("Failed uploads:", failed_count)


# 7. Count the documents stored in Cosmos DB - Just to verify
query = "SELECT VALUE COUNT(1) FROM c"
result = list(container.query_items(
    query=query,
    enable_cross_partition_query=True
))
print("Total documents in Cosmos DB:", result[0])


# 8. Compare partition key cardinality
print("Unique product IDs:", cosmos_df["product_id"].nunique())
print("Unique categories:", cosmos_df["category"].nunique())



# 9. Check records per product ID
product_counts = cosmos_df["product_id"].value_counts()
print("Minimum records per product:", product_counts.min())
print("Maximum records per product:", product_counts.max())
# Check records per category
category_counts = cosmos_df["category"].value_counts()
print("Records per category:")
print(category_counts)


