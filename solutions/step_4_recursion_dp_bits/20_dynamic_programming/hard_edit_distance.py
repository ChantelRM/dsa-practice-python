"""
Solution: Edit Distance  [Hard]

Approach
--------
2D dynamic programming. The three neighbours correspond to delete, insert
and replace.

Complexity: O(len(a) * len(b)) time and space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def edit_distance(a: str, b: str) -> int:
    m, n = len(a), len(b)
    # dp[i][j] = moves to turn the first i letters of a into the first j letters of b
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i  # delete i letters
    for j in range(n + 1):
        dp[0][j] = j  # insert j letters
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]  # same letter: no cost
            else:
                dp[i][j] = 1 + min(dp[i - 1][j],      # delete from a
                                   dp[i][j - 1],      # insert into a
                                   dp[i - 1][j - 1])  # replace
    return dp[m][n]
