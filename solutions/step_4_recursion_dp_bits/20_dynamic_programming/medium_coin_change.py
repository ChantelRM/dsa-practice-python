"""
Solution: Coin Change  [Medium]

Approach
--------
Bottom-up DP over amounts 0..amount, trying every coin as the last one used.

Complexity: O(amount * number of coins) time, O(amount) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def coin_change(coins: List[int], amount: int) -> int:
    IMPOSSIBLE = amount + 1
    dp = [0] + [IMPOSSIBLE] * amount  # dp[a] = fewest coins to make a
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != IMPOSSIBLE else -1
