def isValid (str:s)->bool:
    matchingBrackets = {")": "(","}": "{","]": "["}
    stack = []

    for char in s:
        if (matchingBrackets.get(char)):
            if stack.pop() != matchingBrackets[char]:
                return False
        else:
            stack.append(char)

    return len(stack) == 0