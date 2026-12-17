"""
Solution: Radix Sort  [Easy]

Approach
--------
LSD radix sort: stable bucket pass per digit, from the last digit to the
first.

Complexity: O(d * (n + 10)) time where d is the number of digits of the biggest number
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def radix_sort(nums: List[int]) -> List[int]:
    def radix(arr):
        if not arr:
            return arr
        biggest = max(arr)
        place = 1
        while biggest // place > 0:
            buckets = [[] for _ in range(10)]
            for x in arr:
                buckets[(x // place) % 10].append(x)  # sort by the current digit
            arr = [x for bucket in buckets for x in bucket]
            place *= 10
        return arr

    return radix(list(nums))
