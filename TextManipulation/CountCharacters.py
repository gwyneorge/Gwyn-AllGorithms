import re
def count_characters(sentence: str) -> list:
    cleaned = re.sub('[^a-z]', '', sentence.lower())
    counts = {}
    for char in sorted(cleaned):
        counts[char] = counts.get(char, 0) + 1
    return [f"{char} {count}" for char, count in counts.items()]



print(count_characters("hello world"))
# should return ["d 1", "e 1", "h 1", "l 3", "o 2", "r 1", "w 1"]
print(count_characters("I love coding challenges!"))
# should return ["a 1", "c 2", "d 1", "e 3", "g 2", "h 1", "i 2", "l 3", "n 2", "o 2", "s 1", "v 1"]
print(count_characters("// TODO: Complete this challenge ASAP!"))
# should return ["a 3", "c 2", "d 1", "e 4", "g 1", "h 2", "i 1", "l 3", "m 1", "n 1", "o 3", "p 2", "s 2", "t 3"]