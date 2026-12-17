from typing import Any, Dict, List, Optional, Set, Tuple



class Trie:
    """
    Implement a Trie  [Medium]

    The problem
    -----------
    A trie (say 'try') is a tree that stores words one letter at a time, so
    words with the same beginning share the same path. It makes searching by
    prefix fast.

    Build a Trie class that stores lowercase words.

    Methods you must write
    ----------------------
    insert(word): store the word. Returns None.
    search(word): True if this exact word was inserted before, otherwise False.
    starts_with(prefix): True if any inserted word begins with prefix, otherwise
        False.

    Examples
    --------
    t = Trie()
    t.insert('apple')
    t.search('apple')    -> True
    t.search('app')      -> False
    t.starts_with('app') -> True

    Aim for
    -------
    O(length of the word) per call

    Hint
    ----
    Each node can be a dictionary from a letter to the next node. You also need
    a way to mark 'a word ends here' (so 'app' is different from just being part
    of 'apple').
    """

    def __init__(self):
        # TODO: create the root of your trie here
        pass

    def insert(self, word: str) -> None:
        raise NotImplementedError

    def search(self, word: str) -> bool:
        raise NotImplementedError

    def starts_with(self, prefix: str) -> bool:
        raise NotImplementedError
