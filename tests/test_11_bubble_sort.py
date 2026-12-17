"""Tests for this course. Run:  pytest tests/test_11_bubble_sort.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    (([5, 2, 9, 1, 5, 6],), [1, 2, 5, 5, 6, 9]),
    (([],), []),
    (([1],), [1]),
    (([3, 2, 1],), [1, 2, 3]),
    (([-1, -5, 0],), [-5, -1, 0]),
    (([4, 4, 4],), [4, 4, 4]),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_bubble_sort(args, expected):
    func = load('step_3_sorting_algorithms/11_bubble_sort/easy_bubble_sort.py', 'bubble_sort')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([3, 2, 1],), 3),
    (([1, 2, 3],), 0),
    (([2, 1, 3, 5, 4],), 2),
    (([],), 0),
    (([5, 4, 3, 2, 1],), 10),
    (([2, 2, 1],), 2),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_count_the_swaps(args, expected):
    func = load('step_3_sorting_algorithms/11_bubble_sort/medium_count_the_swaps.py', 'bubble_sort_swaps')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([5, 1, 4, 2, 8], 1), [1, 4, 2, 5, 8]),
    (([5, 1, 4, 2, 8], 2), [1, 2, 4, 5, 8]),
    (([5, 1, 4, 2, 8], 10), [1, 2, 4, 5, 8]),
    (([5, 1, 4, 2, 8], 0), [5, 1, 4, 2, 8]),
    (([], 3), []),
    (([3, 2, 1], 1), [2, 1, 3]),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_bubble_sort_first_k_passes(args, expected):
    func = load('step_3_sorting_algorithms/11_bubble_sort/hard_bubble_sort_first_k_passes.py', 'bubble_sort_k_passes')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
