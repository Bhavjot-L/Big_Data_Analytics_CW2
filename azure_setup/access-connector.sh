# Create Access Connector for Azure Databricks
az databricks access-connector create \
  --name globalmart-access-connector \
  --resource-group rg-globalmart-services \
  --location francecentral \

# Retrieve Access Connector resource ID
ACCESS_CONNECTOR_ID=$(az databricks access-connector show \
  --name globalmart-access-connector \
  --resource-group rg-globalmart-services \
  --query id -o tsv)

echo "$ACCESS_CONNECTOR_ID"
