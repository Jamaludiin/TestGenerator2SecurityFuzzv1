import pytest
from targets import Calculator

def test_add_positive():
    calculator = Calculator()
    result = calculator.add(5, 7)
    assert result == 12

def test_add_edge_cases():
    calculator = Calculator()
    result1 = calculator.add(0, 0)
    result2 = calculator.add(-5, 5)
    assert result1 == 0
    assert result2 == 0

def test_add_boundary_cases():
    calculator = Calculator()
    result1 = calculator.add(1000000, 1)
    result2 = calculator.add(-1000000, -1)
    assert result1 == 1000001
    assert result2 == -1000001

def test_subtract_positive():
    calculator = Calculator()
    result = calculator.subtract(5, 2)
    assert result == 3

def test_subtract_edge_cases():
    calculator = Calculator()
    result1 = calculator.subtract(0, 0)
    result2 = calculator.subtract(-5, 5)
    assert result1 == 0
    assert result2 == 0

def test_subtract_boundary_cases():
    calculator = Calculator()
    result1 = calculator.subtract(1000000, 1)
    result2 = calculator.subtract(-1000000, -1)
    assert result1 == 999999
    assert result2 == -999999

def test_multiply_positive():
    calculator = Calculator()
    result = calculator.multiply(5, 7)
    assert result == 35

def test_multiply_edge_cases():
    calculator = Calculator()
    result1 = calculator.multiply(0, 0)
    result2 = calculator.multiply(5, 0)
    assert result1 == 0
    assert result2 == 0

def test_multiply_boundary_cases():
    calculator = Calculator()
    result1 = calculator.multiply(1000000, 1)
    result2 = calculator.multiply(-1000000, -1)
    assert result1 == 1000000
    assert result2 == 1000000

def test_divide_positive():
    calculator = Calculator()
    result = calculator.divide(5, 2)
    assert result == 2.5

def test_divide_error_handling():
    calculator = Calculator()
    result = calculator.divide(5, 0)
    assert result == "Division by zero error"

def test_divide_edge_cases():
    calculator = Calculator()
    result1 = calculator.divide(0, 0)
    result2 = calculator.divide(5, 5)
    assert result1 == "Division by zero error"
    assert result2 == 1

def test_divide_boundary_cases():
    calculator = Calculator()
    result1 = calculator.divide(1000000, 1)
    result2 = calculator.divide(-1000000, -1)
    assert result1 == 1000000
    assert result2 == -1000000