from collections import Counter

with open("sample.txt", "r") as file:
    text = file.read()

words = text.lower().split()

print("Total words:", len(words))

frequency = Counter(words)

print("Word Frequency:")

for word, count in frequency.items():
    print(word, ":", count)
