"""
Solution: Top K Frequent Elements  [Medium]

Approach
--------
Count with a Counter, then use a heap (nlargest) to pick the k keys with the
biggest counts.

Complexity: O(n log k) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def top_k_frequent(nums: List[int], k: int) -> List[int]:
    import heapq
    from collections import Counter

    counts = Counter(nums)
    return heapq.nlargest(k, counts.keys(), key=counts.get)
