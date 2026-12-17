"""
Solution: Open the Lock  [Hard]

Approach
--------
BFS over lock states, generating the 8 neighbours of each state on the fly.

Complexity: O(10^4 * 8) time at most
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def open_lock(deadends: List[str], target: str) -> int:
    from collections import deque

    dead = set(deadends)
    if "0000" in dead:
        return -1
    if target == "0000":
        return 0
    queue = deque([("0000", 0)])
    seen = {"0000"}
    while queue:
        state, turns = queue.popleft()
        for i in range(4):
            digit = int(state[i])
            for step in (1, -1):
                nxt = state[:i] + str((digit + step) % 10) + state[i + 1:]
                if nxt in seen or nxt in dead:
                    continue
                if nxt == target:
                    return turns + 1
                seen.add(nxt)
                queue.append((nxt, turns + 1))
    return -1
