"""
Solution: N-Queens: Count the Solutions  [Hard]

Approach
--------
Backtracking row by row with sets for the used column and the two diagonals.

Complexity: Exponential, but pruning makes n = 8 instant
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def count_n_queens(n: int) -> int:
    columns = set()
    diag_down = set()  # cells on the same "\\" diagonal share row - col
    diag_up = set()    # cells on the same "/" diagonal share row + col

    def place(row):
        if row == n:
            return 1
        total = 0
        for col in range(n):
            if col in columns or row - col in diag_down or row + col in diag_up:
                continue
            columns.add(col)
            diag_down.add(row - col)
            diag_up.add(row + col)
            total += place(row + 1)
            columns.remove(col)       # undo the choice (backtrack)
            diag_down.remove(row - col)
            diag_up.remove(row + col)
        return total

    return place(0)
