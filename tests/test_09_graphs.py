"""Tests for this course. Run:  pytest tests/test_09_graphs.py -v"""
import pytest
from tests.helpers import load, convert_args, convert_out, check

CASES_EASY = [
    ((3, [[0, 1], [1, 2], [2, 0]], 0, 2), True),
    ((6, [[0, 1], [0, 2], [3, 5], [5, 4], [4, 3]], 0, 5), False),
    ((1, [], 0, 0), True),
    ((4, [[0, 1], [2, 3]], 0, 3), False),
]

@pytest.mark.parametrize("args, expected", CASES_EASY)
def test_easy_does_a_path_exist(args, expected):
    func = load('step_2_data_structures_part_2/09_graphs/easy_does_a_path_exist.py', 'valid_path')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_MEDIUM = [
    (([[1, 1, 0, 0, 0], [1, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 1]],), 3),
    (([],), 0),
    (([[0]],), 0),
    (([[1, 0, 1], [0, 1, 0], [1, 0, 1]],), 5),
    (([[1]],), 1),
]

@pytest.mark.parametrize("args, expected", CASES_MEDIUM)
def test_medium_number_of_islands(args, expected):
    func = load('step_2_data_structures_part_2/09_graphs/medium_number_of_islands.py', 'num_islands')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)


CASES_HARD = [
    (('hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log', 'cog']), 5),
    (('hit', 'cog', ['hot', 'dot', 'dog', 'lot', 'log']), 0),
    (('a', 'c', ['a', 'b', 'c']), 2),
    (('hit', 'hot', ['hot']), 2),
]

@pytest.mark.parametrize("args, expected", CASES_HARD)
def test_hard_word_ladder(args, expected):
    func = load('step_2_data_structures_part_2/09_graphs/hard_word_ladder.py', 'ladder_length')
    result = func(*convert_args(args, None))
    check(convert_out(result, None), expected, None)
