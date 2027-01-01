from pathlib import Path
from dotenv import load_dotenv
from google import genai
import os

# Load Gemini API key
env_path = Path(__file__).resolve().parents[1] / "Day4" / ".env"
load_dotenv(env_path)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Gemini API key not found. Check Day4/.env")
    raise SystemExit

client = genai.Client(api_key=api_key)

print("\nDAY 8 - TOKENIZATION")
print("-" * 40)

text = input("Enter a sentence: ")

try:
    response = client.models.count_tokens(
        model="gemini-3.5-flash-lite",
        contents=text
    )

    print("\nOriginal Text:", text)
    print("Actual Token Count:", response.total_tokens)

except Exception as error:
    print("Error:", error)