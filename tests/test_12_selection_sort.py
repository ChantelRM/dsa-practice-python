"""Tests for this course. Run:  pytest tests/test_12_selection_sort.py -v"""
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
def test_easy_selection_sort(args, expected):
    func = load('step_3_sorting_algorithms/12_selection_sort/easy_selection_sort.py', 'selection_sort')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([3, 1, 2],), 2),
    (([1, 2, 3],), 0),
    (([5, 4, 3, 2, 1],), 2),
    (([],), 0),
    (([2, 1],), 1),
    (([2, 2, 1],), 1),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_selection_sort_count_the_swaps(args, expected):
    func = load('step_3_sorting_algorithms/12_selection_sort/medium_selection_sort_count_the_swaps.py', 'selection_sort_swaps')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (([(2, 'a'), (1, 'b'), (2, 'c'), (1, 'd')],), [(1, 'b'), (1, 'd'), (2, 'a'), (2, 'c')]),
    (([],), []),
    (([(1, 'x')],), [(1, 'x')]),
    (([(3, 'a'), (2, 'b'), (1, 'c')],), [(1, 'c'), (2, 'b'), (3, 'a')]),
    (([(5, 'p'), (5, 'q'), (5, 'r')],), [(5, 'p'), (5, 'q'), (5, 'r')]),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_stable_selection_sort(args, expected):
    func = load('step_3_sorting_algorithms/12_selection_sort/hard_stable_selection_sort.py', 'stable_selection_sort')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
