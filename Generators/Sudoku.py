from random import sample, randint

print("Welcome to Sudoku Generator")
diff = input("Enter the difficulty (E : easy, M : medium, H : hard): ").strip().upper()
while diff not in ["E", "M", "H"]:
    diff = input("Enter the difficulty (E : easy, M : medium, H : hard): ").strip().upper()

num_clues = {"E": 63, "M": 49, "H": 31}[diff]

sudoku = [[0 for _ in range(9)] for _ in range(9)]

def valid(board, row, col, num):
    """Check if num can be placed at board[row][col]."""
    for i in range(9):
        if board[row][i] == num or board[i][col] == num:
            return False
    start_row, start_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(3):
        for j in range(3):
            if board[start_row + i][start_col + j] == num:
                return False
    return True

def solve_board(board):
    """Backtracking solver to fill Sudoku completely."""
    for row in range(9):
        for col in range(9):
            if board[row][col] == 0:
                nums = sample(range(1, 10), 9) 
                for num in nums:
                    if valid(board, row, col, num):
                        board[row][col] = num
                        if solve_board(board):
                            return True
                        board[row][col] = 0
                return False
    return True

solve_board(sudoku)

cells_to_remove = 81 - num_clues
while cells_to_remove > 0:
    row, col = randint(0, 8), randint(0, 8)
    if sudoku[row][col] != 0:
        sudoku[row][col] = 0
        cells_to_remove -= 1

for i in range(9):
    print(" ".join(str(sudoku[i][j]) if sudoku[i][j] != 0 else "#" for j in range(9)))
    if (i + 1) % 3 == 0 and i < 8:
        print("-" * 17)
