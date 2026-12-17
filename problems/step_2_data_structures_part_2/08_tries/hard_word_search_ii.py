from typing import Any, Dict, List, Optional, Set, Tuple



def find_words(board: List[List[str]], words: List[str]) -> List[str]:
    """
    Word Search II  [Hard]

    The problem
    -----------
    You have a grid of letters and a list of words. A word is 'found' if you can
    spell it by moving from letter to letter (up, down, left or right) without
    using the same cell twice in one word.

    Return every word from the list that can be found.

    Parameters
    ----------
    board (List[List[str]]): the grid of single letters.
    words (List[str]): the words to look for.

    Returns
    -------
    List[str]: the words that exist on the board, in any order, no duplicates.

    Examples
    --------
    Example 1
        Input:  board = [['o', 'a', 'a', 'n'], ['e', 't', 'a', 'e'], ['i', 'h', 'k', 'r'], ['i', 'f', 'l', 'v']], words = ['oath', 'pea', 'eat', 'rain']
        Output: ['eat', 'oath']
    Example 2
        Input:  board = [['a', 'b'], ['c', 'd']], words = ['abcb']
        Output: []

    Aim for
    -------
    Roughly O(cells * 4 * 3^(L-1)) worst case, but pruning makes it fast in practice

    Hint
    ----
    Searching the board once per word is slow. Put ALL the words into a trie,
    then explore the board once with DFS, following the trie as you go. Stop
    early when the current path is not a prefix of any word.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
