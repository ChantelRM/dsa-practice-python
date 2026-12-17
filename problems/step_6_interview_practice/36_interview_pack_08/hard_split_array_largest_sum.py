from typing import Any, Dict, List, Optional, Set, Tuple



def split_array(nums: List[int], k: int) -> int:
    """
    Split Array Largest Sum  [Hard]

    The problem
    -----------
    Cut the list into exactly k pieces (each piece is a run of neighbouring
    numbers, and none is empty). The 'cost' of a way to cut is the BIGGEST piece
    sum. Find the cutting with the smallest cost.

    Trick: binary search on the ANSWER. Guess a limit L and ask 'can I cut into
    k or fewer pieces with every piece sum <= L?'

    Parameters
    ----------
    nums (List[int]): non-negative numbers.
    k (int): the number of pieces (1 <= k <= len(nums)).

    Returns
    -------
    int: the smallest possible 'biggest piece sum'.

    Examples
    --------
    Example 1
        Input:  nums = [7, 2, 5, 10, 8], k = 2
        Output: 18
    Example 2
        Input:  nums = [1, 2, 3, 4, 5], k = 2
        Output: 9

    Aim for
    -------
    O(n log(sum)) time

    Hint
    ----
    The answer is at least max(nums) (one piece must hold the biggest number)
    and at most sum(nums) (one piece total). For any guess, greedily count the
    pieces you need. Binary search the guess.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
