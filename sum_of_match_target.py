numbers = [2, 7, 11, 15]
target = 9
seen = {}

for num in numbers:
    complement = target - num
    if complement in seen:
        print(f"Pair found: ({complement}, {num})")
    seen[num] = True