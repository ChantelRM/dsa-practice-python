"""Shared test helpers. You do not need to edit this file."""

import importlib.util
import os
from pathlib import Path

import pytest

from common.structures import (
    ll_to_list, list_to_ll, dll_to_list, list_to_dll, list_to_tree, tree_to_list,
)

ROOT = Path(__file__).resolve().parent.parent

CONV_IN = {
    "ll": list_to_ll,
    "dll": list_to_dll,
    "tree": list_to_tree,
    "lls": lambda lists: [list_to_ll(x) for x in lists],
}
CONV_OUT = {"ll": ll_to_list, "dll": dll_to_list, "tree": tree_to_list}


def load(rel_path, name):
    """Load `name` from problems/<rel_path> (or solutions/<rel_path> if DSA_SOLUTIONS=1)."""
    folder = "solutions" if os.environ.get("DSA_SOLUTIONS") else "problems"
    path = ROOT / folder / rel_path
    spec = importlib.util.spec_from_file_location(f"dsa_{folder}_{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return getattr(module, name)


def convert_args(args, conv_in):
    if not conv_in:
        return list(args)
    out = []
    for value, conv in zip(args, conv_in):
        out.append(CONV_IN[conv](value) if conv else value)
    return out


def convert_out(value, conv_out):
    return CONV_OUT[conv_out](value) if conv_out else value


def check(actual, expected, cmp=None):
    if cmp == "sorted":
        assert sorted(actual) == sorted(expected)
    elif cmp == "sorted2":
        norm = lambda groups: sorted(sorted(g) for g in groups)
        assert norm(actual) == norm(expected)
    elif cmp == "float":
        assert actual == pytest.approx(expected)
    else:
        assert actual == expected, f"got {actual!r}, expected {expected!r}"
