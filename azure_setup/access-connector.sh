# Create Access Connector for Azure Databricks
az databricks access-connector create \
  --name globalmart-access-connector \
  --resource-group rg-globalmart-services \
  --location francecentral \
  --identity-type SystemAssigned
