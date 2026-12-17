from typing import Any, Dict, List, Optional, Set, Tuple



class MyQueue:
    """
    Queue Using Two Stacks  [Easy]

    The problem
    -----------
    A queue is first-in, first-out (FIFO): the item added first is the first one
    to leave.

    Build a queue class using only TWO stacks (Python lists where you only use
    append() and pop() from the end). You may not use a deque or pop(0).

    Methods you must write
    ----------------------
    push(x): add x to the back of the queue. Returns None.
    pop(): remove the item at the FRONT and return it. (The queue is never empty
        when this is called.)
    peek(): return the item at the front WITHOUT removing it.
    empty(): return True if the queue has no items, otherwise False.

    Examples
    --------
    q = MyQueue()
    q.push(1); q.push(2)
    q.peek()   -> 1
    q.pop()    -> 1
    q.empty()  -> False

    Aim for
    -------
    Each method O(1) on average (amortized)

    Hint
    ----
    Use an 'inbox' stack for new items and an 'outbox' stack for leaving items.
    Only move items from inbox to outbox when outbox is empty.
    """

    def __init__(self):
        # TODO: set up your two stacks here
        pass

    def push(self, x: int) -> None:
        raise NotImplementedError

    def pop(self) -> int:
        raise NotImplementedError

    def peek(self) -> int:
        raise NotImplementedError

    def empty(self) -> bool:
        raise NotImplementedError
