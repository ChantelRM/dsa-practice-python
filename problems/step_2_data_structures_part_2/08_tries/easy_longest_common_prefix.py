from typing import Any, Dict, List, Optional, Set, Tuple



def longest_common_prefix(words: List[str]) -> str:
    """
    Longest Common Prefix  [Easy]

    The problem
    -----------
    Find the longest beginning (prefix) that ALL the words share. For 'flower',
    'flow' and 'flight' it is 'fl'.

    Parameters
    ----------
    words (List[str]): the words (lowercase letters).

    Returns
    -------
    str: the longest common prefix, or an empty string if there is none or the
    list is empty.

    Examples
    --------
    Example 1
        Input:  words = ['flower', 'flow', 'flight']
        Output: 'fl'
    Example 2
        Input:  words = ['dog', 'racecar', 'car']
        Output: ''

    Aim for
    -------
    O(total letters) time

    Hint
    ----
    You can do this without a trie, but try one! Put every word in a trie, then
    walk down from the root while there is only ONE child and no word ends.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
