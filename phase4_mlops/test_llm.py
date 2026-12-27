# 1. Import required libraries
import unittest
import json
import pandas as pd
from llm_inference import build_prompt, validate_response


class TestLLM(unittest.TestCase):
    # 2. Prepare sample data for testing
    def setUp(self):
        self.context = {
            "category": "Smartphones",
            "record_count": 10
        }
        self.response = {
            "key_findings": ["10 smartphone records were analysed."],
            "evidence_fields": self.context.copy(),
            "recommended_action": "Collect more data."
        }


    # 3. Test valid JSON schema
    def test_valid_json(self):
        result = validate_response(
            json.dumps(self.response), self.context
        )
        self.assertEqual(result, self.response)


    # 4. Test invalid JSON schema
    def test_invalid_schema(self):
        self.response["key_findings"] = "Invalid data type"
        with self.assertRaises(AssertionError):
            validate_response(json.dumps(self.response), self.context)

  
    # 5. Test incorrect evidence
    def test_incorrect_evidence(self):
        self.response["evidence_fields"]["record_count"] = 20
        with self.assertRaises(AssertionError):
            validate_response(json.dumps(self.response), self.context)

    # 6. Test the LLM prompt
    def test_prompt(self):
        records = pd.DataFrame({
            "ProductCategory": ["Smartphones"] * 10
        })
        context_json = json.dumps(self.context)
        prompt = build_prompt(records, context_json)
        self.assertIn("Use only the information provided.", prompt)
        self.assertIn("Do not make unsupported claims.", prompt)
        self.assertIn("Do not invent customer reviews", prompt)
        self.assertIn(records.to_json(orient="records"), prompt)
        self.assertIn(context_json, prompt)
        self.assertIn("key_findings", prompt)
        self.assertIn("evidence_fields", prompt)
        self.assertIn("recommended_action", prompt)


# 7. Run the unit tests
if __name__ == "__main__":
    unittest.main()
