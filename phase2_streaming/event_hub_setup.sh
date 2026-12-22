# Create the Event Hub Namespace
az eventhubs namespace create \
  --name globalmart-events2026 \
  --resource-group rg-globalmart-services \
  --location italynorth \
  --sku Basic \
  --capacity 1
# sku basic because to minise the cost and capacity 1 based on the brief.

# To confirm if the Event hub successfully created.
az eventhubs namespace show \
  --name globalmart-events2026 \
  --resource-group rg-globalmart-services \
  --query "{Name:name, Location:location, Tier:sku.name, Capacity:sku.capacity, Status:provisioningState}" \
  --output table

# In the Event Hub Namespace, Event Hub is created manually
# Name - shopping-events
# Parition Count - 2 (as stated from brief)
# Clean up policy - Delete
# Retention Time (hrs) - 24 (1 day)


# Now to verify the Event hub creation
az eventhubs eventhub show \
  --name shopping-events \
  --namespace-name globalmart-events2026 \
  --resource-group rg-globalmart-services \
  --query "{Name:name, Partitions:partitionCount, Status:status}" \
  --output table
