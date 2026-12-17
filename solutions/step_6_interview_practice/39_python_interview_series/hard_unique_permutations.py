"""
Solution: Unique Permutations  [Hard]

Approach
--------
Backtracking over sorted numbers with a 'skip equal neighbour' rule.

Complexity: O(n * n!) worst case
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def unique_permutations(nums: List[int]) -> List[List[int]]:
    nums = sorted(nums)  # sorting puts equal numbers next to each other
    used = [False] * len(nums)
    result = []
    path = []

    def backtrack():
        if len(path) == len(nums):
            result.append(path[:])
            return
        for i in range(len(nums)):
            if used[i]:
                continue
            # skip a repeat unless its twin on the left is already in use
            if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                continue
            used[i] = True
            path.append(nums[i])
            backtrack()
            path.pop()
            used[i] = False

    backtrack()
    return result
