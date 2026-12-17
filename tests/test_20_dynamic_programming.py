"""Tests for this course. Run:  pytest tests/test_20_dynamic_programming.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    ((1,), 1),
    ((2,), 2),
    ((3,), 3),
    ((5,), 8),
    ((10,), 89),
    ((40,), 165580141),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_climbing_stairs(args, expected):
    func = load('step_4_recursion_dp_bits/20_dynamic_programming/easy_climbing_stairs.py', 'climb_stairs')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([1, 2, 5], 11), 3),
    (([2], 3), -1),
    (([1], 0), 0),
    (([186, 419, 83, 408], 6249), 20),
    (([2, 5, 10, 1], 27), 4),
    (([5, 10], 3), -1),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_coin_change(args, expected):
    func = load('step_4_recursion_dp_bits/20_dynamic_programming/medium_coin_change.py', 'coin_change')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (('horse', 'ros'), 3),
    (('intention', 'execution'), 5),
    (('', 'abc'), 3),
    (('same', 'same'), 0),
    (('a', 'b'), 1),
    (('abc', ''), 3),
    (('kitten', 'sitting'), 3),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_edit_distance(args, expected):
    func = load('step_4_recursion_dp_bits/20_dynamic_programming/hard_edit_distance.py', 'edit_distance')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
