from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
import os

env_path = Path(__file__).resolve().parents[1] / "Day4" / ".env"
load_dotenv(env_path)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Gemini API key not found.")
    raise SystemExit

client = genai.Client(api_key=api_key)

print("\nDAY 9 - TOP-P")
print("-" * 40)

prompt = "Explain Artificial Intelligence in a simple paragraph."

top_p_values = [0.2, 0.9]

for top_p in top_p_values:
    print(f"\nTop-p: {top_p}")
    print("-" * 30)

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.7,
                top_p=top_p
            )
        )

        print(response.text)

    except Exception as error:
        print("Error:", error)
