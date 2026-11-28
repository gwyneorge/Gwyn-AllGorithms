from collections import Counter
from collections import defaultdict
import re

def raise_error(message: str)->None:
    raise ValueError(message)

def check(val: str) -> bool:
    return bool(re.fullmatch(r"[A-Z]+", val))

def compare(word: str, guess: str)-> str:
    if len(word) != len(guess):
        raise_error("The secret word and guess must have the same length.")
    elif not check(word):
        raise_error("Secret word should only consist of uppercase A-Z")
    elif not check(guess):
        raise_error("Guess should only consist of uppercase A-Z")

    list_w,list_g,length = list(word), list(guess),len(word)
    results = ''
    secret_letter_counter = {k: v for k, v in Counter(list_w).items()}
    guess_letter_tracker = defaultdict(int)

    for i in range(length):
        guess_letter_tracker[list_g[i]] += 1

        if guess_letter_tracker[list_g[i]] > secret_letter_counter[list_w[i]]:
            letter = '0'
        elif list_w[i] == list_g[i]:
            letter = '2'
        else:
            if list_g[i] in list_w:
                letter = '1'
            else:
                letter = '0'

        results = results + letter
    return results


print(compare("NICE","NICK")) # 2220
print(compare("APPLE", "POPPA")) #should return "10201