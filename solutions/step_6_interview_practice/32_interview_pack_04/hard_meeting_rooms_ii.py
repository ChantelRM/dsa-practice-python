"""
Solution: Meeting Rooms II  [Hard]

Approach
--------
Sort by start, and use a min-heap of end times to reuse rooms.

Complexity: O(n log n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def min_meeting_rooms(intervals: List[List[int]]) -> int:
    import heapq

    rooms = []  # min-heap of end times of meetings currently using a room
    for start, end in sorted(intervals):
        if rooms and rooms[0] <= start:
            heapq.heapreplace(rooms, end)  # the earliest-ending room is free: reuse it
        else:
            heapq.heappush(rooms, end)     # no free room: open a new one
    return len(rooms)
