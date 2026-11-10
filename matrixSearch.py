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


# # class syntax
# class Directions(Enum):
#     RED = 1
#     GREEN = 2
#     BLUE = 3
#     BLUE = 4

# # functional syntax
# Color = Enum('Color', [('RED', 1), ('GREEN', 2), ('BLUE', 3)])

def resolve_direction():
    None


def find_word(matrix, word):
    word_len = len(word)
    matrix_len = len(matrix)
    sub_matrix_len = len(matrix[0])

    direction = None
    first_letter = word[0]
    final_letter = word[-1]

    left_to_right = False
    right_to_left = False
    top_to_bottom = False
    bottom_to_top = False

    lol = []

    # while True:
    for index, sub_matrix in enumerate(matrix):
        for sub_index, letter in enumerate(sub_matrix):
            if letter == first_letter:
                lol.append({
                    'row': index,
                    'column': sub_index,
                    'letter': letter
                })
                break

    for value in lol:
        row = value['row']
        col = value['column']

        print(col)
        print(word_len)
        print(sub_matrix_len)

        # Check if it can go Left-to-Right (needs enough space to the right)
        if col + word_len > sub_matrix_len:
            left_to_right = True

        # Check if it can go Right-to-Left (needs enough space to the left)
        if col - word_len + 1 < 0:
            right_to_left = True

        # Check if it can go Top-to-Bottom (needs enough space downwards)
        if row + word_len > matrix_len:
            top_to_bottom = True

        # Check if it can go Bottom-to-Top (needs enough space upwards)
        if row - word_len + 1 < 0:
            bottom_to_top = True

        print(f"Left to Right: {left_to_right}")
        print(f"Right to Left: {right_to_left}")
        print(f"Top to Bottom: {top_to_bottom}")
        print(f"Bottom to Top: {bottom_to_top}")

    # for value in lol:
    #     print(f'value: {value}')
    #     print(f'sub_matrix_len: {sub_matrix_len}')
    #     print(f'value[\'row\']: {value['row']}')
    #     print(f'matrix[value[\'row\']]: {matrix[value['row']]}')
    #     print('\n')
    # for value in matrix:
    #     print(value)

    return matrix


find_word(
    [
        ["a", "c", "t"],
        ["t", "a", "t"],
        ["c", "t", "c"]
    ], "cat")
# should return [[0, 1], [2, 1]]
'''
find_word(
    [
        ["d", "o", "g"], 
        ["o", "g", "d"], 
        ["d", "g", "o"]
    ], "dog")
# should return [[0, 0], [0, 2]]
find_word(
    [
        ["h", "i", "s", "h"], 
        ["i", "s", "f", "s"], 
        ["f", "s", "i", "i"], 
        ["s", "h", "i", "f"]
    ], "fish") 
# should return [[3, 3], [0, 3]]
find_word(
    [
        ["f", "x", "o", "x"], 
        ["o", "x", "o", "f"], 
        ["f", "o", "f", "x"], 
        ["f", "x", "x", "o"]
    ], "fox")
# should return [[1, 3], [1, 1]].

'''
# left to right
# right to left
# top to bottom
# bottom to top