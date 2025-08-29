from targets.Calculator import *
from targets.Calculator import Calculator
import pytest

def test_add_edge_cases():
    calculator = Calculator()
    assert calculator.add(1, 1) == 2
    assert calculator.add(-1, 1) == 0
    assert calculator.add(-1, -1) == -2
    assert calculator.add(-2147483648, 1) == -2147483647
    assert calculator.add(2147483647, 1) == 2147483648
    assert calculator.add(0, 0) == 0
    assert calculator.add(-2147483648, -2147483648) == -4294967296

def test_subtract_edge_cases():
    calculator = Calculator()
    assert calculator.subtract(1, 1) == 0
    assert calculator.subtract(-1, 1) == -2
    assert calculator.subtract(-1, -1) == 0
    assert calculator.subtract(-2147483648, 1) == -2147483647
    assert calculator.subtract(2147483647, 1) == 2147483646
    assert calculator.subtract(0, 0) == 0
    assert calculator.subtract(-2147483648, -2147483648) == 0

def test_multiply_edge_cases():
    calculator = Calculator()
    assert calculator.multiply(1, 1) == 1
    assert calculator.multiply(-1, 1) == -1
    assert calculator.multiply(-1, -1) == 1
    assert calculator.multiply(-2147483648, 1) == -2147483648
    assert calculator.multiply(2147483647, 1) == 2147483647
    assert calculator.multiply(0, 0) == 0
    assert calculator.multiply(-2147483648, -2147483648) == 4611686018427387904

def test_divide_edge_cases():
    calculator = Calculator()
    assert calculator.divide(1, 1) == 1
    assert calculator.divide(-1, 1) == -1
    assert calculator.divide(-1, -1) == 1
    assert calculator.divide(-2147483648, 1) == -2147483648
    assert calculator.divide(2147483647, 1) == 2147483647
    assert calculator.divide(-2147483648, 0) == "Division by zero error"
    assert calculator.divide(2147483647, 0) == "Division by zero error"
    assert calculator.divide(-2147483648, -1) == 2147483648
    assert calculator.divide(2147483647, -1) == -2147483647

def test_divide_zero():
    calculator = Calculator()
    with pytest.raises(TypeError):
        calculator.divide(1, "a")

def test_divide_invalid_input():
    calculator = Calculator()
    with pytest.raises(TypeError):
        calculator.divide("a", 1)

def test_calculator_invalid_input():
    calculator = Calculator()
    with pytest.raises(TypeError):
        calculator.add("a", 1)
    with pytest.raises(TypeError):
        calculator.subtract("a", 1)
    with pytest.raises(TypeError):
        calculator.multiply("a", 1)
    with pytest.raises(TypeError):
        calculator.divide("a", 1)