from itertools import permutations
from collections import Counter
import math

def count_permutations(s):
    perms = [''.join(p) for p in permutations(s)]

    return len(set(perms))


def count_permutations_no_itertools(a, size, permutat: list):
    if size == 1:
        permutat.append(''.join(a))
        return None
    for i in range(size):
        count_permutations_no_itertools(a, size - 1, permutat)
        if size % 2 == 1:
            a[0], a[size-1] = a[size-1], a[0]
        else:
            a[i], a[size-1] = a[size-1], a[i]
    return len(set(permutat))

print((count_permutations_no_itertools(list("abb"),len("abb"), [])))

def count_permutations_useing_math(s: str) -> int:
    total = math.factorial(len(s))
    for count in Counter(s).values():
        total //= math.factorial(count)
    return total

print(count_permutations("abb"))
# should return 3.
print(count_permutations("abc"))
# should return 6.
print(count_permutations("racecar"))
# should return 630.
print(count_permutations("freecodecamp"))
# should return 39916800.
