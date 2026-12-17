"""Tests for this course. Run:  pytest tests/test_19_recursion.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    ((0,), 0),
    ((1,), 1),
    ((2,), 1),
    ((10,), 55),
    ((20,), 6765),
    ((40,), 102334155),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_fibonacci_number(args, expected):
    func = load('step_4_recursion_dp_bits/19_recursion/easy_fibonacci_number.py', 'fibonacci')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    ((1,), ['()']),
    ((2,), ['(())', '()()']),
    ((3,), ['((()))', '(()())', '(())()', '()(())', '()()()']),
    ((0,), ['']),
    ((4,), ['(((())))', '((()()))', '((())())', '((()))()', '(()(()))', '(()()())', '(()())()', '(())(())', '(())()()', '()((()))', '()(()())', '()(())()', '()()(())', '()()()()']),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_generate_parentheses(args, expected):
    func = load('step_4_recursion_dp_bits/19_recursion/medium_generate_parentheses.py', 'generate_parentheses')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, 'sorted')


CASES_HARD = [
    ((1,), 1),
    ((2,), 0),
    ((3,), 0),
    ((4,), 2),
    ((5,), 10),
    ((6,), 4),
    ((8,), 92),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_n_queens_count_the_solutions(args, expected):
    func = load('step_4_recursion_dp_bits/19_recursion/hard_n_queens_count_the_solutions.py', 'count_n_queens')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
