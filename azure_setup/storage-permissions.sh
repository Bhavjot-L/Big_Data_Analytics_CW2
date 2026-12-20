# Get Access Connector managed identity ID
CONNECTOR_ID=$(az databricks access-connector show \
  --name globalmart-access-connector \
  --resource-group rg-globalmart-services \
  --query identity.principalId -o tsv)

# Get storage account resource ID
STORAGE_ID=$(az storage account show \
  --name globalmartlake2026 \
  --resource-group rg-globalmart-data \
  --query id -o tsv)

# Assign storage permissions to the managed identity
az role assignment create \
  --assignee-object-id "$CONNECTOR_ID" \
  --assignee-principal-type ServicePrincipal \
  --role "Storage Blob Data Contributor" \
  --scope "$STORAGE_ID"
