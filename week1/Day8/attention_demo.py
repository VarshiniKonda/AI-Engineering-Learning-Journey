# Day 8 - Attention Mechanism

print("DAY 8 - ATTENTION MECHANISM")
print("-" * 40)

sentence = "The cat sat on the mat because it was tired."

words = sentence.split()

print("\nOriginal Sentence:")
print(sentence)

print("\nWords in the Sentence:")
for index, word in enumerate(words):
    print(index, ":", word)

print("\nAttention Example:")
target_word = "it"

print("Target Word:", target_word)
print("Related Word: cat")
print("Reason: 'It' refers to the cat in this example.")

print("\nAttention helps an AI model understand")
print("relationships between words in a sentence.")