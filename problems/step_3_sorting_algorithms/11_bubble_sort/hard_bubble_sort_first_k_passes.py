from typing import Any, Dict, List, Optional, Set, Tuple



def bubble_sort_k_passes(nums: List[int], k: int) -> List[int]:
    """
    Bubble Sort: First k Passes  [Hard]

    The problem
    -----------
    One 'pass' of bubble sort goes from the left end to the right end once,
    swapping neighbours that are in the wrong order.

    Do exactly k passes (or stop sooner if the list is already sorted) and
    return what the list looks like at that moment. Do not run the full sort.

    Remember: after each pass the biggest number that is not yet placed has
    reached its final spot on the right.

    Parameters
    ----------
    nums (List[int]): the numbers.
    k (int): how many passes to run (0 or more).

    Returns
    -------
    List[int]: the list after k passes. A new list; do not change the input.

    Examples
    --------
    Example 1
        Input:  nums = [5, 1, 4, 2, 8], k = 1
        Output: [1, 4, 2, 5, 8]
    Example 2
        Input:  nums = [5, 1, 4, 2, 8], k = 2
        Output: [1, 2, 4, 5, 8]

    Aim for
    -------
    O(n * k) time

    Hint
    ----
    Write bubble sort with an outer loop for passes. Limit that outer loop to k
    passes. Copy the list first so the input is not changed.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
