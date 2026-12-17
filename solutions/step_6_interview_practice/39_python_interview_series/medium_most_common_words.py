"""
Solution: Most Common Words  [Medium]

Approach
--------
Counter plus a sort with a tuple key.

Complexity: O(n log n) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def top_words(text: str, n: int) -> List[str]:
    from collections import Counter

    counts = Counter(text.lower().split())
    ranked = sorted(counts, key=lambda word: (-counts[word], word))  # high count first, then A-Z
    return ranked[:n]
