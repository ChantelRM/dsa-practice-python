"""
Solution: Queue Using Two Stacks  [Easy]

Approach
--------
Pushing is easy: add to the inbox. When we need the front, we pour the inbox
into the outbox, which reverses the order, so the oldest item ends up on
top.

Complexity: Each method O(1) on average (amortized)
"""

from typing import Any, Dict, List, Optional, Set, Tuple



class MyQueue:
    def __init__(self):
        self.inbox = []   # new items land here
        self.outbox = []  # items leave from here (already reversed)

    def _shift(self):
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())

    def push(self, x: int) -> None:
        self.inbox.append(x)

    def pop(self) -> int:
        self._shift()
        return self.outbox.pop()

    def peek(self) -> int:
        self._shift()
        return self.outbox[-1]

    def empty(self) -> bool:
        return not self.inbox and not self.outbox
