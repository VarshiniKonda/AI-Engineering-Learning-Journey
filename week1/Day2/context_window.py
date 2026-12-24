
from tokenization import tokenize

def process_context(text, token_limit):
    tokens = tokenize(text)

    print("\nOriginal text:", text)
    print("Total regex tokens:", len(tokens))
    print("Context limit:", token_limit)

    if len(tokens) > token_limit:
        selected = tokens[:token_limit]
        print("Context limit exceeded!")
        print("Truncated tokens:", selected)
    else:
        selected = tokens
        print("Text fits within the limit.")

    print("Processed tokens:", len(selected))


text = input("Enter a sentence: ")

process_context(text, 5)
process_context(text, 10)
