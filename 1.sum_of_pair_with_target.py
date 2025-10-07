input = [1,2,3,4,5]
target = 7

seen = {}

for num in input:
    complement = target - num;
    if complement in seen:
        print(f"pairs : ({complement},{num})")
    seen[num] = True