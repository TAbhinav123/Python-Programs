def is_safe(board, row, col):
    # Check left row
    for i in range(col):
        if board[row][i] == 1:
            return False

    # Check upper left diagonal
    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check lower left diagonal
    i, j = row, col
    while i < len(board) and j >= 0:
        if board[i][j] == 1:
            return False
        i += 1
        j -= 1
    return True


def solve_nqueens(board, col):
    if col == len(board):    # All queens placed
        return True

    for row in range(len(board)):
        if is_safe(board, row, col):
            board[row][col] = 1      # Place queen

            if solve_nqueens(board, col + 1):
                return True

            board[row][col] = 0      # Backtrack
    return False


n = 4  # Try with 4 queens
board = [[0] * n for _ in range(n)]

if solve_nqueens(board, 0):
    for row in board:
        print(row)
else:
    print("No solution")
