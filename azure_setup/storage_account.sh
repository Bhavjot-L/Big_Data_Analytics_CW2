# Define Storage Account:
LOCATION="italynorth"
RG_DATA="rg-globalmart-data"
STORAGE="globalmartlake$(date +%s)"

# Check storage account name:
echo "$STORAGE"

# Create storage account:
az storage account create \
  --name "$STORAGE" \
  --resource-group "$RG_DATA" \
  --location "$LOCATION" \
  --sku Standard_LRS \
  --kind StorageV2 \
  --enable-hierarchical-namespace true \
  --allow-blob-public-access false \
  --output table
