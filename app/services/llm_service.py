import google.generativeai as genai
import json
import re

from app.config import GEMINI_API_KEY

genai.configure(api_key=GEMINI_API_KEY)


class LLMService:

    def __init__(self):

        self.model = genai.GenerativeModel(
            "gemini-2.5-flash"
        )

    def extract_medical_entities(
        self,
        image_bytes
    ):

        prompt = """
You are an advanced healthcare AI assistant.

Analyze this prescription image carefully.

Extract:
- medicines
- dosage
- frequency
- conditions
- tests

IMPORTANT:
- Handwriting may be unclear.
- Try your BEST to infer real medicine names.
- Do NOT hallucinate random medicines.
- Ignore clinic headers and addresses.
- Return STRICT JSON ONLY.

FORMAT:

{
  "medications": [
    {
      "name": "",
      "dosage": "",
      "frequency": ""
    }
  ],
  "conditions": [],
  "tests": []
}
"""

        response = self.model.generate_content(
            [
                prompt,
                {
                    "mime_type": "image/jpeg",
                    "data": image_bytes
                }
            ]
        )

        raw = response.text

        # Remove markdown code blocks
        raw = re.sub(r"```json\s*", "", raw)
        raw = re.sub(r"```\s*", "", raw)
        
        # Extract JSON from response (find content between { and })
        json_match = re.search(r'\{.*\}', raw, re.DOTALL)
        if json_match:
            raw = json_match.group(0)
        
        raw = raw.strip()
        
        try:
            return json.loads(raw)
        except json.JSONDecodeError as e:
            # If JSON parsing fails, return a default structure
            print(f"JSON parsing error: {e}")
            print(f"Raw response: {raw}")
            return {
                "medications": [],
                "conditions": [],
                "tests": []
            }