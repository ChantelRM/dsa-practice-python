from typing import Any, Dict, List, Optional, Set, Tuple



def group_anagrams(words: List[str]) -> List[List[str]]:
    """
    Group Anagrams  [Medium]

    The problem
    -----------
    Two words are anagrams if they use exactly the same letters, like 'listen'
    and 'silent'.

    Put the words into groups so that every group contains words that are
    anagrams of each other.

    Parameters
    ----------
    words (List[str]): the words to group.

    Returns
    -------
    List[List[str]]: the groups. The order of groups, and of words inside
    groups, does not matter.

    Examples
    --------
    Example 1
        Input:  words = ['eat', 'tea', 'tan', 'ate', 'nat', 'bat']
        Output: [['bat'], ['nat', 'tan'], ['ate', 'eat', 'tea']]
    Example 2
        Input:  words = ['']
        Output: [['']]

    Aim for
    -------
    O(n * k log k) time where k is the longest word

    Hint
    ----
    Find something that is the SAME for all anagrams, for example the word's
    letters in sorted order. Use it as a dictionary key.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
