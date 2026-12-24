
import re

# Day 2: Tokenization, Embeddings and Context Window

print("=" * 50)
print("DAY 2 - HOW LLMS PROCESS TEXT")
print("=" * 50)

# 1. Tokenization
text = "AI is changing the world! Python is useful."

print("\n1. TOKENIZATION")
print("Original text:", text)

# Simple whitespace splitting
words = text.split()
print("\nWhitespace tokens:", words)
print("Whitespace token count:", len(words))

# Basic punctuation-aware splitting
tokens = re.findall(r"\w+|[^\w\s]", text)
print("\nRegex tokens:", tokens)
print("Regex token count:", len(tokens))

# 2. Embeddings - conceptual example
print("\n2. WORD EMBEDDINGS")

word_vectors = {
    "cat": [0.2, 0.8, 0.5],
    "dog": [0.3, 0.7, 0.6],
    "car": [0.9, 0.1, 0.2]
}

for word, vector in word_vectors.items():
    print(f"{word}: {vector}")

print("\nNote: These are sample numbers, not real model embeddings.")

# 3. Context Window
print("\n3. CONTEXT WINDOW")

sentence = "Large Language Models process text using tokens."
tokens = sentence.split()

context_limit = 5

print("Original tokens:", tokens)
print("Context window limit:", context_limit)
print("Tokens within the limit:", tokens[:context_limit])

# 4. Summary
print("\n4. KEY LEARNINGS")
print("- Tokenization breaks text into smaller units.")
print("- Embeddings represent text as numerical vectors.")
print("- Context window limits how much text a model can process.")

print("\nDAY 2 PRACTICE COMPLETED!")
