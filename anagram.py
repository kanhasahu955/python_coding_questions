from collections import Counter
def are_anagrams(s1, s2):
    return sorted(s1.lower()) == sorted(s2.lower())

s1 = "listen"
s2 = "silent"
print(are_anagrams(s1, s2))


if Counter(s1) == Counter(s2):
    print("Anagrams")
else:
    print("Not anagrams")