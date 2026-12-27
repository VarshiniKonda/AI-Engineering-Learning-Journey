
from pathlib import Path
import os

from dotenv import load_dotenv
from google import genai

env_path = Path(__file__).resolve().parents[1] / "Day4" / ".env"
load_dotenv(env_path)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check Day4/.env")

client = genai.Client(api_key=api_key)
MODEL = "gemini-3.5-flash-lite"

roles = {
    "Teacher": "You are a friendly teacher. Explain Python functions to a beginner.",
    "Interviewer": "You are a technical interviewer. Explain Python functions and ask one interview question.",
    "Developer": "You are an experienced Python developer. Explain why functions are useful in real-world applications."
}

for role, prompt in roles.items():
    print("\n" + "=" * 45)
    print(role)
    print("=" * 45)

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )
        print(response.text)

    except Exception as error:
        print("API Error:", error)
