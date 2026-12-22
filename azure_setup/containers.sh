# Read Storage account name
STORAGE_ACCOUNT="globalmartlake2026"

# Create Bronze container
az storage container create \
    --name bronze \
    --account-name "$STORAGE_ACCOUNT" \
    --auth-mode login

# Create Silver container
az storage container create \
    --name silver \
    --account-name "$STORAGE_ACCOUNT" \
    --auth-mode login

# Create Gold container
az storage container create \
    --name gold \
    --account-name "$STORAGE_ACCOUNT" \
    --auth-mode login

# List containers to verify if they have been created or not
az storage container list \
    --account-name "$STORAGE_ACCOUNT" \
    --auth-mode login \
    --output table

# For Phase 2 Streaming - Create Storage sink container
az storage container create \
  --name streaming-sink \
  --account-name globalmartlake2026 \
  --auth-mode login
  
