"""
Solution: Radix Sort With Negatives  [Hard]

Approach
--------
Separate the signs. Sort |negatives| with radix sort and reverse them (and
re-negate), then append the sorted non-negatives.

Complexity: O(d * (n + 10)) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def radix_sort_with_negatives(nums: List[int]) -> List[int]:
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

    negatives = [-x for x in nums if x < 0]
    others = [x for x in nums if x >= 0]
    sorted_neg = [-x for x in reversed(radix(negatives))]  # bigger absolute value = smaller number
    return sorted_neg + radix(others)
