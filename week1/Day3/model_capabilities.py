
capabilities = {
    "Text Generation": {
        "input": "Write a professional email requesting a leave.",
        "output": "Subject: Leave Request\n\nDear Manager,\nI would like to request leave for one day due to personal reasons.\nThank you."
    },
    "Text Summarization": {
        "input": "Artificial Intelligence helps computers perform tasks that normally require human intelligence. It is used in healthcare, education, banking and many other industries.",
        "output": "AI enables computers to perform intelligent tasks and is used across multiple industries."
    },
    "Question Answering": {
        "input": "What is Python?",
        "output": "Python is a high-level, general-purpose programming language."
    },
    "Translation": {
        "input": "Translate 'Good morning' into Telugu.",
        "output": "శుభోదయం"
    },
    "Code Generation": {
        "input": "Write Python code to add two numbers.",
        "output": "a = 10\nb = 20\nprint(a + b)"
    },
    "Sentiment Analysis": {
        "input": "The product is excellent and I really like it!",
        "output": "Positive Sentiment"
    }
}

print("=" * 50)
print("LLM CAPABILITIES")
print("=" * 50)

for capability, example in capabilities.items():
    print("\nCapability:", capability)
    print("Input:", example["input"])
    print("Example Output:", example["output"])
    print("-" * 50)
