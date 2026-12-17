"""
Solution: Maximum Gap  [Medium]

Approach
--------
Bucket idea: with n numbers over a range, the max gap is at least
range/(n-1). So only gaps BETWEEN buckets matter; compare each bucket's min
with the previous bucket's max.

Complexity: O(n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def maximum_gap(nums: List[int]) -> int:
    if len(nums) < 2:
        return 0
    lo, hi = min(nums), max(nums)
    if lo == hi:
        return 0
    n = len(nums)
    size = max(1, (hi - lo) // (n - 1))   # width of each bucket: the answer is at least this big
    count = (hi - lo) // size + 1
    bucket_min = [None] * count
    bucket_max = [None] * count
    for x in nums:
        b = (x - lo) // size
        bucket_min[b] = x if bucket_min[b] is None else min(bucket_min[b], x)
        bucket_max[b] = x if bucket_max[b] is None else max(bucket_max[b], x)
    best = 0
    prev_max = lo
    for b in range(count):
        if bucket_min[b] is None:
            continue
        best = max(best, bucket_min[b] - prev_max)  # gap BETWEEN buckets
        prev_max = bucket_max[b]
    return best
