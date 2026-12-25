# Create a serverless Cosmos DB account
az cosmosdb create \
  --name globalmart-cosmos2026 \
  --resource-group rg-globalmart-services \
  --locations regionName=italynorth \
  --capabilities EnableServerless \
  --default-consistency-level Session

