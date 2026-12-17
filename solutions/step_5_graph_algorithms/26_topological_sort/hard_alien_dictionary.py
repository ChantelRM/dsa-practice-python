"""
Solution: Alien Dictionary  [Hard]

Approach
--------
Build a graph of letter rules from adjacent words, then run Kahn's
algorithm. A leftover letter means a cycle.

Complexity: O(total letters + rules) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def alien_order(words: List[str]) -> str:
    import heapq

    letters = {c for w in words for c in w}
    after = {c: set() for c in letters}
    indegree = {c: 0 for c in letters}
    for a, b in zip(words, words[1:]):
        if len(a) > len(b) and a.startswith(b):
            return ""  # 'abc' cannot come before 'ab'
        for x, y in zip(a, b):
            if x != y:
                if y not in after[x]:
                    after[x].add(y)
                    indegree[y] += 1
                break  # only the FIRST different letter gives a rule
    ready = [c for c in letters if indegree[c] == 0]
    heapq.heapify(ready)
    order = []
    while ready:
        c = heapq.heappop(ready)
        order.append(c)
        for nxt in after[c]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                heapq.heappush(ready, nxt)
    return "".join(order) if len(order) == len(letters) else ""
