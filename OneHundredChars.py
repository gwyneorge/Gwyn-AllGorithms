def one_hundred(chars: str) -> str:
    to_100 = 100 - len(chars)

    while to_100 > 0:
        chars = chars + chars
        to_100 = 100 - len(chars)

    if(len(chars) > 100):
        over_100 = len(chars)-100
        chars = chars[:-over_100]

    return chars


print(one_hundred("One hundred "))
print(one_hundred("freeCodeCamp "))
print(one_hundred("daily challenges "))
print(one_hundred("!"))
