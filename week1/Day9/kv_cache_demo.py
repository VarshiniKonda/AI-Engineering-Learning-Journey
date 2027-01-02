print("\nDAY 9 - KV CACHE")
print("-" * 40)

tokens = ["AI", "is", "changing", "the", "world"]

print("\nGenerating a sentence using tokens:")

cache = []

for token in tokens:
    cache.append(token)

    print("\nNew token:", token)
    print("Cached tokens:", cache)
    print("Total cached tokens:", len(cache))

print("\nKV Cache Concept:")
print("Previously processed information is reused")
print("instead of calculating everything again.")

print("\nBenefits of KV Cache:")
print("1. Reduces repeated computation.")
print("2. Improves text generation efficiency.")
print("3. Helps generate responses faster.")

print("\nNote:")
print("This is only a conceptual simulation.")
print("It does not implement an actual Transformer KV Cache.")
