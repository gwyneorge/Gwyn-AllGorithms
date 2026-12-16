import re
def has_consonant_count(text, target):
    consonants_only = re.sub(r"[^a-z]|[aeiou]", "", text, flags=re.IGNORECASE)

    return len(consonants_only) == target


print(has_consonant_count("helloworld", 7))
# should return True.
print(has_consonant_count("eieio", 5))
# should return False.
print(has_consonant_count("freeCodeCamp Rocks!", 11))
# should return True.
print(has_consonant_count("Th3 Qu!ck Br0wn F0x Jump5 0ver Th3 L@zy D0g.", 24))
# should return False.
print(has_consonant_count("Th3 Qu!ck Br0wn F0x Jump5 0ver Th3 L@zy D0g.", 23))
# should return True.