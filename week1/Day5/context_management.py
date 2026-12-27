
from pathlib import Path
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

env_path = Path(__file__).resolve().parents[1] / "Day4" / ".env"
load_dotenv(env_path)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check Day4/.env")

client = genai.Client(api_key=api_key)

chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction="You are a helpful AI assistant. Give short and simple answers."
    )
)

print("Gemini Context Chat")
print("Type 'exit' to stop.")

while True:
    message = input("\nYou: ").strip()

    if message.lower() == "exit":
        print("Chat ended.")
        break

    if not message:
        continue

    try:
        response = chat.send_message(message)
        print("\nGemini:", response.text)

    except Exception as error:
        print("API Error:", error)
