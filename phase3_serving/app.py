# 1. Import the required libraries
import os
import streamlit as st
import pandas as pd
from azure.cosmos import CosmosClient
# Retrieve connection details securely
endpoint = os.environ["Cosmos_Endpoint"]
key = os.environ["Cosmos_Key"]
# Connect to the Cosmos DB
client = CosmosClient(endpoint, credential=key)
# Access the database and container
database = client.get_database_client("globalmart-db")
container = database.get_container_client("products")
# Verify the connection
container.read()


# 2. Retrieve and cache product data
@st.cache_data
def load_data():
    query = "SELECT * FROM c"
    records = list(container.query_items(
        query=query,
        enable_cross_partition_query=True
    ))
    return pd.DataFrame(records)
# Load product data
df = load_data()


# Display the dashboard title
st.title("GlobalMart Electronics Dashboard")
# Display the dashboard description
st.write("Analysis of product performance and customer satisfaction")
# Create a category filter
categories = ["All"] + sorted(df["category"].unique().tolist())
selected_category = st.selectbox("Select product category", categories)
# Filter the data based on the selected category
if selected_category == "All":
    filtered_df = df
else:
    filtered_df = df[df["category"] == selected_category]
# Display the number of selected products
st.metric("Total Products", len(filtered_df))



# 3. Display the customer satisfaction section
st.subheader("Customer Satisfaction Distribution")
# Count products for each satisfaction rating
satisfaction_counts = filtered_df["secondary_metric"].value_counts().sort_index()
# Display the chart with clear axis labels
st.bar_chart(
    satisfaction_counts,
    x_label="Customer Satisfaction Rating (1-5)",
    y_label="Number of Products"
)
# Display the rating scale
st.caption("Customer satisfaction rating: 1 (lowest) to 5 (highest)")



# 4. Display the lowest-rated products section
st.subheader("10 Lowest-Rated Products")
# Sort products by customer satisfaction
lowest_rated = filtered_df.sort_values(
    ["secondary_metric", "product_id"]
).head(10)
# Select relevant columns
lowest_rated = lowest_rated[[
    "product_id",
    "category",
    "primary_metric",
    "secondary_metric"
]]
# Rename columns for readability
lowest_rated = lowest_rated.rename(columns={
    "product_id": "Product ID",
    "category": "Category",
    "primary_metric": "Product Price (Currency Unit)",
    "secondary_metric": "Satisfaction Rating (1-5)"
})


# Display the table
st.dataframe(lowest_rated, hide_index=True)
