# reverse  a string
s = "Hello World"
reversed_s = s[::-1]
print(reversed_s)

reversed_s = ""
for l in s:
    reversed_s = l+reversed_s
print(reversed_s)

print("".join(reversed(s)))
