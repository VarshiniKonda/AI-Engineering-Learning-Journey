def analyze_prompt(prompt):
    words = prompt.split()

    print("\nPrompt:", prompt)
    print("Word count:", len(words))
    print("Character count:", len(prompt))

    if len(words) <= 5:
        print("Prompt size: Short")
    elif len(words) <= 15:
        print("Prompt size: Medium")
    else:
        print("Prompt size: Long")


prompts = [
    "Explain AI.",
    "Explain how Large Language Models process text.",
    "Explain the Transformer architecture with examples and discuss how attention mechanisms help models understand relationships between words."
]

for prompt in prompts:
    analyze_prompt(prompt)