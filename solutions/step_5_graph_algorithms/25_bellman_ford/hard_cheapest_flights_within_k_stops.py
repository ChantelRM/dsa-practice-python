"""
Solution: Cheapest Flights Within K Stops  [Hard]

Approach
--------
Bellman-Ford limited to k + 1 rounds. The copy of the cost array stops a
round from chaining several flights together.

Complexity: O(k * E) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def find_cheapest_price(n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
    INF = float("inf")
    cost = [INF] * n
    cost[src] = 0
    for _ in range(k + 1):  # one round = one more flight allowed
        new_cost = cost[:]  # use a COPY so a round only adds ONE flight
        for a, b, price in flights:
            if cost[a] != INF and cost[a] + price < new_cost[b]:
                new_cost[b] = cost[a] + price
        cost = new_cost
    return -1 if cost[dst] == INF else cost[dst]
