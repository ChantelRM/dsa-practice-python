"""
Solution: Word Search II  [Hard]

Approach
--------
Build a trie of the words. DFS from every cell, walking the trie at the same
time. When a node holds a full word, collect it. Prune empty branches to
keep it fast.

Complexity: Roughly O(cells * 4 * 3^(L-1)) worst case, but pruning makes it fast in practice
"""

from typing import Any, Dict, List, Optional, Set, Tuple



def find_words(board: List[List[str]], words: List[str]) -> List[str]:
    root = {}
    for w in words:
        node = root
        for ch in w:
            node = node.setdefault(ch, {})
        node["$"] = w
    if not board:
        return []
    rows, cols = len(board), len(board[0])
    found = []

    def dfs(r, c, parent):
        ch = board[r][c]
        node = parent.get(ch)
        if node is None:
            return
        if "$" in node:
            found.append(node.pop("$"))  # pop so the word is only reported once
        board[r][c] = "#"  # mark as used
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                dfs(nr, nc, node)
        board[r][c] = ch  # put the letter back
        if not node:
            parent.pop(ch)  # prune: nothing left to find down this path

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, root)
    return found
