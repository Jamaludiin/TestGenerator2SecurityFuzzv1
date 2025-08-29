import pytest
from targets.Calculator import Calculator

def test_add_positive_numbers():
    calc = Calculator()
    result = calc.add(5, 3)
    assert result == 8

def test_add_negative_numbers():
    calc = Calculator()
    result = calc.add(-5, -3)
    assert result == -8

def test_add_mixed_numbers():
    calc = Calculator()
    result = calc.add(10, -3)
    assert result == 7

def test_add_zero():
    calc = Calculator()
    result = calc.add(5, 0)
    assert result == 5

def test_subtract_positive_numbers():
    calc = Calculator()
    result = calc.subtract(10, 3)
    assert result == 7

def test_subtract_negative_numbers():
    calc = Calculator()
    result = calc.subtract(5, -3)
    assert result == 8

def test_multiply_positive_numbers():
    calc = Calculator()
    result = calc.multiply(4, 5)
    assert result == 20

def test_multiply_by_zero():
    calc = Calculator()
    result = calc.multiply(10, 0)
    assert result == 0

def test_divide_positive_numbers():
    calc = Calculator()
    result = calc.divide(10, 2)
    assert result == 5.0

def test_divide_negative_numbers():
    calc = Calculator()
    result = calc.divide(-10, -2)
    assert result == 5.0
