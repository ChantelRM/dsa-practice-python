"""
Solution: Valid Anagram  [Easy]

Approach
--------
Compare letter counts.

Complexity: O(n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def is_anagram(s: str, t: str) -> bool:
    from collections import Counter

    return Counter(s) == Counter(t)
