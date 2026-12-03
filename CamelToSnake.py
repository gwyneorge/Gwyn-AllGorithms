def to_snake(s: str) -> str:
    result = []
    start = 0
    for i in range(1, len(s)):
        if s[i].isupper():
            result.append(s[start:i])
            start = i
    result.append(s[start:])
    return '_'.join(result).lower()



print(to_snake("helloWorld"))
# should return "hello_world".
print(to_snake("myVariableName"))
# should return "my_variable_name".
print(to_snake("freecodecampDailyChallenges"))
# should return "freecodecamp_daily_challenges"