from itertools import permutations
def count_permutations(s):
    perms = [''.join(p) for p in permutations(s)]

    return len(set(perms))

print(count_permutations("abb"))
# should return 3.
print(count_permutations("abc"))
# should return 6.
print(count_permutations("racecar"))
# should return 630.
print(count_permutations("freecodecamp"))
# should return 39916800.
