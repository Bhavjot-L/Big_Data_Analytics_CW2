# 1. Import required libraries
import os
from azure.cosmos import CosmosClient
# Retrieve connection details
endpoint = os.environ["Cosmos_Endpoint"]
key = os.environ["Cosmos_Key"]
# Connect to Cosmos DB
client = CosmosClient(endpoint, credential=key)
database = client.get_database_client("globalmart-db")
container = database.get_container_client("products")

# 2. Select a product for RU benchmarking
test_id = "14533"
test_product_id = "14533"
print("Document ID:", test_id)
print("Product ID:", test_product_id)


# 3. Retrieve a document using its ID and partition key
result = container.read_item(
    item=test_id,
    partition_key=test_product_id
)
# Retrieve the request charge
point_read_ru = float(
    container.client_connection.last_response_headers["x-ms-request-charge"]
)
print("Point read RU:", point_read_ru)


# 4. Query selected fields within a single partition
query = """
SELECT c.product_id, c.category, c.secondary_metric
FROM c
WHERE c.product_id = @product_id
""" 
# The triple quotation marks """ allow Python to store a string across multiple lines.
results = list(container.query_items(
    query=query,
    parameters=[
        {"name": "@product_id", "value": test_product_id}
    ],
    partition_key=test_product_id
))
# Retrieve the request charge
single_partition_ru = float(
    container.client_connection.last_response_headers["x-ms-request-charge"]
)
print("Records returned:", len(results))
print("Single-partition query RU:", single_partition_ru)



# 5. Store request charges
request_charges = []
# To capture the RU charge for each response
def record_charge(headers, response):
    request_charges.append(float(headers["x-ms-request-charge"]))

# Query products with low customer satisfaction
query = """
SELECT c.product_id, c.category, c.secondary_metric
FROM c
WHERE c.secondary_metric <= 2
"""
# Once again using triple quotation to store a string above
results = list(container.query_items(
    query=query,
    enable_cross_partition_query=True,
    response_hook=record_charge
))
# Calculate the total request charge
cross_partition_ru = sum(request_charges)
print("Records returned:", len(results))
print("Cross-partition query RU:", cross_partition_ru)


