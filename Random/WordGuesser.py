from collections import Counter, defaultdict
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

    list_w, list_g, length = list(word), list(guess), len(word)
    results = ['0'] * length
    secret_letter_counter = {k: v for k, v in Counter(list_w).items()}
    guess_letter_tracker = defaultdict(int)

    for i in range(length):
        if list_w[i] == list_g[i]:
            results[i] = '2'
            guess_letter_tracker[list_g[i]] += 1

    for i in range(length):
        if results[i] != '2':
            letter_g = list_g[i]
            if letter_g in secret_letter_counter and guess_letter_tracker[letter_g] < secret_letter_counter[letter_g]:
                results[i] = '1'
                guess_letter_tracker[letter_g] += 1

    return ''.join(results)


print(compare("NICE","NICK")) # 2220
print(compare("APPLE", "POPPA")) #should return "10201
print(compare("REACT", "TRACE")) #should return "11221".
print(compare("DEBUGS", "PYTHON")) #should return "000000".
print(compare("JAVASCRIPT", "TYPESCRIPT")) #should return "0000222222".
print(compare("ORANGE", "ROUNDS")) #should return "110200".
print(compare("WIRELESS", "ETHERNET")) #should return "10021000".
