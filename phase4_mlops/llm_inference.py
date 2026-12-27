# 1. Import necessary libraries
import os
import pandas as pd
import json
from openai import OpenAI
from pathlib import Path


# 2. Construct the LLM prompt
def build_prompt(selected_records, context_json):
    return f"""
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


# 3. Validate the JSON response
def validate_response(llm_output, summary_context):
    result = json.loads(llm_output)

    # Validate the required fields and data types
    assert isinstance(result["key_findings"], list)
    assert isinstance(result["evidence_fields"], dict)
    assert isinstance(result["recommended_action"], str)

    # Check whether the evidence matches the source
    assert result["evidence_fields"] == summary_context

    return result


def main():
    # 4. Read the original dataset
    dataset_path = Path(__file__).resolve().parent.parent / "Dataset/Raw/consumer_electronics_sales_data.csv"
    df = pd.read_csv(dataset_path)
    # Display the dataset
    print(df.head())
    # Check the number of records per product
    print(df["ProductID"].value_counts().head(10))


    # 5. Select 10 records from the Smartphones category
    selected_records = df[df["ProductCategory"] == "Smartphones"].head(10)

    # 6. Select the relevant original fields
    selected_records = selected_records[[
        "ProductID",
        "ProductCategory",
        "ProductBrand",
        "ProductPrice",
        "CustomerSatisfaction",
        "PurchaseIntent"
    ]]
    # Display the selected records
    print(selected_records)
    print("Total selected records:", len(selected_records))


    # 7. Calculate statistics from the selected records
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


    # 8. Convert the summary context into JSON
    context_json = json.dumps(summary_context, indent=4)
    print(context_json)


    # 9. Construct and display the LLM prompt
    prompt = build_prompt(selected_records, context_json)
    print(prompt)


    # 10. Connect to the Azure model
    client = OpenAI(
        base_url=os.environ["Azure_OpenAI_Endpoint"],
        api_key=os.environ["Azure_OpenAI_Key"]
    )


    # 11. Send the prompt to the deployed model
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


    # 12. Validate and display the generated response
    result = validate_response(llm_output, summary_context)
    print("JSON validation successful")
    print("Evidence fields match the source data")
    print(json.dumps(result, indent=4))


    # 13. Calculate purchase intention rates by brand
    brand_rates = selected_records.groupby("ProductBrand")["PurchaseIntent"].mean() * 100
    print(brand_rates)


    # 14. Save the validated JSON response
    json_path = Path(__file__).parent / "llm_output.json"
    with open(json_path, "w") as file:
        json.dump(result, file, indent=4)
    print("JSON response saved successfully")


# 15. Run the script directly
if __name__ == "__main__":
    main()
