"""
Given a matrix (array of arrays) representing the current state in Conway's Game of Life,
return the next state of the matrix using these rules:

1) Each cell is either 1 (alive) or 0 (dead).
2) A cell's neighbors are the up to eight surrounding cells (vertically, horizontally, and diagonally).
3) Cells on the edges have fewer than eight neighbors.

Rules for updating each cell:
1) Any live cell with fewer than two live neighbors dies (underpopulation).
2) Any live cell with two or three live neighbors lives on.
3) Any live cell with more than three live neighbors dies (overpopulation).
4) Any dead cell with exactly three live neighbors becomes alive (reproduction).

For example, given:
[
  [0, 1, 0],
  [0, 1, 1],
  [1, 1, 0]
]

return:
[
  [0, 1, 1],
  [0, 0, 1],
  [1, 1, 1]
]
Each cell updates according to the number of live neighbors.
For instance, [0][0] stays dead (2 live neighbors),
[0][1] stays alive (2 live neighbors),
[0][2] dies (3 live neighbors), and so on.

Tldr:
dead cell + 3 neighbors alive = revive cell
alive cell + alive neighbors < 2 = kill cell
alive cell + alive neighbors === 2 or 3 = keep cell alivce
alive cell + alive neighbors < 3 = kill cell
"""


def game_of_life(grid):

    return grid


print(game_of_life(
    [
        [0, 1, 0],
        [0, 1, 1],
        [1, 1, 0]
    ]))
# should return [
# [0, 1, 1],
# [0, 0, 1],
# [1, 1, 1]
# ].
print(game_of_life(
    [
        [1, 1, 0, 0],
        [1, 0, 1, 0],
        [0, 1, 1, 1],
        [0, 0, 1, 0]
    ]))
# should return [
# [1, 1, 0, 0],
# [1, 0, 0, 1],
# [0, 0, 0, 1],
# [0, 1, 1, 1]
# ].
print(game_of_life(
    [
        [1, 0, 0],
        [0, 1, 0],
        [0, 0, 1]
    ]))
# should return [
# [0, 0, 0],
# [0, 1, 0],
# [0, 0, 0]
# ].
print(game_of_life(
    [
        [0, 1, 1, 0],
        [1, 1, 0, 1],
        [0, 1, 1, 0],
        [0, 0, 1, 0]
    ]))
# should return [
# [1, 1, 1, 0],
# [1, 0, 0, 1],
# [1, 0, 0, 1],
# [0, 1, 1, 0]
# ].