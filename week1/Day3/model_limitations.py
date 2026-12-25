
limitations = {
    "Knowledge Limitations": {
        "example": "An LLM may not know today's latest news.",
        "solution": "Use updated and reliable information sources."
    },
    "Hallucinations": {
        "example": "An LLM may provide an incorrect answer confidently.",
        "solution": "Verify important facts using trusted sources."
    },
    "Context Limitations": {
        "example": "An LLM may not process unlimited text at once.",
        "solution": "Manage input length and use suitable context windows."
    },
    "Bias": {
        "example": "An LLM may generate unfair or biased responses.",
        "solution": "Evaluate outputs and use diverse, representative data."
    },
    "Reasoning Errors": {
        "example": "An LLM may make mistakes in mathematical calculations.",
        "solution": "Verify calculations using reliable tools."
    },
    "Lack of Real-World Understanding": {
        "example": "An LLM may misunderstand unclear real-world situations.",
        "solution": "Provide clear context and human supervision."
    }
}

print("=" * 55)
print("LLM LIMITATIONS AND SOLUTIONS")
print("=" * 55)

for limitation, details in limitations.items():
    print("\nLimitation:", limitation)
    print("Example:", details["example"])
    print("Possible Solution:", details["solution"])
    print("-" * 55)
