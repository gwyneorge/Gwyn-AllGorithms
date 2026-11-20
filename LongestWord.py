import re
def longest_word(sentence):
    words = [re.sub(r"[^a-zA-Z]", "", word) for word in sentence.split()]
    return max(words, key=len, default="")

print(longest_word("The quick red fox"))
print(longest_word("Hello coding challenge."))# should return "challenge".
print(longest_word("Do Try This At Home."))# should return "This".
print(longest_word("This sentence... has commas, ellipses, and an exclamation point!"))# should return "exclamation".
print(longest_word("A tie? No way!"))# should return "tie".
print(longest_word("Wouldn't you like to know."))# should return "Wouldnt".



#First parameter is the replacement, second parameter is your input string
