from typing import Any, Dict, List, Optional, Set, Tuple



def max_profit(prices: List[int]) -> int:
    """
    Best Time to Buy and Sell Stock  [Easy]

    The problem
    -----------
    prices[i] is the price of a stock on day i. You may buy ONCE and sell ONCE
    later. What is the biggest profit you can make?

    Parameters
    ----------
    prices (List[int]): the price on each day.

    Returns
    -------
    int: the maximum profit, or 0 if you cannot make any profit.

    Examples
    --------
    Example 1
        Input:  prices = [7, 1, 5, 3, 6, 4]
        Output: 5
    Example 2
        Input:  prices = [7, 6, 4, 3, 1]
        Output: 0

    Aim for
    -------
    O(n) time, O(1) space

    Hint
    ----
    Walk through the days once. Remember the lowest price seen so far. Today's
    best profit is today's price minus that lowest price.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
