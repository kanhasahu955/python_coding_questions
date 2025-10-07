# def is_valid_parentheses(s):
#     stack = []
#     mapping = {")": "(", "}": "{", "]": "["}
#     for char in s:
#         if char in mapping:
#             top = stack.pop() if stack else '#'
#             if mapping[char] != top:
#                 return False
#         else:
#             stack.append(char)
#     return not stack

# # Test cases
# print(is_valid_parentheses("{[()()]}"))      # True
# print(is_valid_parentheses("{[()]}{]{}}"))   # False

def match_parenthes(s):
    stack = [];
    mapping = {")":"(", "}":"{", "]":"["};
    for val in s:
        if val in mapping:
            top = stack.pop() if stack else '#';
            if mapping[val] != top:
                return False;
        else:
            stack.append(val);
    return not stack;