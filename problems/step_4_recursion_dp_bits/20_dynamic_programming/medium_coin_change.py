from typing import Any, Dict, List, Optional, Set, Tuple



def coin_change(coins: List[int], amount: int) -> int:
    """
    Coin Change  [Medium]

    The problem
    -----------
    You have coins of different values, and as many of each as you want. What is
    the FEWEST number of coins that add up to exactly `amount`?

    If it is impossible, return -1.

    Parameters
    ----------
    coins (List[int]): the coin values (all positive).
    amount (int): the total you need to make (0 or more).

    Returns
    -------
    int: the fewest coins, 0 if amount is 0, or -1 if the amount cannot be made.

    Examples
    --------
    Example 1
        Input:  coins = [1, 2, 5], amount = 11
        Output: 3
    Example 2
        Input:  coins = [2], amount = 3
        Output: -1

    Aim for
    -------
    O(amount * number of coins) time, O(amount) space

    Hint
    ----
    Let dp[a] be the fewest coins for amount a. To make a, the last coin could
    be any coin c, so dp[a] = 1 + min(dp[a - c]). Fill the table from 0 upward.
    Greedy (always taking the biggest coin) does NOT always work.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
