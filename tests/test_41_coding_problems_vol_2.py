"""Tests for this course. Run:  pytest tests/test_41_coding_problems_vol_2.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([2, 7, 11, 15], 9), [1, 2]),
    (([2, 3, 4], 6), [1, 3]),
    (([-1, 0], -1), [1, 2]),
    (([1, 2, 3, 4, 4, 9, 56, 90], 8), [4, 5]),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_two_sum_ii_sorted_input(args, expected):
    func = load('step_6_interview_practice/41_coding_problems_vol_2/easy_two_sum_ii_sorted_input.py', 'two_sum_sorted')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([1, 2, 3, 4, 5, 6, 7], 3), [5, 6, 7, 1, 2, 3, 4]),
    (([-1, -100, 3, 99], 2), [3, 99, -1, -100]),
    (([1], 5), [1]),
    (([], 3), []),
    (([1, 2], 0), [1, 2]),
    (([1, 2, 3], 4), [3, 1, 2]),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_rotate_list_to_the_right(args, expected):
    func = load('step_6_interview_practice/41_coding_problems_vol_2/medium_rotate_list_to_the_right.py', 'rotate_list')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (('aacecaaa',), 'aaacecaaa'),
    (('abcd',), 'dcbabcd'),
    (('',), ''),
    (('a',), 'a'),
    (('ab',), 'bab'),
    (('racecar',), 'racecar'),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_shortest_palindrome(args, expected):
    func = load('step_6_interview_practice/41_coding_problems_vol_2/hard_shortest_palindrome.py', 'shortest_palindrome')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
