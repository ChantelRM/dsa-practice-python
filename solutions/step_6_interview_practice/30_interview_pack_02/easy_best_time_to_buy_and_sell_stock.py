"""
Solution: Best Time to Buy and Sell Stock  [Easy]

Approach
--------
One pass tracking the minimum price so far.

Complexity: O(n) time, O(1) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def max_profit(prices: List[int]) -> int:
    lowest = float("inf")
    best = 0
    for p in prices:
        lowest = min(lowest, p)          # cheapest day to buy so far
        best = max(best, p - lowest)     # profit if we sell today
    return best
