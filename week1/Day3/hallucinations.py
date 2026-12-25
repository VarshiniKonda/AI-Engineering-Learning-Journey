
examples = [
    {
        "question": "What is the capital of India?",
        "response": "New Delhi",
        "actual_status": "Correct information"
    },
    {
        "question": "Who invented Python?",
        "response": "James Cameron",
        "actual_status": "Incorrect information"
    },
    {
        "question": "Does drinking water cure every disease?",
        "response": "Yes, water cures all diseases.",
        "actual_status": "False and misleading information"
    }
]

print("=" * 55)
print("UNDERSTANDING AI HALLUCINATIONS")
print("=" * 55)

for example in examples:
    print("\nQuestion:", example["question"])
    print("AI Response:", example["response"])
    print("Verification:", example["actual_status"])
    print("-" * 55)
