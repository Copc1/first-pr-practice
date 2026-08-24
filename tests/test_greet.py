import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from greet import greet


def test_greet_with_name():
    assert greet("Ada") == "Hello, Ada!"


def test_greet_without_name():
    assert greet("") == "Hello, stranger!"


def test_greet_with_full_name():
    assert greet("Ada Lovelace") == "Hello, Ada Lovelace!"
