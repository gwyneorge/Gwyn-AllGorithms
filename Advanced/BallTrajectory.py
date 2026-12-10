def get_current_location(matrix: list[list])-> tuple[list, list]:
    previous_location = []
    current_location = []

    for li,lines in enumerate(matrix):
        for ci,columns in enumerate(lines):
            if columns == 2:
                current_location.extend([li, ci])
            elif columns == 1:
                previous_location.extend([li, ci])

    return previous_location,current_location

def get_next_location(matrix: list[list]) -> list:
    lines, columns = len(matrix), len(matrix[0])
    previous_location, current_location = get_current_location(matrix)

    direction_line = current_location[0] - previous_location[0]
    direction_column = current_location[1] - previous_location[1]

    # get the direction
    next_line = current_location[0] + direction_line
    next_column = current_location[1] + direction_column

    # check if line is out of bounce and normalize it, lines instead of ~4 is so the matrix can have n lines
    if next_line < 0 or next_line >= lines:
        direction_line = -direction_line

    # check is column is out of bounce and normalize it, columns instead of ~4 is so the matrix can have n columns
    if next_column < 0 or next_column >= columns:
        direction_column = -direction_column

    return [current_location[0] + direction_line, current_location[1] + direction_column]

print(get_next_location([[0,0,0,0], [0,0,0,0], [0,1,2,0], [0,0,0,0]]))
#should return [2, 3].
print(get_next_location([[0,0,0,0], [0,0,1,0], [0,2,0,0], [0,0,0,0]]))
# #should return [3, 0].
print(get_next_location([[0,2,0,0], [1,0,0,0], [0,0,0,0], [0,0,0,0]]))
# #should return [1, 2].
print(get_next_location([[0,0,0,0], [0,0,0,0], [2,0,0,0], [0,1,0,0]]))
# #should return [1, 1].
print(get_next_location([[0,0,0,0], [0,0,0,0], [0,0,1,0], [0,0,0,2]]))
print(get_next_location([[0,0,0,0],[0,0,0,0],[0,1,0,0],[0,2,0,0]]))
#should return [2, 1].
