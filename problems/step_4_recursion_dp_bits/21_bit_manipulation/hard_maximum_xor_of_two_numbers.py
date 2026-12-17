from typing import Any, Dict, List, Optional, Set, Tuple



def find_max_xor(nums: List[int]) -> int:
    """
    Maximum XOR of Two Numbers  [Hard]

    The problem
    -----------
    XOR (^) of two numbers has a 1 in every bit position where the two numbers
    differ. For example 5 ^ 25 = 28.

    Find the biggest value of a ^ b where a and b are any two numbers from the
    list (they may be the same number twice, which gives 0).

    Trying every pair is O(n^2). Can you build the answer one bit at a time,
    starting from the left-most bit?

    Parameters
    ----------
    nums (List[int]): non-negative whole numbers.

    Returns
    -------
    int: the maximum XOR. Return 0 for an empty list.

    Examples
    --------
    Example 1
        Input:  nums = [3, 10, 5, 25, 2, 8]
        Output: 28
    Example 2
        Input:  nums = [0]
        Output: 0

    Aim for
    -------
    O(32 * n) time, O(n) space

    Hint
    ----
    Greedy by bit: for each bit from the top, hope the answer has a 1 there.
    Keep only the leading bits of each number (a 'prefix'). The hope is true if
    two prefixes XOR to your wished-for answer.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
