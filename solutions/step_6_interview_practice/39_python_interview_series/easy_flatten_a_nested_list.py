"""
Solution: Flatten a Nested List  [Easy]

Approach
--------
Recursion with isinstance.

Complexity: O(total items) time
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def flatten(nested: List[Any]) -> List[Any]:
    flat = []
    for item in nested:
        if isinstance(item, list):
            flat.extend(flatten(item))  # go deeper
        else:
            flat.append(item)
    return flat
