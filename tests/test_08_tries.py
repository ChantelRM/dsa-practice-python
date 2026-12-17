"""Tests for this course. Run:  pytest tests/test_08_tries.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    ((['flower', 'flow', 'flight'],), 'fl'),
    ((['dog', 'racecar', 'car'],), ''),
    ((['a'],), 'a'),
    (([],), ''),
    ((['interview', 'internet', 'internal'],), 'inter'),
    ((['abc', 'abc'],), 'abc'),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_longest_common_prefix(args, expected):
    func = load('step_2_data_structures_part_2/08_tries/easy_longest_common_prefix.py', 'longest_common_prefix')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    ((), [('insert', ('apple',), None), ('search', ('apple',), True), ('search', ('app',), False), ('starts_with', ('app',), True), ('insert', ('app',), None), ('search', ('app',), True)]),
    ((), [('search', ('a',), False), ('starts_with', ('a',), False), ('insert', ('cat',), None), ('starts_with', ('ca',), True), ('starts_with', ('cb',), False), ('search', ('cats',), False)]),
]

@pytest.mark.parametrize("ctor_args, ops", CASES_MEDIUM)
def test_medium_implement_a_trie(ctor_args, ops):
    obj = load('step_2_data_structures_part_2/08_tries/medium_implement_a_trie.py', 'Trie')(*ctor_args)
    for method, args, expected in ops:
        result = getattr(obj, method)(*args)
        if expected is not ...:
            assert result == expected, (
                f"{method}{args} returned {result!r}, expected {expected!r}")


CASES_HARD = [
    (([['o', 'a', 'a', 'n'], ['e', 't', 'a', 'e'], ['i', 'h', 'k', 'r'], ['i', 'f', 'l', 'v']], ['oath', 'pea', 'eat', 'rain']), ['eat', 'oath']),
    (([['a', 'b'], ['c', 'd']], ['abcb']), []),
    (([['a']], ['a']), ['a']),
    (([['a', 'b'], ['c', 'd']], ['ab', 'cb', 'ba', 'dc']), ['ab', 'ba', 'dc']),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_word_search_ii(args, expected):
    func = load('step_2_data_structures_part_2/08_tries/hard_word_search_ii.py', 'find_words')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, 'sorted')
