# 1. Import pandas library
import pandas as pd
# Read the original dataset
df = pd.read_csv("Dataset/Raw/consumer_electronics_sales_data.csv")
# Display the dataset
print(df.head())


# 2. Check the number of records per product
print(df["ProductID"].value_counts().head(10))


# 3. Select 10 records from the Smartphones category
selected_records = df[df["ProductCategory"] == "Smartphones"].head(10)
# Select the relevant original fields
selected_records = selected_records[["ProductID", "ProductCategory", "ProductBrand", "ProductPrice", "CustomerSatisfaction", "PurchaseIntent"]]
# Display the selected records
print(selected_records)
print("Total selected records:", len(selected_records))



# 4. Calculate statistics from the selected records
summary_context = {
    "category": "Smartphones",
    "record_count": len(selected_records),
    "brands": selected_records["ProductBrand"].value_counts().to_dict(),
    "average_price": round(selected_records["ProductPrice"].mean(), 2),
    "average_satisfaction": round(selected_records["CustomerSatisfaction"].mean(), 2),
    "purchase_intention_rate": round(selected_records["PurchaseIntent"].mean() * 100, 2)
}
# Display the summary context
print(summary_context)



# 5. Import the JSON library
import json
# Convert the summary context into JSON
context_json = json.dumps(summary_context, indent=4)
print(context_json)


# 6. Construct the LLM prompt
prompt = f"""
Summarise the following 10 electronics sales records.
Original records:
{selected_records.to_json(orient="records")}
Summary context:
{context_json}

Use only the information provided.
Do not invent customer reviews, quotations or measurements.
Do not make unsupported claims.

Return only valid JSON containing:
- key_findings: a list of findings
- evidence_fields: an object containing supporting data
- recommended_action: a recommendation based on the evidence

Additional rules:
- Do not assume a currency for product prices.
- Purchase intention does not represent completed purchases.
- Base recommendations only on verified summary statistics.
- Do not recommend specific brands.
- Acknowledge the limitation of using only 10 records.
- Return evidence_fields exactly as provided in summary_context.
"""

# Display the prompt
print(prompt)


# 7. Import the OpenAI client
from openai import OpenAI
# Connect to the Azure model
client = OpenAI(
    base_url=os.environ["Azure_OpenAI_Endpoint"],
    api_key=os.environ["Azure_OpenAI_Key"]
)



# 8. Send the prompt to the deployed model
response = client.chat.completions.create(
    model="gpt-4.1-mini",
    messages=[
        {"role": "user", "content": prompt}
    ],
    response_format={"type": "json_object"},
    temperature=0
)
# Retrieve the generated summary
llm_output = response.choices[0].message.content
print(llm_output)



# 9. Convert the LLM response into a Python dictionary
result = json.loads(llm_output)
# Validate the required fields and data types
assert isinstance(result["key_findings"], list)
assert isinstance(result["evidence_fields"], dict)
assert isinstance(result["recommended_action"], str)
# Display the validated response
print("JSON validation successful")
print(json.dumps(result, indent=4))



# 10. Check whether the generated evidence matches the source
assert result["evidence_fields"] == summary_context
print("Evidence fields match the source data")


# 11. Calculate purchase intention rates by brand
brand_rates = selected_records.groupby("ProductBrand")["PurchaseIntent"].mean() * 100
print(brand_rates)

# 12. Save the validated JSON response
with open("llm_output.json", "w") as file:
    json.dump(result, file, indent=4)

print("JSON response saved successfully")
