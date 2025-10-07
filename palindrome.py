def is_palindrome(s):
    return s == s[::-1]

# Example usage
string = "madam"
if is_palindrome(string):
    print("Yes, it's a palindrome")
else:
    print("No, it's not a palindrome")