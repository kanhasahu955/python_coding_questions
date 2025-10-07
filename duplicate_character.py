s = "hello world"
char_count = {}
duplicates = {}

for char in s:
    char_count[char] = char_count.get(char, 0) + 1

for char, count in char_count.items():
    if count > 1:
        duplicates[char] = count

print(duplicates)