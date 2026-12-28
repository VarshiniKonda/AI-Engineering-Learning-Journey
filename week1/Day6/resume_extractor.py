
import os
import json
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key
env_path = Path(__file__).resolve().parents[1] / "Day4" / ".env"
load_dotenv(env_path)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found.")

client = genai.Client(api_key=api_key)

resume_text = """
Name: Rahul Kumar
Qualification: B.Tech Computer Science
Graduation Year: 2025
Experience: Fresher
Skills: Python, Java, SQL, Machine Learning
Projects: Student Management System, House Price Prediction
"""

prompt = f"""
Extract candidate information from this resume.

Resume:
{resume_text}

Return the candidate details in the requested JSON format.
If information is unavailable, use an empty string or empty list.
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
                },
                "projects": {
                    "type": "ARRAY",
                    "items": {"type": "STRING"}
                }
            },
            "required": [
                "name",
                "qualification",
                "graduation_year",
                "experience",
                "skills",
                "projects"
            ]
        }
    )
)

data = json.loads(response.text)

print("\nRESUME INFORMATION")
print("-" * 30)

for key, value in data.items():
    print(f"{key.replace('_', ' ').title()}: {value}")
