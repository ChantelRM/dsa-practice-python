from typing import Any, Dict, List, Optional, Set, Tuple



def heap_sort(nums: List[int]) -> List[int]:
    """
    Heap Sort  [Easy]

    The problem
    -----------
    Sort a list using a HEAP.

    A min-heap always lets you take out its smallest number quickly. So: put all
    the numbers in a heap, then take them out one by one. They come out from
    smallest to biggest. (Python's `heapq` module is allowed here. No sorted()
    or list.sort().)

    Parameters
    ----------
    nums (List[int]): the numbers to sort.

    Returns
    -------
    List[int]: a new list in ascending order.

    Examples
    --------
    Example 1
        Input:  nums = [5, 2, 9, 1, 5, 6]
        Output: [1, 2, 5, 5, 6, 9]
    Example 2
        Input:  nums = []
        Output: []

    Aim for
    -------
    O(n log n) time

    Hint
    ----
    heapq.heapify(list) turns a list into a heap. heapq.heappop(heap) removes
    and returns the smallest item.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
