
from pathlib import Path
import os

from dotenv import load_dotenv
from google import genai

# Load API key from Day4
env_path = Path(__file__).resolve().parents[1] / "Day4" / ".env"
load_dotenv(env_path)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check Day4/.env")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"

prompts = [
    {
        "title": "Vague Prompt",
        "prompt": "Explain Artificial Intelligence."
    },
    {
        "title": "Clear Prompt",
        "prompt": """
        Explain Artificial Intelligence to a fresher.

        Include:
        1. Simple definition
        2. Three real-world applications
        3. One simple example

        Use beginner-friendly English.
        Keep the answer short.
        """
    }
]

for item in prompts:
    print("\n" + "=" * 50)
    print(item["title"])
    print("=" * 50)

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=item["prompt"]
        )
        print(response.text)

    except Exception as error:
        print("API Error:", error)
