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


def songs_after(name, songs, *arguments):
    get_function(name)(songs, *arguments)
    return songs


@pytest.mark.it("add_first should add the song at the beginning of the same list")
def test_add_first():
    assert songs_after("add_first", ["A", "B"], "Z") == ["Z", "A", "B"], "The list should be ['Z', 'A', 'B']"
    assert songs_after("add_first", [], "Z") == ["Z"], "It should also work with an empty list"


@pytest.mark.it("remove_song should remove the song from the same list")
def test_remove_song():
    assert songs_after("remove_song", ["A", "B", "C"], "B") == ["A", "C"], "The list should be ['A', 'C']"


@pytest.mark.it("remove_song should change nothing when the song is not in the list")
def test_remove_missing_song():
    try:
        songs = songs_after("remove_song", ["A", "B"], "Z")
    except ValueError:
        pytest.fail("remove_song stops with an error when the song is not in the list. Check it first")
    assert songs == ["A", "B"], "The list should not change"


@pytest.mark.it("take_last should remove the last song and return it")
def test_take_last():
    songs = ["A", "B", "C"]
    result = get_function("take_last")(songs)
    assert result == "C", f"It should return 'C', but it returned {result!r}"
    assert songs == ["A", "B"], f"The list should be ['A', 'B'], but it is {songs}"
