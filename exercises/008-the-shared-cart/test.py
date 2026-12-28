import importlib.util
import os

import pytest

APP_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app.py")


def load_app():
    """Load the student's app.py as a fresh module."""
    spec = importlib.util.spec_from_file_location("student_app", APP_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def get_function(name):
    function = getattr(load_app(), name, None)
    assert callable(function), f"Define a function called {name} in app.py"
    return function


@pytest.mark.it("add_gift should return the items with 'gift' at the end")
def test_adds_gift():
    result = get_function("add_gift")(["book", "pen"])
    assert result == ["book", "pen", "gift"], f"Expected ['book', 'pen', 'gift'], but it returned {result!r}"


@pytest.mark.it("add_gift should not change the list it receives")
def test_original_is_the_same():
    cart = ["lamp", "cup"]
    get_function("add_gift")(cart)
    assert cart == ["lamp", "cup"], f"The original cart changed to {cart}. Is it the same list with another name?"


@pytest.mark.it("Calling add_gift twice with the same cart should add only one gift each time")
def test_two_calls():
    add_gift = get_function("add_gift")
    cart = ["book"]
    first = add_gift(cart)
    second = add_gift(cart)
    assert first == ["book", "gift"] and second == ["book", "gift"], f"Expected one gift in each list, but got {first} and {second}"


@pytest.mark.it("add_gift should work with an empty cart and return a new list")
def test_empty_cart():
    cart = []
    result = get_function("add_gift")(cart)
    assert result == ["gift"], f"Expected ['gift'], but it returned {result!r}"
    assert cart == [], "The original cart should still be empty"


@pytest.mark.it("The program should print the original cart without the gift, and then the cart with it")
def test_output(capsys):
    load_app()
    lines = [line.strip() for line in capsys.readouterr().out.splitlines() if line.strip()]
    assert lines == ["['book', 'pen']", "['book', 'pen', 'gift']"], f"The program printed {lines}"
