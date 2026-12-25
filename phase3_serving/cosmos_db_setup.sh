# Create a serverless Cosmos DB account
az cosmosdb create \
  --name globalmart-cosmos2026 \
  --resource-group rg-globalmart-services \
  --locations regionName=italynorth \
  --capabilities EnableServerless \
  --default-consistency-level Session

# Create the Cosmos DB database
az cosmosdb sql database create \
  --account-name globalmart-cosmos2026 \
  --resource-group rg-globalmart-services \
  --name globalmart-db


# Create a container with product_id as the partition key
az cosmosdb sql container create \
  --account-name globalmart-cosmos2026 \
  --resource-group rg-globalmart-services \
  --database-name globalmart-db \
  --name products \
  --partition-key-path "/product_id"

