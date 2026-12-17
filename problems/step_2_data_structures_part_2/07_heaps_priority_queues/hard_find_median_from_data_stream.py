from typing import Any, Dict, List, Optional, Set, Tuple



class MedianFinder:
    """
    Find Median From Data Stream  [Hard]

    The problem
    -----------
    The median is the middle number of a sorted list. If the list has an even
    length, it is the average of the two middle numbers.

    Numbers arrive one at a time. After any number arrives, you may be asked for
    the median of everything seen so far. Make it fast: do not re-sort every
    time.

    Methods you must write
    ----------------------
    add_num(num): take in a new number. Returns None.
    find_median(): return the median of all numbers added so far as a float.
        (Called only after at least one add.)

    Examples
    --------
    m = MedianFinder()
    m.add_num(1); m.add_num(2)
    m.find_median()  -> 1.5
    m.add_num(3)
    m.find_median()  -> 2.0

    Aim for
    -------
    add_num O(log n), find_median O(1)

    Hint
    ----
    Split the numbers into a smaller half and a bigger half. The smaller half
    needs fast access to its MAX; the bigger half needs fast access to its MIN.
    Keep both halves the same size (or one bigger).
    """

    def __init__(self):
        # TODO: create your two heaps here
        pass

    def add_num(self, num: int) -> None:
        raise NotImplementedError

    def find_median(self) -> float:
        raise NotImplementedError
