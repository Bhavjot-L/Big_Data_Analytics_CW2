# Import required libraries
import azure.functions as func
import json
import logging
# Initialise the Function App
app = func.FunctionApp()
# Trigger the function when a new blob is created
@app.blob_trigger(
    arg_name="blob",
    path="streaming-sink/{name}",
    connection="AzureWebJobsStorage",
    source="EventGrid"
)
def validate_window(blob: func.InputStream):
    # Read each line from the JSON file
    for line in blob.read().decode("utf-8").splitlines():
        if not line.strip(): # To skip empty lines
            continue
        record = json.loads(line) # Convert JSON into a Python dictionary
        # Log the processed record
        logging.info(json.dumps(record))
        # Check for low customer satisfaction
        if record["AvgMetricValue"] < 0: # Threshold is defined by the coursework
            # Generate a structured alert
            logging.warning(json.dumps({
                "alert": "Low customer satisfaction",
                "category": record["category"],
                "AvgMetricValue": record["AvgMetricValue"],
                "WindowEnd": record["WindowEnd"]
            }))
  
