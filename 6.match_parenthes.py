def match_parenthes(s):
    stack = [];
    mappings = {"}":"{","]":"[",")":"("}
    
    for char in s:
        if char in mappings:
            top = stack.pop() if stack else "#"
            if mappings[char] != top:
                return False
            else:
                stack.append(char)
    return not stack