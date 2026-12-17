from typing import Any, Dict, List, Optional, Set, Tuple



def ladder_length(begin_word: str, end_word: str, word_list: List[str]) -> int:
    """
    Word Ladder  [Hard]

    The problem
    -----------
    You want to change `begin_word` into `end_word`. Each step you may change
    exactly ONE letter, and the new word must be in `word_list`.

    What is the length of the SHORTEST sequence of words from begin_word to
    end_word? Count both words. (begin_word does not have to be in the list.)

    Parameters
    ----------
    begin_word (str): the start word.
    end_word (str): the target word.
    word_list (List[str]): the allowed words. All words have the same length.

    Returns
    -------
    int: the number of words in the shortest sequence, or 0 if it is impossible.

    Examples
    --------
    Example 1
        Input:  begin_word = 'hit', end_word = 'cog', word_list = ['hot', 'dot', 'dog', 'lot', 'log', 'cog']
        Output: 5
    Example 2
        Input:  begin_word = 'hit', end_word = 'cog', word_list = ['hot', 'dot', 'dog', 'lot', 'log']
        Output: 0

    Aim for
    -------
    O(N * L * 26) time, N words of length L

    Hint
    ----
    Think of every word as a node, and connect words that differ by one letter.
    'Shortest' means breadth-first search. You do not need to build the whole
    graph first: generate neighbours on the fly.
    """
    # TODO: write your solution here, then run the tests.
    raise NotImplementedError
