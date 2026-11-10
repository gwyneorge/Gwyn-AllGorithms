from enum import Enum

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

def find_word(matrix, word):
    word_len = len(word)
    matrix_len = len(matrix)
    sub_matrix_len = len(matrix[0])
    first_letter = word[0]

    lol = []

    for index, sub_matrix in enumerate(matrix):
        for sub_index, letter in enumerate(sub_matrix):
            if letter == first_letter:
                lol.append({
                    'row': index,
                    'column': sub_index,
                    'letter': letter
                })

    for value in lol:
        row = value['row']
        col = value['column']

        # True when the word fits in that direction
        left_to_right = col + word_len <= sub_matrix_len
        right_to_left = col - word_len + 1 >= 0
        top_to_bottom = row + word_len <= matrix_len
        bottom_to_top = row - word_len + 1 >= 0

        if left_to_right and all(matrix[row][col + i] == word[i] for i in range(word_len)):
            return [[row, col], [row, col + word_len - 1]]

        if right_to_left and all(matrix[row][col - i] == word[i] for i in range(word_len)):
            return [[row, col], [row, col - word_len + 1]]

        if top_to_bottom and all(matrix[row + i][col] == word[i] for i in range(word_len)):
            return [[row, col], [row + word_len - 1, col]]

        if bottom_to_top and all(matrix[row - i][col] == word[i] for i in range(word_len)):
            return [[row, col], [row - word_len + 1, col]]
    return 'Word Not Found In Matrix'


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