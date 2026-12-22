# Function App created manually through Azure Portal
# Name: globalmart-function2026
# Resource group: rg-globalmart-services
# Region: Italy North
# Operating system: Linux
# Runtime: Python
# Hosting plan: Flex Consumption
# Storage account: globalmartlake2026
# Application Insights: Enabled
# Flex Consumption was selected because the traditional Linux Consumption plan was unavailable during deployment.


# Event Grid configuration
# Subscription: shopping-blob-events
# Event type: Blob Created
# Event schema: Event Grid Schema
# Endpoint type: Web Hook
# Container filter: streaming-sink
# Authentication: Blob Trigger system key

# Run the following commands from the Function App project folder
# Zip the Function App files
zip function_app.zip function_app.py host.json requirements.txt

# To Deploy the Function App
az functionapp deployment source config-zip \
  --resource-group rg-globalmart-services \
  --name globalmart-function2026 \
  --src function_app.zip \
  --build-remote true
