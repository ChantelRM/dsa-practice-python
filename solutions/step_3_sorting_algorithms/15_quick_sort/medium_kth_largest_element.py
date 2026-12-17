"""
Solution: Kth Largest Element  [Medium]

Approach
--------
Quickselect: partition, then continue only in the part that contains the
target index. (A heap of size k also works.)

Complexity: O(n) on average
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def find_kth_largest(nums: List[int], k: int) -> int:
    import random

    target = len(nums) - k  # index this number would have in a sorted list
    items = list(nums)
    while True:
        pivot = random.choice(items)
        smaller = [x for x in items if x < pivot]
        equal = [x for x in items if x == pivot]
        bigger = [x for x in items if x > pivot]
        if target < len(smaller):
            items = smaller                      # the answer is among the smaller numbers
        elif target < len(smaller) + len(equal):
            return pivot                         # the pivot sits exactly at the target index
        else:
            target -= len(smaller) + len(equal)  # skip past everything we threw away
            items = bigger
