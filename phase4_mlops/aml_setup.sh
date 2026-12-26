# Create the Azure Machine Learning workspace
az ml workspace create \
  --name globalmart-ml2026 \
  --resource-group rg-globalmart-services \
  --location italynorth


# Verify the workspace creation
az ml workspace list \
  --resource-group rg-globalmart-services \
  --output table
