import pytest
from calculator import add, subtract, multiply, divide


def test_add():
    assert add(10, 5) == 15
    assert add(-2, 2) == 0


def test_subtract():
    assert subtract(10, 5) == 5
    assert subtract(5, 10) == -5


def test_multiply():
    assert multiply(10, 5) == 50
    assert multiply(3, 0) == 0


def test_divide():
    assert divide(10, 5) == 2.0
    assert divide(9, 3) == 3.0


def test_divide_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)
