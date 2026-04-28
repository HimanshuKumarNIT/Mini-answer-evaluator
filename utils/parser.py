# Purpose: Extract valid JSON from LLM response

import json
import re


def extract_json(text):
    try:
        # Try direct parse
        return json.loads(text)
    except:
        # Extract JSON using regex
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group())
            except:
                return {"error": "Invalid JSON format"}
        else:
            return {"error": "No JSON found in response"}