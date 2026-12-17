from typing import Any, Dict, List, Optional, Set, Tuple



def alien_order(words: List[str]) -> str:
    """
    Alien Dictionary  [Hard]

    The problem
    -----------
    Aliens use the same letters as us but in a different alphabet order. You are
    given a list of words that is SORTED according to the alien alphabet. Work
    out the order of the letters.

    Compare each pair of neighbouring words: the first place where they differ
    tells you one rule (this letter comes before that letter). Then do a
    topological sort of the rules.

    To make the answer the same for everyone, when several letters could come
    next, pick the one that comes first in the normal alphabet.

    Parameters
    ----------
    words (List[str]): words sorted by the alien alphabet.

    Returns
    -------
    str: all the letters that appear in the words, in alien order. Return "" if
    the input is contradictory (a cycle, or a longer word coming before its own
    prefix like 'abc' before 'ab').

    Examples
    --------
    Example 1
        Input:  words = ['wrt', 'wrf', 'er', 'ett', 'rftt']
        Output: 'wertf'
    Example 2
        Input:  words = ['z', 'x']
        Output: 'zx'

    Aim for
    -------
    O(total letters + rules) time

    Hint
    ----
    Step 1: collect every letter. Step 2: for each pair of neighbouring words,
    find the first differing position: that gives one rule 'x before y'. Step 3:
    topological sort. Watch out for the 'prefix' trap.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
