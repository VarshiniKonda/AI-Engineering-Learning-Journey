from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
import os

# Load Gemini API key
env_path = Path(__file__).resolve().parents[1] / "Day4" / ".env"
load_dotenv(env_path)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Gemini API key not found. Check Day4/.env")
    raise SystemExit

client = genai.Client(api_key=api_key)

print("\nDAY 9 - TEMPERATURE")
print("-" * 40)

prompt = "Write a short creative story about a little bird."

temperatures = [0.2, 1.2]

for temperature in temperatures:
    print(f"\nTemperature: {temperature}")
    print("-" * 30)

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=temperature
            )
        )

        print(response.text)

    except Exception as error:
        print("Error:", error)