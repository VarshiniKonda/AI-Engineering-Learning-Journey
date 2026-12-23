# ==========================================
# AI Engineering Learning Journey
# Week 1 - Day 1
# Introduction to Large Language Models
# ==========================================


# Task 1: Understanding LLM Message Structure

print("\nTask 1: LLM Message Structure")
print("-" * 40)

system_prompt = "You are a helpful Python teacher."
user_prompt = "Explain Python in simple words."

messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": user_prompt}
]

for message in messages:
    print("Role:", message["role"])
    print("Content:", message["content"])


# Task 2: Prompt Engineering

print("\nTask 2: Prompt Engineering")
print("-" * 40)

prompts = [
    "Explain Python.",
    "Explain Python in 3 simple sentences.",
    "Explain Python with a real-world example."
]

for number, prompt in enumerate(prompts, start=1):
    print(f"\nPrompt {number}:")
    print(prompt)


# Task 3: Understanding Tokenization

print("\nTask 3: Tokenization")
print("-" * 40)

text = "Artificial Intelligence is changing the world."

words = text.split()

print("Original Text:", text)
print("Split Units:", words)
print("Number of Split Units:", len(words))

for index, word in enumerate(words, start=1):
    print(f"Unit {index}: {word}")


# Task 4: Understanding Transformers

print("\nTask 4: Transformer Architecture")
print("-" * 40)

sentence = "AI is helping people learn new skills."

words = sentence.split()

print("Input Sentence:", sentence)

for index, word in enumerate(words, start=1):
    print(f"Position {index}: {word}")

print("\nTransformers use attention mechanisms to")
print("understand relationships between tokens.")


# Task 5: Understanding Self-Attention

print("\nTask 5: Self-Attention")
print("-" * 40)

sentence = "The animal was tired because it ran for miles."

print("Sentence:", sentence)
print("The word 'it' refers to the animal in this example.")
print("Self-attention helps models consider relationships")
print("between different tokens in a sequence.")


# Task 6: Context Understanding

print("\nTask 6: Context Understanding")
print("-" * 40)

sentences = [
    "I deposited money in the bank.",
    "I sat near the river bank."
]

for sentence in sentences:
    print(sentence)

print("\nThe word 'bank' has different meanings")
print("depending on the context.")


# Task 7: LLM Applications

print("\nTask 7: LLM Applications")
print("-" * 40)

applications = [
    "Text Generation",
    "Language Translation",
    "Text Summarization",
    "Question Answering",
    "Code Generation"
]

for application in applications:
    print("-", application)


# Task 8: Limitations of LLMs

print("\nTask 8: LLM Limitations")
print("-" * 40)

limitations = [
    "May generate incorrect information",
    "May produce biased responses",
    "May misunderstand context",
    "Knowledge may be outdated"
]

for limitation in limitations:
    print("-", limitation)


# Final Message

print("\n" + "=" * 40)
print("DAY 1 PRACTICE COMPLETED!")
print("=" * 40)