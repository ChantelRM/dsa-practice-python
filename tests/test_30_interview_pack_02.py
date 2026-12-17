"""Tests for this course. Run:  pytest tests/test_30_interview_pack_02.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([7, 1, 5, 3, 6, 4],), 5),
    (([7, 6, 4, 3, 1],), 0),
    (([],), 0),
    (([2, 4, 1],), 2),
    (([1, 2],), 1),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_best_time_to_buy_and_sell_stock(args, expected):
    func = load('step_6_interview_practice/30_interview_pack_02/easy_best_time_to_buy_and_sell_stock.py', 'max_profit')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([1, 2, 3, 4],), [24, 12, 8, 6]),
    (([-1, 1, 0, -3, 3],), [0, 0, 9, 0, 0]),
    (([2, 3],), [3, 2]),
    (([5],), [1]),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_product_of_array_except_self(args, expected):
    func = load('step_6_interview_practice/30_interview_pack_02/medium_product_of_array_except_self.py', 'product_except_self')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (('ADOBECODEBANC', 'ABC'), 'BANC'),
    (('a', 'a'), 'a'),
    (('a', 'aa'), ''),
    (('ab', 'b'), 'b'),
    (('abc', 'ac'), 'abc'),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_minimum_window_substring(args, expected):
    func = load('step_6_interview_practice/30_interview_pack_02/hard_minimum_window_substring.py', 'min_window')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
