import pytest
from targets import Calculator

def test_calculator_add_positive():
    calculator = Calculator()
    result = calculator.add(5, 5)
    assert result == 10, f"Expected 10, but got {result}"

def test_calculator_add_negative():
    calculator = Calculator()
    result = calculator.add(-5, -5)
    assert result == -10, f"Expected -10, but got {result}"

def test_calculator_add_mixed():
    calculator = Calculator()
    result = calculator.add(-5, 5)
    assert result == 0, f"Expected 0, but got {result}"

def test_calculator_add_edge_case():
    calculator = Calculator()
    result = calculator.add(5, 0)
    assert result == 5, f"Expected 5, but got {result}"

def test_calculator_add_large_numbers():
    calculator = Calculator()
    result = calculator.add(1000000, 1000000)
    assert result == 2000000, f"Expected 2000000, but got {result}"

def test_calculator_subtract_positive():
    calculator = Calculator()
    result = calculator.subtract(10, 5)
    assert result == 5, f"Expected 5, but got {result}"

def test_calculator_subtract_negative():
    calculator = Calculator()
    result = calculator.subtract(-5, -10)
    assert result == 5, f"Expected 5, but got {result}"

def test_calculator_multiply():
    calculator = Calculator()
    result = calculator.multiply(5, 5)
    assert result == 25, f"Expected 25, but got {result}"

def test_calculator_multiply_negative():
    calculator = Calculator()
    result = calculator.multiply(-5, 5)
    assert result == -25, f"Expected -25, but got {result}"

def test_calculator_divide_positive():
    calculator = Calculator()
    result = calculator.divide(10, 2)
    assert result == 5, f"Expected 5, but got {result}"

def test_calculator_divide_negative():
    calculator = Calculator()
    result = calculator.divide(-10, 2)
    assert result == -5, f"Expected -5, but got {result}"

def test_calculator_divide_zero():
    calculator = Calculator()
    result = calculator.divide(10, 0)
    assert result == "Division by zero error", f"Expected 'Division by zero error', but got {result}"

def test_calculator_divide_zero_negative():
    calculator = Calculator()
    result = calculator.divide(-10, 0)
    assert result == "Division by zero error", f"Expected 'Division by zero error', but got {result}"