text = "She walked the dog to the park and played ball with the dog"

words = text.lower().split()
word_count = {}

for word in words:
    word_count[word] = word_count.get(word, 0) + 1

duplicates = {word: count for word, count in word_count.items() if count > 1}

print(duplicates)
