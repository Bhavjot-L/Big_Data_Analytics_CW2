# Define Resource Group
LOCATION="italynorth"
RG_DATA="rg-globalmart-data"
RG_SERVICES="rg-globalmart-services"

# Create Resource Group (Data):
az group create \
  --name "$RG_DATA" \
  --location "$LOCATION"

# Create Resource Group (Services):
az group create \
  --name "$RG_SERVICES" \
  --location "$LOCATION"
