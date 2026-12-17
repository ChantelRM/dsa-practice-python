"""Tests for this course. Run:  pytest tests/test_01_stack.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (('()[]{}',), True),
    (('(]',), False),
    (('([{}])',), True),
    (('(((',), False),
    (('',), True),
    ((']',), False),
    (('([)]',), False),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_balanced_brackets(args, expected):
    func = load('step_1_data_structures_part_1/01_stack/easy_balanced_brackets.py', 'is_balanced')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([73, 74, 75, 71, 69, 72, 76, 73],), [1, 1, 4, 2, 1, 1, 0, 0]),
    (([30, 40, 50, 60],), [1, 1, 1, 0]),
    (([30, 20, 10],), [0, 0, 0]),
    (([],), []),
    (([50],), [0]),
    (([55, 55, 56],), [2, 1, 0]),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_daily_temperatures(args, expected):
    func = load('step_1_data_structures_part_1/01_stack/medium_daily_temperatures.py', 'days_until_warmer')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([2, 1, 5, 6, 2, 3],), 10),
    (([2, 4],), 4),
    (([1, 1, 1, 1],), 4),
    (([5],), 5),
    (([],), 0),
    (([6, 2, 5, 4, 5, 1, 6],), 12),
    (([0, 0],), 0),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_largest_rectangle_in_histogram(args, expected):
    func = load('step_1_data_structures_part_1/01_stack/hard_largest_rectangle_in_histogram.py', 'largest_rectangle')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
