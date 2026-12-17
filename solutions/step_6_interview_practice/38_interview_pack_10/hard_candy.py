"""
Solution: Candy  [Hard]

Approach
--------
Two greedy passes, one for each neighbour direction.

Complexity: O(n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def min_candies(ratings: List[int]) -> int:
    n = len(ratings)
    candy = [1] * n
    for i in range(1, n):                 # left to right: satisfy the LEFT neighbour
        if ratings[i] > ratings[i - 1]:
            candy[i] = candy[i - 1] + 1
    for i in range(n - 2, -1, -1):        # right to left: satisfy the RIGHT neighbour
        if ratings[i] > ratings[i + 1]:
            candy[i] = max(candy[i], candy[i + 1] + 1)
    return sum(candy)
