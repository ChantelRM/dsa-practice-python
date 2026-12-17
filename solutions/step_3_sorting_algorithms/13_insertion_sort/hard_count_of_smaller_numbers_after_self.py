"""
Solution: Count of Smaller Numbers After Self  [Hard]

Approach
--------
Right-to-left pass with a sorted list. The insertion index of x equals the
count of smaller numbers already seen.

Complexity: O(n^2) worst case with list.insert (O(n log n) is possible with a merge sort or a Fenwick tree)
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def count_smaller(nums: List[int]) -> List[int]:
    import bisect

    seen = []  # sorted numbers we have already passed (everything to the right)
    answer = []
    for x in reversed(nums):
        pos = bisect.bisect_left(seen, x)  # how many seen numbers are strictly smaller than x
        answer.append(pos)
        seen.insert(pos, x)
    return answer[::-1]
