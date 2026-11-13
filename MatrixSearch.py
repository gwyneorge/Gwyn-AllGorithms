'''
Based on freecodecamp daily challenge 9/11/2026.
The word is considered to always exist.
The matrix sub arrays are always the same length with each other.
it should return the start as [row, column] and the end.

left to right
right to left
top to bottom
bottom to top
'''
import random
import string
import time

DIRECTIONS = [(0, 1), (0, -1), (1, 0), (-1, 0)]  # add diagonals here: (1, 1), (1, -1), (-1, 1), (-1, -1)

def make_matrix(rows: int, cols: int, word: str, seed: int=42)->list:
    random.seed(seed)
    matrix = [[random.choice(string.ascii_lowercase) for _ in range(cols)] for _ in range(rows)]

    # plant the word at a random spot in a random direction
    dr, dc = random.choice(DIRECTIONS)
    n = len(word)
    while True:
        r, c = random.randrange(rows), random.randrange(cols)
        er, ec = r + dr * (n - 1), c + dc * (n - 1)
        if 0 <= er < rows and 0 <= ec < cols:
            break
    for i, ch in enumerate(word):
        matrix[r + dr * i][c + dc * i] = ch

    return matrix, [[r, c], [er, ec]]

def find_word(matrix: list, word: str)->list|str:
    rows, cols, n = len(matrix), len(matrix[0]), len(word)
    first, last = word[0], word[-1]

    for r in range(rows):
        for c in range(cols):
            if matrix[r][c] != first:
                continue
            for dr, dc in DIRECTIONS:
                er, ec = r + dr * (n - 1), c + dc * (n - 1)
                if not (0 <= er < rows and 0 <= ec < cols):  # fits?
                    continue
                if matrix[er][ec] != last:  # cheap reject
                    continue
                if all(matrix[r + dr * i][c + dc * i] == word[i] for i in range(n)):
                    return [[r, c], [er, ec]]
    return 'Word Not Found In Matrix'
#
# matrix, expected = make_matrix(1000, 1000, "scalable")
# print(find_word(matrix, "scalable"))
# print(expected)
# t = time.perf_counter()
# find_word(matrix, "scalable")
# print(f"{time.perf_counter() - t:.3f}s")

print(find_word(
    [
        ["a", "c", "t"],
        ["t", "a", "t"],
        ["c", "t", "c"]
    ], "cat"))  # [[0, 1], [2, 1]]
print(find_word(
    [
        ["d", "o", "g"], 
        ["o", "g", "d"], 
        ["d", "g", "o"]
    ], "dog"))
# should return [[0, 0], [0, 2]]
print(find_word(
    [
        ["h", "i", "s", "h"], 
        ["i", "s", "f", "s"], 
        ["f", "s", "i", "i"], 
        ["s", "h", "i", "f"]
    ], "fish"))
# should return [[3, 3], [0, 3]]
print(find_word(
    [
        ["f", "x", "o", "x"], 
        ["o", "x", "o", "f"], 
        ["f", "o", "f", "x"], 
        ["f", "x", "x", "o"]
    ], "fox"))
# should return [[1, 3], [1, 1]].