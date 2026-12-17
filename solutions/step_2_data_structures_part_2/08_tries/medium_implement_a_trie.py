"""
Solution: Implement a Trie  [Medium]

Approach
--------
Nested dictionaries. Insert follows/creates one dictionary per letter and
marks the end with a special key. search needs the end mark; starts_with
does not.

Complexity: O(length of the word) per call
"""

from typing import Any, Dict, List, Optional, Set, Tuple



class Trie:
    def __init__(self):
        self.root = {}

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = True  # a word ends here

    def _walk(self, text):
        node = self.root
        for ch in text:
            if ch not in node:
                return None
            node = node[ch]
        return node

    def search(self, word: str) -> bool:
        node = self._walk(word)
        return node is not None and "$" in node

    def starts_with(self, prefix: str) -> bool:
        return self._walk(prefix) is not None
