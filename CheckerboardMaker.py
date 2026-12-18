def create_board(dimensions):
    board = []
    return_even = "O"
    return_odd = "X"
    for lines in range(dimensions[0]):
        row = []
        for cells in range(1,dimensions[1]+1):
            if cells % 2 == 0:
                row.append(return_even)
            else:
                row.append(return_odd)
        return_even, return_odd = return_odd, return_even

        board.append(row)

    return board

print(create_board([3, 3]))
#  should return [["X", "O", "X"], ["O", "X", "O"], ["X", "O", "X"]].
print(create_board([6, 1]))
#  should return [["X"], ["O"], ["X"], ["O"], ["X"], ["O"]].
print(create_board([2, 10]))
#  should return [["X", "O", "X", "O", "X", "O", "X", "O", "X", "O"], ["O", "X", "O", "X", "O", "X", "O", "X", "O", "X"]].
print(create_board([5, 4]))
#  should return [["X", "O", "X", "O"], ["O", "X", "O", "X"], ["X", "O", "X", "O"], ["O", "X", "O", "X"], ["X", "O", "X", "O"]].