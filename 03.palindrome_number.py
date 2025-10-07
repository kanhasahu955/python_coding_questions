n = 121

num = n
result = 0

while num>0:
    LD = num % 10
    result = result * 10 + LD
    num = num // 10
    
if(result == n):
    print(f'{n} is a palindrome')
else:
    print(f'{result} is not palindrome')