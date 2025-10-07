from collections import Counter


s = "hello world"
freq = Counter(s)
most_common_char = freq.most_common(1)[0][0]
print(f"Most frequent character: {most_common_char}")