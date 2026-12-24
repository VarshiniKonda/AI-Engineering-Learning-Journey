
import re

def tokenize(text):
    return re.findall(r"\w+|[^\w\s]", text)


if __name__ == "__main__":
    sentences = [
        "AI is changing the world!",
        "Python is useful for AI Engineering.",
        "Tokenization helps LLMs process text.",
        "I am learning Generative AI in 2026."
    ]

    for sentence in sentences:
        tokens = tokenize(sentence)

        print("\nText:", sentence)
        print("Tokens:", tokens)
        print("Token count:", len(tokens))
