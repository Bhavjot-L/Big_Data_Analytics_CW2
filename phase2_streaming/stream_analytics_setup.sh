# Create a streaming container
az storage container create \
  --name streaming-sink \
  --account-name globalmartlake2026 \
  --auth-mode login

# Stream Analytics job created manually through Azure Portal
# Name: globalmart-stream-analytics
# Resource group: rg-globalmart-services
# Region: Italy North
# Streaming Units: 1


# Input configuration
# Input alias: shopping-input
# Namespace: globalmart-events2026
# Event Hub: shopping-events
# Authentication: Listen-only analytics-policy
# Consumer group: $Default
# Format: JSON
# Encoding: UTF-8


# Output configuration
# Output alias: shopping-output
# Storage account: globalmartlake2026
# Container: streaming-sink
# Authentication: System-assigned Managed Identity
# Permission: Storage Blob Data Contributor
# Format: Line-separated JSON
# Encoding: UTF-8
# Path pattern: {date}/{time}
# Date format: YYYY/MM/DD
# Time format: HH
