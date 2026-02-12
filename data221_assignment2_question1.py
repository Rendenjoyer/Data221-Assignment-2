from collections import Counter

def processTextFile(filepath):
    with open(filepath, "r", encoding="utf-8") as file:
        text = file.read().lower()

    words = []
    for word in text.split():
        word = word.strip(".,!?;:\"'")
        if sum(c.isalpha() for c in word) > 1:
            words.append(word)

    for word, count in Counter(words).most_common(10):
        print(f"{word} -> {count}")

processTextFile("sample-file.txt")
