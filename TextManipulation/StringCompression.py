from collections import Counter


def compress_string(sentence: str) -> str:
    if not sentence:
        return ""

    counts = Counter(sentence.split(" "))
    return " ".join(
        f"{word}({count})" if count > 1 else word
        for word, count in counts.items()
    )

def compress_string_no_modules(sentence):
    split_sentence = sentence.split(" ")
    seem = {}
    compressed_string = ''

    for word in split_sentence:
        if word in seem:
            seem[word] += 1
        else:
            seem[word] = 1

    for key, value in seem.items():
        if value > 1:
            compressed_string += f" {key}({value})"
        else:
            compressed_string += f" {key}"

    return compressed_string.strip()


def compress_string_one_loop(sentence: str) -> str:
    if not sentence:
        return ""

    counts: dict[str, int] = {}
    tokens: dict[str, str] = {}

    for word in sentence.split(" "):
        count = counts.get(word, 0) + 1
        counts[word] = count
        tokens[word] = f"{word}({count})" if count > 1 else word

    return " ".join(tokens.values())


print(compress_string("yes yes yes please"))
# # should return "yes(3) please".
print(compress_string("I have have have apples"))
# # should return "I have(3) apples".
print(compress_string("one one three and to the the the the"))
# # should return "one(2) three and to the(4)".
print(compress_string("route route route route route route tee tee tee tee tee tee"))
# # should return "route(6) tee(6)".