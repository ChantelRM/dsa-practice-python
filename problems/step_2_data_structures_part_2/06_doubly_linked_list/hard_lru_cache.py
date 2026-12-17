from typing import Any, Dict, List, Optional, Set, Tuple



class LRUCache:
    """
    LRU Cache  [Hard]

    The problem
    -----------
    A cache keeps a limited number of items. When it is full and you add a new
    item, it throws away the LEAST RECENTLY USED one (the item nobody has
    touched for the longest time). Both get and put count as 'using' an item.

    Build it so that get and put both run in O(1) time. The classic answer is a
    dictionary PLUS a doubly linked list.

    Methods you must write
    ----------------------
    LRUCache(capacity): a cache that holds at most `capacity` items.
    get(key): return the value for key, or -1 if it is not in the cache.
    put(key, value): add or update the item. If this makes the cache too big,
        remove the least recently used item. Returns None.

    Examples
    --------
    cache = LRUCache(2)
    cache.put(1, 1); cache.put(2, 2)
    cache.get(1)    -> 1
    cache.put(3, 3)  # cache is full, so key 2 (least recently used) is removed
    cache.get(2)    -> -1

    Aim for
    -------
    get and put both O(1)

    Hint
    ----
    A dictionary finds a node in O(1). A doubly linked list moves a node to the
    front or removes the back node in O(1). Use both together.
    """

    def __init__(self, capacity: int):
        # TODO: set up your dictionary and linked list here
        pass

    def get(self, key: int) -> int:
        raise NotImplementedError

    def put(self, key: int, value: int) -> None:
        raise NotImplementedError
