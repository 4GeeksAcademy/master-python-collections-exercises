import copy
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


ORDERS = [
    {
        "id": 1,
        "customer": "Ana",
        "items": [
            {"name": "Notebook", "category": "office", "price": 4, "quantity": 3},
            {"name": "Apple", "category": "food", "price": 1, "quantity": 6},
        ],
    },
    {"id": 2, "customer": "Luis", "items": [{"name": "Pen", "category": "office", "price": 2, "quantity": 5}]},
]


def check(orders, expected):
    result = get_function("sales_by_category")(orders)
    assert isinstance(result, dict), f"sales_by_category should return a dictionary, but it returned {result!r}"
    assert result == pytest.approx(expected), f"Expected {expected}, but it returned {result}"


@pytest.mark.it("sales_by_category should add up the sales of each category in all the orders")
def test_example():
    check(copy.deepcopy(ORDERS), {"office": 22, "food": 6})


@pytest.mark.it("It should add up two items of the same category in one order")
def test_same_order():
    items = [
        {"name": "Lamp", "category": "home", "price": 10.5, "quantity": 2},
        {"name": "Rug", "category": "home", "price": 30, "quantity": 1},
    ]
    check([{"id": 7, "customer": "Eva", "items": items}], {"home": 51})


@pytest.mark.it("It should work with an order without items and with no orders")
def test_empty():
    check([{"id": 8, "customer": "Tom", "items": []}] + copy.deepcopy(ORDERS), {"office": 22, "food": 6})
    check([], {})


@pytest.mark.it("Calling the function twice should give the same result")
def test_two_calls():
    sales_by_category = get_function("sales_by_category")
    sales_by_category(copy.deepcopy(ORDERS))
    result = sales_by_category(copy.deepcopy(ORDERS))
    assert result == {"office": 22, "food": 6}, f"The second call returned {result}"


@pytest.mark.it("It should not change the orders")
def test_orders_do_not_change():
    orders = copy.deepcopy(ORDERS)
    get_function("sales_by_category")(orders)
    assert orders == ORDERS, "The list of orders changed"
