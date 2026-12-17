"""
Solution: Rotate Image  [Medium]

Approach
--------
Reverse rows, then transpose. (The in-place version swaps four cells at a
time.)

Complexity: O(n^2) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def rotate_matrix(matrix: List[List[int]]) -> List[List[int]]:
    n = len(matrix)
    # step 1: flip upside down; step 2: swap rows and columns (transpose)
    flipped = matrix[::-1]
    return [[flipped[r][c] for r in range(n)] for c in range(n)]
