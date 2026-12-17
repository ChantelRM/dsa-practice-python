"""
Solution: Max Points on a Line  [Hard]

Approach
--------
For each anchor point, count slopes in a dictionary. The most common slope
gives the best line through that anchor.

Complexity: O(n^2) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def max_points(points: List[List[int]]) -> int:
    from math import gcd

    n = len(points)
    if n <= 2:
        return n
    best = 0
    for i in range(n):
        slopes = {}
        for j in range(i + 1, n):
            dx = points[j][0] - points[i][0]
            dy = points[j][1] - points[i][1]
            g = gcd(dx, dy)           # reduce the slope so 2/4 and 1/2 look the same
            dx, dy = dx // g, dy // g
            if dx < 0 or (dx == 0 and dy < 0):
                dx, dy = -dx, -dy     # one direction only, so up and down match
            slopes[(dx, dy)] = slopes.get((dx, dy), 0) + 1
        if slopes:
            best = max(best, max(slopes.values()) + 1)  # +1 for point i itself
    return best
