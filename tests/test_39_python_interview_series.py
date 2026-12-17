"""Tests for this course. Run:  pytest tests/test_39_python_interview_series.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([1, [2, [3, [4]]], 5],), [1, 2, 3, 4, 5]),
    (([],), []),
    (([[], [[]]],), []),
    ((['a', ['b']],), ['a', 'b']),
    (([[1, 2], [3, [4, 5]]],), [1, 2, 3, 4, 5]),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_flatten_a_nested_list(args, expected):
    func = load('step_6_interview_practice/39_python_interview_series/easy_flatten_a_nested_list.py', 'flatten')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (('the cat and the hat and the bat', 2), ['the', 'and']),
    (('a b b c c c', 3), ['c', 'b', 'a']),
    (('', 2), []),
    (('x y', 5), ['x', 'y']),
    (('Dog dog DOG cat', 1), ['dog']),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_most_common_words(args, expected):
    func = load('step_6_interview_practice/39_python_interview_series/medium_most_common_words.py', 'top_words')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([1, 1, 2],), [[1, 1, 2], [1, 2, 1], [2, 1, 1]]),
    (([1, 2, 3],), [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]),
    (([1],), [[1]]),
    (([],), [[]]),
    (([2, 2],), [[2, 2]]),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_unique_permutations(args, expected):
    func = load('step_6_interview_practice/39_python_interview_series/hard_unique_permutations.py', 'unique_permutations')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, 'sorted')
