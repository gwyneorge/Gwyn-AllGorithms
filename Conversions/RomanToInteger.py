def roman_to_int(s):
    roman_to_int_map = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }

    number_sum = 0
    for i in range(len(s)):
        currentInt = roman_to_int_map.get(s[i])
        if (i + 1 < len(s)) and currentInt < roman_to_int_map.get(s[i + 1]):
            number_sum += nextInt - currentInt
            i += 1 
        else:
            number_sum += currentInt

    return number_sum


print(roman_to_int("III"))