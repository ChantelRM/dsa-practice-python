"""Tests for this course. Run:  pytest tests/test_06_doubly_linked_list.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([1, 2, 3],), [3, 2, 1]),
    (([],), []),
    (([7],), [7]),
    (([1, 2],), [2, 1]),
    (([1, 2, 3, 4, 5],), [5, 4, 3, 2, 1]),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_reverse_a_doubly_linked_list(args, expected):
    func = load('step_2_data_structures_part_2/06_doubly_linked_list/easy_reverse_a_doubly_linked_list.py', 'reverse_doubly')
    result = func(*convert_args(args, ('dll',)))
    check(convert_out(result, 'dll'), expected, None)


CASES_MEDIUM = [
    (('leetcode.com',), [('visit', ('google.com',), None), ('visit', ('facebook.com',), None), ('visit', ('youtube.com',), None), ('back', (1,), 'facebook.com'), ('back', (1,), 'google.com'), ('forward', (1,), 'facebook.com'), ('visit', ('linkedin.com',), None), ('forward', (2,), 'linkedin.com'), ('back', (2,), 'google.com'), ('back', (7,), 'leetcode.com')]),
    (('a',), [('back', (5,), 'a'), ('forward', (3,), 'a'), ('visit', ('b',), None), ('back', (1,), 'a'), ('forward', (1,), 'b')]),
]

@pytest.mark.parametrize("ctor_args, ops", CASES_MEDIUM)
def test_medium_browser_history(ctor_args, ops):
    obj = load('step_2_data_structures_part_2/06_doubly_linked_list/medium_browser_history.py', 'BrowserHistory')(*ctor_args)
    for method, args, expected in ops:
        result = getattr(obj, method)(*args)
        if expected is not ...:
            assert result == expected, (
                f"{method}{args} returned {result!r}, expected {expected!r}")


CASES_HARD = [
    ((2,), [('put', (1, 1), None), ('put', (2, 2), None), ('get', (1,), 1), ('put', (3, 3), None), ('get', (2,), -1), ('put', (4, 4), None), ('get', (1,), -1), ('get', (3,), 3), ('get', (4,), 4)]),
    ((1,), [('put', (2, 1), None), ('get', (2,), 1), ('put', (3, 2), None), ('get', (2,), -1), ('get', (3,), 2)]),
    ((2,), [('put', (2, 1), None), ('put', (1, 1), None), ('put', (2, 3), None), ('put', (4, 1), None), ('get', (1,), -1), ('get', (2,), 3)]),
]

@pytest.mark.parametrize("ctor_args, ops", CASES_HARD)
def test_hard_lru_cache(ctor_args, ops):
    obj = load('step_2_data_structures_part_2/06_doubly_linked_list/hard_lru_cache.py', 'LRUCache')(*ctor_args)
    for method, args, expected in ops:
        result = getattr(obj, method)(*args)
        if expected is not ...:
            assert result == expected, (
                f"{method}{args} returned {result!r}, expected {expected!r}")
