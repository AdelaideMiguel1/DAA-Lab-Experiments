from typing import List, Optional

def find_empty(board: List[List[int]]) -> Optional[tuple]:
    """Return the (row, col) of an empty cell (0), or None if full."""
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return r, c
    return None

def is_valid(board: List[List[int]], row: int, col: int, val: int) -> bool:
    """Check if placing val at (row, col) is valid."""
    # Row check
    if any(board[row][c] == val for c in range(9)):
        return False
    # Column check
    if any(board[r][col] == val for r in range(9)):
        return False
    # 3x3 subgrid check
    start_r, start_c = 3 * (row // 3), 3 * (col // 3)
    for r in range(start_r, start_r + 3):
        for c in range(start_c, start_c + 3):
            if board[r][c] == val:
                return False
    return True

def solve(board: List[List[int]]) -> bool:
    """Backtracking solver. Modifies board in-place. Returns True if solvable."""
    empty = find_empty(board)
    if not empty:
        return True  # Solved
    r, c = empty

    for val in range(1, 10):
        if is_valid(board, r, c, val):
            board[r][c] = val
            if solve(board):
                return True
            board[r][c] = 0  # backtrack
    return False

def print_board(board: List[List[int]]) -> None:
    for r in range(9):
        row = board[r]
        print(" ".join(str(n) if n != 0 else "." for n in row))
        if r % 3 == 2 and r != 8:
            print("-" * 17)

# Example usage
if __name__ == "__main__":
    puzzle = [
        [5,3,0, 0,7,0, 0,0,0],
        [6,0,0, 1,9,5, 0,0,0],
        [0,9,8, 0,0,0, 0,6,0],

        [8,0,0, 0,6,0, 0,0,3],
        [4,0,0, 8,0,3, 0,0,1],
        [7,0,0, 0,2,0, 0,0,6],

        [0,6,0, 0,0,0, 2,8,0],
        [0,0,0, 4,1,9, 0,0,5],
        [0,0,0, 0,8,0, 0,7,9],
    ]

    print("Input puzzle:")
    print_board(puzzle)
    if solve(puzzle):
        print("\nSolved puzzle:")
        print_board(puzzle)
    else:
        print("No solution exists for the given puzzle.")