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


@pytest.mark.it("get_price({'apple': 2, 'bread': 3}, 'bread') should return 3")
def test_case_1():
    check("get_price", ({'apple': 2, 'bread': 3}, 'bread'), 3)


@pytest.mark.it("get_price({'apple': 2, 'bread': 3}, 'melon') should return 0")
def test_case_2():
    check("get_price", ({'apple': 2, 'bread': 3}, 'melon'), 0)


@pytest.mark.it("basket_total({'apple': 2, 'bread': 3}, ['apple', 'apple', 'melon', 'bread']) should return 7")
def test_case_3():
    check("basket_total", ({'apple': 2, 'bread': 3}, ['apple', 'apple', 'melon', 'bread']), 7)


@pytest.mark.it("basket_total({'apple': 2}, []) should return 0")
def test_case_4():
    check("basket_total", ({'apple': 2}, []), 0)


@pytest.mark.it("basket_total({}, ['apple']) should return 0")
def test_case_5():
    check("basket_total", ({}, ['apple']), 0)
