def main():
    print("=" * 50)
    print("AI ENGINEERING LEARNING JOURNEY")
    print("Week 1 - Day 1")
    print("Introduction to Large Language Models")
    print("=" * 50)

    topics = [
        "What are Large Language Models?",
        "System and User Messages",
        "Prompt Engineering",
        "Tokens and Tokenization",
        "Transformer Architecture",
        "Self-Attention",
        "Context Understanding",
        "LLM Applications",
        "Limitations of LLMs"
    ]

    print("\nTopics Covered:\n")

    for number, topic in enumerate(topics, start=1):
        print(f"{number}. {topic}")

    print("\nDay 1 Learning Session Completed!")


if __name__ == "__main__":
    main()