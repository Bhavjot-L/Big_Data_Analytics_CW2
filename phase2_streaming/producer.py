import os
# 1. Retrieve the connection string securely
connection_string = os.environ["EVENT_HUB_CONNECTION_STRING"]
event_hub_name = "shopping-events"


# 2. Importing the necessary libraries
import pandas as pd
sales_df = pd.read_csv("Dataset/Raw/consumer_electronics_sales_data.csv")
print(sales_df.head())
# To clarify the total number
print("Total records:", len(sales_df))

# 3. Select the 3 necessary columns
events_df = sales_df[["ProductID", "ProductCategory", "CustomerSatisfaction"]]
print(events_df.head())

# 4. Import the libraries
import random
import json
import asyncio
import uuid
from datetime import datetime, timezone
# Set a seed so the random results stay the same every time the code runs
random.seed(20)

# 5. Create a single fake event using a product's details
def generate_event(product_id, category, satisfaction):
    return {
        # Give it a universal unique identity
        "event_id": str(uuid.uuid4()),
        "product_id": str(product_id),
        "category": category,
        # Randomly pick what the user did
        "event_type": random.choice(["view", "cart", "purchase"]),
        # Convert the 1-5 satisfaction score into a scale from -1 to 1
        "metric_value": (satisfaction - 3) / 2,
        # Pick a random response delay between 50 and 500 milliseconds (randomly chosen, not mentioned in the brief)
        "latency_ms": random.randint(50, 500),
        "event_timestamp": datetime.now(timezone.utc).isoformat()
    }


# 6. Import the libraries from azure event hub
from azure.eventhub.aio import EventHubProducerClient
from azure.eventhub import EventData

# 7. Create an asynchronous Event Hub producer
async def stream_events():
    producer = EventHubProducerClient.from_connection_string(
        connection_string,
        eventhub_name=event_hub_name
    )
# Start streaming and record the start time
    try:
        async with producer:
            print("Starting simulated shopping events")
            print("Replay start:", datetime.now(timezone.utc).isoformat())
            
            for _, row in events_df.head(100).iterrows():
                # Generate a simulated shopping event
                event = generate_event(
                    row["ProductID"],
                    row["ProductCategory"],
                    row["CustomerSatisfaction"]
                )
                # Create a batch and send the event to Event Hubs
                try:
                    batch = await producer.create_batch()
                    batch.add(EventData(json.dumps(event)))
                    await producer.send_batch(batch)

                    print("Event sent:", event["event_id"])
                # To handle failed events
                except Exception as e:
                    print("Failed to send event:", e)
                # Control the event sending rate
                await asyncio.sleep(0.01)
    # To handle streaming interruptions
    except (KeyboardInterrupt, asyncio.CancelledError):
        print("Streaming stopped")
    finally:
        print("Producer closed")

# 8. To run and display the event sent
import time
if __name__ == "__main__":
    start_time = time.perf_counter()
    # To run the asynchronous event producer
    await stream_events()
    end_time = time.perf_counter()
    duration = end_time - start_time # Calculate total execution time
    print("Total duration:", round(duration, 2), "seconds")
    print("Events per second:", round(100 / duration, 2))
