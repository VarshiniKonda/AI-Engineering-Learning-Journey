from tokenization import tokenize

texts = [
    "AI is interesting.",
    "Artificial Intelligence is transforming technology.",
    "Large Language Models process text using tokens."
]

print("TOKEN STATISTICS")

for text in texts:
    words = text.split()
    tokens = tokenize(text)

    print("\nSentence:", text)
    print("Word count:", len(words))
    print("Regex token count:", len(tokens))
    print("Difference:", len(tokens) - len(words))