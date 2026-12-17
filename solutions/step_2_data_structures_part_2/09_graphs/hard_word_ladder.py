"""
Solution: Word Ladder  [Hard]

Approach
--------
BFS over words. For each word, try changing each position to each letter a-z
and keep the results that are in the word set.

Complexity: O(N * L * 26) time, N words of length L
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def ladder_length(begin_word: str, end_word: str, word_list: List[str]) -> int:
    from collections import deque

    words = set(word_list)
    if end_word not in words:
        return 0
    queue = deque([(begin_word, 1)])
    seen = {begin_word}
    while queue:
        word, steps = queue.popleft()
        if word == end_word:
            return steps
        for i in range(len(word)):
            for ch in "abcdefghijklmnopqrstuvwxyz":
                nxt = word[:i] + ch + word[i + 1:]
                if nxt in words and nxt not in seen:
                    seen.add(nxt)
                    queue.append((nxt, steps + 1))
    return 0
