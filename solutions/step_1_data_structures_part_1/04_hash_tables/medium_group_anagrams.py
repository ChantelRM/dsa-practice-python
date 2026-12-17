"""
Solution: Group Anagrams  [Medium]

Approach
--------
Sort the letters of each word to make a 'signature'. Words with the same
signature go in the same list.

Complexity: O(n * k log k) time where k is the longest word
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def group_anagrams(words: List[str]) -> List[List[str]]:
    groups = {}
    for w in words:
        key = "".join(sorted(w))  # anagrams share the same sorted letters
        groups.setdefault(key, []).append(w)
    return list(groups.values())
