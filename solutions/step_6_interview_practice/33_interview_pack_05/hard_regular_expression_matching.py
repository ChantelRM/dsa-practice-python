"""
Solution: Regular Expression Matching  [Hard]

Approach
--------
2D DP. The '*' case combines 'zero copies' and 'one more copy'.

Complexity: O(len(s) * len(p)) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def is_match(s: str, p: str) -> bool:
    m, n = len(s), len(p)
    # dp[i][j] is True if the first i letters of s match the first j symbols of p
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True
    for j in range(2, n + 1):
        if p[j - 1] == "*":
            dp[0][j] = dp[0][j - 2]  # 'x*' can match nothing
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if p[j - 1] == "*":
                dp[i][j] = dp[i][j - 2]  # use zero copies of the letter before '*'
                if p[j - 2] in (s[i - 1], "."):
                    dp[i][j] = dp[i][j] or dp[i - 1][j]  # use one more copy
            else:
                dp[i][j] = p[j - 1] in (s[i - 1], ".") and dp[i - 1][j - 1]
    return dp[m][n]
