from typing import Any, Dict, List, Optional, Set, Tuple



def k_smallest_pairs(nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
    """
    K Smallest Pairs  [Hard]

    The problem
    -----------
    You have two sorted lists. Make pairs [u, v] where u comes from nums1 and v
    comes from nums2. The 'sum' of a pair is u + v.

    Return the k pairs with the SMALLEST sums. There can be a lot of pairs
    (len(nums1) * len(nums2)), so do not build them all.

    Parameters
    ----------
    nums1 (List[int]): a list sorted ascending.
    nums2 (List[int]): another list sorted ascending.
    k (int): how many pairs you want.

    Returns
    -------
    List[List[int]]: up to k pairs [u, v] with the smallest sums. If there are
    fewer than k pairs, return all of them.

    Examples
    --------
    Example 1
        Input:  nums1 = [1, 7, 11], nums2 = [2, 4, 6], k = 3
        Output: [[1, 2], [1, 4], [1, 6]]
    Example 2
        Input:  nums1 = [1, 1, 2], nums2 = [1, 2, 3], k = 2
        Output: [[1, 1], [1, 1]]

    Aim for
    -------
    O(k log k) time

    Hint
    ----
    The smallest pair is always (nums1[0], nums2[0]). After taking a pair (i,
    j), the next candidate from that row is (i, j+1). Keep the candidates in a
    min-heap.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
