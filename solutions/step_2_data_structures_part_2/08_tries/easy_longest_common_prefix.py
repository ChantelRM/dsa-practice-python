"""
Solution: Longest Common Prefix  [Easy]

Approach
--------
Build a trie (nested dictionaries). The common prefix is the single-branch
path from the root.

Complexity: O(total letters) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def longest_common_prefix(words: List[str]) -> str:
    if not words:
        return ""
    root = {}
    for w in words:
        node = root
        for ch in w:
            node = node.setdefault(ch, {})
        node["$"] = True  # marks the end of a word
    prefix = []
    node = root
    # walk down while there is exactly one way to go and no word ends here
    while len(node) == 1 and "$" not in node:
        ch = next(iter(node))
        prefix.append(ch)
        node = node[ch]
    return "".join(prefix)
