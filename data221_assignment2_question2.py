from collections import Counter

def findBigrams(filepath):
    with open(filepath, "r", encoding="utf-8") as file:
        text = file.read().lower()

    words = text.split()
    validWords = []
    for word in words:
        word = word.strip(".,!?;:\"'")
        if sum(c.isalpha() for c in word) > 2:
            validWords.append(word)
    bigrams = []
    for i in range(len(validWords) - 1):
        bigram = f"{validWords[i]} {validWords[i+1]}"
        bigrams.append(bigram)

    for bigram, count in Counter(bigrams).most_common(5):
        print(f"{bigram} -> {count}")

findBigrams("sample-file.txt")
