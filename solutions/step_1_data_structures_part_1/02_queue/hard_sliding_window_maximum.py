"""
Solution: Sliding Window Maximum  [Hard]

Approach
--------
A monotonic deque. New numbers remove all smaller numbers from the back
(they can never win). The front is the max; remove it when its index leaves
the window.

Complexity: O(n) time, O(k) space
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def max_sliding_window(nums: List[int], k: int) -> List[int]:
    from collections import deque

    dq = deque()  # indexes whose values are in decreasing order
    out = []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:  # smaller numbers can never be a maximum again
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:  # the front has slid out of the window
            dq.popleft()
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out
