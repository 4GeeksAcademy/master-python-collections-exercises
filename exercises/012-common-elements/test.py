import copy
import importlib.util
import os
import sys

import pytest

APP_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def load_app():
    """Load the student's app.py as a fresh module."""
    spec = importlib.util.spec_from_file_location("student_app", APP_PATH)
    module = importlib.util.module_from_spec(spec)
    sys.modules["student_app"] = module
    spec.loader.exec_module(module)
    return module


def get_function(name):
    function = getattr(load_app(), name, None)
    assert callable(function), f"Define a function called {name} in app.py"
    return function


def same(result, expected):
    """Compare two values. Decimal numbers can have a very small difference."""
    if isinstance(expected, float) and isinstance(result, (int, float)):
        return result == pytest.approx(expected)
    if type(result) is not type(expected) and not (isinstance(result, (int, float)) and isinstance(expected, (int, float))):
        return False
    if isinstance(expected, (list, tuple)):
        return len(result) == len(expected) and all(same(a, b) for a, b in zip(result, expected))
    if isinstance(expected, dict):
        return result.keys() == expected.keys() and all(same(result[key], expected[key]) for key in expected)
    return result == expected


def check(name, arguments, expected):
    """Call a function and compare what it returns. The arguments must not change."""
    received = copy.deepcopy(arguments)
    result = get_function(name)(*received)
    call = f"{name}({', '.join(repr(argument) for argument in arguments)})"
    assert result is not None or expected is None, f"{call} returned None. Did you forget the return statement?"
    assert same(result, expected), f"{call} should return {expected!r}, but it returned {result!r}"
    assert received == arguments, f"{call} should not change the values it receives"


@pytest.mark.it("common_elements([5, 1, 3, 3, 8], [3, 8, 9, 5]) should return {3, 5, 8}")
def test_case_1():
    check("common_elements", ([5, 1, 3, 3, 8], [3, 8, 9, 5]), {3, 5, 8})


@pytest.mark.it("common_elements(['b', 'a', 'c'], ['c', 'a', 'a']) should return {'a', 'c'}")
def test_case_2():
    check("common_elements", (['b', 'a', 'c'], ['c', 'a', 'a']), {'a', 'c'})


@pytest.mark.it("common_elements(['python'], ['go']) should return set()")
def test_case_3():
    check("common_elements", (['python'], ['go']), set())


@pytest.mark.it("only_in_first([5, 1, 3, 3, 8], [3, 8, 9, 5]) should return {1}")
def test_case_4():
    check("only_in_first", ([5, 1, 3, 3, 8], [3, 8, 9, 5]), {1})


@pytest.mark.it("only_in_first(['a', 'b'], []) should return {'a', 'b'}")
def test_case_5():
    check("only_in_first", (['a', 'b'], []), {'a', 'b'})


@pytest.mark.it("all_elements([5, 1, 3, 3, 8], [3, 8, 9, 5]) should return {1, 3, 5, 8, 9}")
def test_case_6():
    check("all_elements", ([5, 1, 3, 3, 8], [3, 8, 9, 5]), {1, 3, 5, 8, 9})


@pytest.mark.it("all_elements([], ['a', 'a']) should return {'a'}")
def test_case_7():
    check("all_elements", ([], ['a', 'a']), {'a'})
