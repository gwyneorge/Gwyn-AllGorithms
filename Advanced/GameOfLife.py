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
dead cell + 3 == neighbors alive = revive cell
alive cell + alive neighbors < 2 = kill cell
alive cell + alive neighbors < 3 = kill cell
alive cell + alive neighbors === 2 or 3 = keep cell alivce
"""
from enum import Enum

class CellType(Enum):
    CENTER = "Center"
    SIDE = "Side"
    CORNER = "Corner"

OFFSETS = [(dr, dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if (dr, dc) != (0, 0)]

def check_neighbor(neighbor_status):
    return 1 if neighbor_status == 1 else 0

# filters offsets down to the ones that land inside the grid, so edge and corner cells automatically get 5 or 3 neighbors instead of 8.
def _in_bounds(grid, row, col):
    rows, cols = len(grid), len(grid[0])
    return [(dr, dc) for dr, dc in OFFSETS
            if 0 <= row + dr < rows and 0 <= col + dc < cols]

def _count(grid, row, col, offsets):
    alive_neighbors = dead_neighbors = 0
    for dr, dc in offsets:
        status = check_neighbor(grid[row + dr][col + dc])
        alive_neighbors += status
        dead_neighbors += 1 - status

    return (('alive_neighbors', alive_neighbors), ('dead_neighbors', dead_neighbors))

def resolve_center(cell_index, grid):
    row, col = cell_index
    return _count(grid, row, col, OFFSETS)

def resolve_side(cell_index, grid):
    row, col = cell_index
    return _count(grid, row, col, _in_bounds(grid, row, col))

def resolve_corner(cell_index, grid):
    row, col = cell_index
    return _count(grid, row, col, _in_bounds(grid, row, col))

def resolve_neighbors(cell_type, cell_index, grid):
    match cell_type:
        case CellType.CENTER:
            neighbors_status = resolve_center(cell_index, grid)
        case CellType.SIDE:
            neighbors_status = resolve_side(cell_index, grid)
        case CellType.CORNER:
            neighbors_status = resolve_corner(cell_index, grid)
        case _:
            raise ValueError(f"Unknown cell_type: {cell_type!r}")

    return neighbors_status

def game_of_life(grid:list[list])->list[list]:

    upgraded_matrix = []

    lines_len = len(grid) - 1
    columns_len = len(grid[0]) - 1

    # navigate matrix
    for line_index,line in enumerate(grid):
        upgraded_line = []
        for cell_index,cell in enumerate(line):
            if (line_index == 0 or line_index == lines_len) and (cell_index == 0 or cell_index == columns_len):
                cell_type = CellType.CORNER
            elif (line_index == 0 or line_index == lines_len) ^ (cell_index == 0 or cell_index == columns_len):
                cell_type = CellType.SIDE
            else:
                cell_type = CellType.CENTER

            neighbors = resolve_neighbors(cell_type,(line_index,cell_index),grid)

            alive_neighbors = neighbors[0][1]
            dead_neighbors = neighbors[1][1]

            # print(('cell:',(line_index,cell_index)))
            # print(('cell status:',cell))
            # print(('alive_neighbors',alive_neighbors))
            # print(('dead_neighbors',dead_neighbors))

            update_cell = 0

            if cell == 0:
                if alive_neighbors == 3:
                    update_cell = 1
            elif cell == 1:
                if alive_neighbors < 2:
                    update_cell = 0
                elif alive_neighbors <= 3:
                    update_cell = 1
                else:
                    update_cell = 0

            # print(('results:',update_cell))
            #
            # print('\n')

            upgraded_line.append(update_cell)

        upgraded_matrix.append(upgraded_line)

    return upgraded_matrix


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
