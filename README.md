# Big_Data_Analytics_CW2

**StudentID**: w1972756 (19727569) 

**Terminal Digit (D0)**: 9

**Allocated Track**: ODD - Electronic Sales

**Kaggle Dataset Link**: https://www.kaggle.com/datasets/rabieelkharoua/consumer-electronics-sales-dataset

**Publisher**: Rabie El Kharoua

**Date Accessed**: 16/12/2026

**Native File Name**: customer_electronics_sales_data

**Row Count**: 9000

**License**: https://creativecommons.org/licenses/by/4.0/

**Derived-field provenance**: The derived fields were created during the Silver transformation using the original Kaggle dataset. Both record_id and prodcut_id were derived from ProdcutID, while category was mapped from ProductCategory. The primary_metric and scd_value were derived from ProductPrice, secondary_metric from CustomerSatisfaction, and target_value from PurchaseIntent. the event_timestamp was generated deterministically, and summary_context was constructed using original product attributes. All original attributes were retained for traceability.

**Synthetic-data provenance**: Synthetic data was generated as the original dataset did not contain all the information needed for certain tasks in the coursework. Event timestamps were generated because the original dataset did not contain timestamps. A total of 500 synthetic product price changes were generated for SCD Type 2 implementation. Streaming events were simulated using types, latency values and timestamps. Separate artificial prompts were also created for Content Safety testing. The AutoML classification used original observations and the native PurchaseIntent rather than synthetic data.

**Setup Instructions**:
  
  1. Clone or download the GitHub repository.
  2. Install the required Python libraries: ``` pip install -r requirements.txt ```    
  3. The original Kaggle dataset is available in the Dataset/Raw folder. Alternatively, it can downloaded from the Kaggle link provided above.
  4. Configure an Azure subscription and create the required resource groups, storage account and containers using the scrips in azure_setup/.
  5. Execute phase 1 scripts using Azure databricks to create the Bronze, Silver and Gold layers. Export the Silver dataset as a CSV for the subsequent phases.
  6.  Set up Azure Event Hubs, Stream Analytics and Azure function for phase 2.
  7.  Set up Azure Cosmos DB and Azure Data Explorer for Phase 3. Run the Streamlit dashboard locally
  8. Set up the Azure machine learning, Microsoft Foundry and Azure AI Content Safety for Phase 4.
  9. Set the required environment variables for service endpoints, connection strings, and API keys before executing the relevant scripts.
  10. GitHub Actions automatically performs Python linting and LLM Unit testing whenever changes are pushed to the repository.

Temporary Azure resources should be deleted after execution and evidence collection (Screenshots) to minimise costs. Credentials must not be committed to the repository. The exported Silver dataset (silver_electronicssales.csv) should be placed in the root directory of the local repository for use in following phases.

**Video Link**: (Watch the video demonstrations): https://universityofwestminster-my.sharepoint.com/:v:/r/personal/w1972756_westminster_ac_uk/_layouts/15/stream.aspx?id=%2Fpersonal%2Fw1972756_westminster_ac_uk%2FDocuments%2FBig%20Data%20Coursework%202%20Demonstration%20Video%2FVideo_Demonstration.mp4&share=cQr_QWZ5x4OIQ4HorKB67y8ZEgUD0C6mvBtRkZrtN0wb7JL4CQ&nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJPbmVEcml2ZUZvckJ1c2luZXNzIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXciLCJyZWZlcnJhbFZpZXciOiJNeUZpbGVzTGlua0NvcHkifX0

