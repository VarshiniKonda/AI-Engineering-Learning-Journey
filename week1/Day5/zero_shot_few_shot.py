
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

zero_shot_prompt = """
Classify this customer message as Positive, Negative, or Neutral.

Message: "The delivery was late and the product was damaged."

Give only the sentiment.
"""

few_shot_prompt = """
Classify customer messages as Positive, Negative, or Neutral.

Examples:
Message: "The product is excellent!"
Sentiment: Positive

Message: "I am unhappy with the service."
Sentiment: Negative

Message: "The package arrived today."
Sentiment: Neutral

Now classify:
Message: "The delivery was late and the product was damaged."
Sentiment:
"""

experiments = [
    ("Zero-shot Prompting", zero_shot_prompt),
    ("Few-shot Prompting", few_shot_prompt)
]

for title, prompt in experiments:
    print("\n" + "=" * 45)
    print(title)
    print("=" * 45)

    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )
        print(response.text)

    except Exception as error:
        print("API Error:", error)
