import math

# Illustrative vectors only, not real LLM embeddings.

vectors = {
    "cat": [0.8, 0.6, 0.2],
    "dog": [0.7, 0.7, 0.2],
    "car": [0.1, 0.2, 0.9]
}

def cosine_similarity(a, b):
    dot_product = sum(x * y for x, y in zip(a, b))

    magnitude_a = math.sqrt(sum(x * x for x in a))
    magnitude_b = math.sqrt(sum(y * y for y in b))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0

    return dot_product / (magnitude_a * magnitude_b)


print("WORD VECTORS")

for word, vector in vectors.items():
    print(word, ":", vector)

print("\nSIMILARITY COMPARISON")

print("Cat vs Dog:",
      round(cosine_similarity(vectors["cat"], vectors["dog"]), 3))

print("Cat vs Car:",
      round(cosine_similarity(vectors["cat"], vectors["car"]), 3))