"""
Solution: Reverse Words in a String  [Easy]

Approach
--------
split, reverse, join.

Complexity: O(n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def reverse_words(s: str) -> str:
    return " ".join(reversed(s.split()))  # split() with no argument ignores extra spaces
