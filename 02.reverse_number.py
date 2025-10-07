n = 12345

result = 0
num = n

while num > 0:
    LD = num % 10
    result = result * 10 + LD
    num = num // 10
    
print(result)