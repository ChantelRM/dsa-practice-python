from typing import Any, Dict, List, Optional, Set, Tuple



def top_words(text: str, n: int) -> List[str]:
    """
    Most Common Words  [Medium]

    The problem
    -----------
    Count how often each word appears in the text. Ignore upper/lower case
    ("The" and "the" are the same word). Words are separated by whitespace.

    Return the n most frequent words. If two words have the same count, put the
    one that comes first in the alphabet first.

    Parameters
    ----------
    text (str): the text.
    n (int): how many words to return.

    Returns
    -------
    List[str]: up to n words, most frequent first.

    Examples
    --------
    Example 1
        Input:  text = 'the cat and the hat and the bat', n = 2
        Output: ['the', 'and']
    Example 2
        Input:  text = 'a b b c c c', n = 3
        Output: ['c', 'b', 'a']

    Aim for
    -------
    O(n log n) time

    Hint
    ----
    collections.Counter counts things for you. To sort by two things at once,
    make the sort key a tuple: (-count, word).
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
