"""
Solution: LRU Cache  [Hard]

Approach
--------
Dictionary key -> node. The linked list keeps nodes ordered from newest
(front) to oldest (back). Every use moves the node to the front; overflow
drops the back node.

Complexity: get and put both O(1)
"""

from typing import Any, Dict, List, Optional, Set, Tuple



class _Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.map = {}  # key -> node
        self.head, self.tail = _Node(0, 0), _Node(0, 0)  # fake ends: head side = newest
        self.head.next, self.tail.prev = self.tail, self.head

    def _remove(self, node):
        node.prev.next, node.next.prev = node.next, node.prev

    def _add_front(self, node):
        node.next, node.prev = self.head.next, self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key: int) -> int:
        if key not in self.map:
            return -1
        node = self.map[key]
        self._remove(node)
        self._add_front(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            self._remove(self.map[key])
        node = _Node(key, value)
        self.map[key] = node
        self._add_front(node)
        if len(self.map) > self.cap:
            oldest = self.tail.prev
            self._remove(oldest)
            del self.map[oldest.key]
