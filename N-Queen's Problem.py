from typing import List

def solve_n_queens_all(n: int) -> List[List[str]]:
    solutions: List[List[str]] = []
    cols = [False] * n
    diag1 = set()  # r - c
    diag2 = set()  # r + c
    board = [["."] * n for _ in range(n)]

    def backtrack(r: int):
        if r == n:
            # Deep copy the board into a solution representation
            solutions.append(["".join(row) for row in board])
            return
        for c in range(n):
            if not cols[c] and (r - c) not in diag1 and (r + c) not in diag2:
                # place queen
                board[r][c] = "Q"
                cols[c] = True
                diag1.add(r - c)
                diag2.add(r + c)

                backtrack(r + 1)

                # undo
                board[r][c] = "."
                cols[c] = False
                diag1.remove(r - c)
                diag2.remove(r + c)

    backtrack(0)
    return solutions

# Example usage
if __name__ == "__main__":
    n = 4
    sols = solve_n_queens_all(n)
    print(f"Total solutions for N={n}: {len(sols)}")
    for idx, sol in enumerate(sols, 1):
        print(f"Solution {idx}:")
        for row in sol:
            print(row)
        print()