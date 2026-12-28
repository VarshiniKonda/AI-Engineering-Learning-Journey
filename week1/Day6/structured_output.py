
import os
import json
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load Gemini API key from Day4 .env
env_path = Path(__file__).resolve().parents[1] / "Day4" / ".env"
load_dotenv(env_path)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found. Check your Day4 .env file.")

client = genai.Client(api_key=api_key)

prompt = """
Extract the candidate details from this text:

My name is Ananya.
I am a fresher.
I know Python, Django, SQL and HTML.
I completed MCA in 2025.

Return the details in the requested JSON structure.
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt,
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema={
            "type": "OBJECT",
            "properties": {
                "name": {"type": "STRING"},
                "qualification": {"type": "STRING"},
                "graduation_year": {"type": "INTEGER"},
                "experience": {"type": "STRING"},
                "skills": {
                    "type": "ARRAY",
                    "items": {"type": "STRING"}
                }
            },
            "required": [
                "name",
                "qualification",
                "graduation_year",
                "experience",
                "skills"
            ]
        }
    )
)

# Convert JSON response into Python dictionary
result = json.loads(response.text)

print("\nStructured JSON Output:\n")
print(json.dumps(result, indent=4))
