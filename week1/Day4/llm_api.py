
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

print("=" * 50)
print("GEMINI AI CHAT")
print("=" * 50)

if not api_key:
    print("Error: API key not found.")
    print("Check your .env file.")
    raise SystemExit(1)

try:
    client = genai.Client(api_key=api_key)

    while True:
        prompt = input("\nYou: ").strip()

        if prompt.lower() in ["exit", "quit"]:
            print("Chat ended. Goodbye!")
            break

        if not prompt:
            print("Please enter a question.")
            continue

        print("\nGemini is thinking...\n")

        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt
            )

            print("Gemini:", response.text)

        except Exception as error:
            error_message = str(error)
            print("API Error:", error_message)

            if "429" in error_message:
                print("Reason: API rate limit exceeded.")
            elif "401" in error_message or "403" in error_message:
                print("Reason: Authentication or API permission issue.")
            elif "404" in error_message:
                print("Reason: Model or API endpoint not found.")
            else:
                print("Reason: Request failed. Check your internet or API settings.")

except Exception as error:
    print("Unable to initialize Gemini client.")
    print("Error:", error)
