from targets.Calculator import *
import pytest
from targets.Calculator import Calculator

def test_calculator_divide_by_zero():
    calculator = Calculator()
    result = calculator.divide(10, 0)
    assert result == "Division by zero error"

def test_calculator_divide_by_zero_with_complex_numbers():
    calculator = Calculator()
    from cmath import inf
    result = calculator.divide(complex(inf), 0)
    assert result == "Division by zero error"

def test_calculator_divide_real_number_by_non_zero_imaginary_number():
    calculator = Calculator()
    result = calculator.divide(10, 1j)
    assert result == "Division by zero error"

def test_calculator_divide_real_number_by_negative_non_zero_imaginary_number():
    calculator = Calculator()
    result = calculator.divide(10, -1j)
    assert result == "Division by zero error"

def test_calculator_divide_real_number_by_non_zero_imaginary_number_with_high_precision():
    calculator = Calculator()
    result = calculator.divide(10, 1j * 1e100)
    assert result == "Division by zero error"

def test_calculator_divide_real_number_by_zero():
    calculator = Calculator()
    result = calculator.divide(10, 0)
    assert result == "Division by zero error"

def test_calculator_divide_zero_by_non_zero_real_number():
    calculator = Calculator()
    result = calculator.divide(0, 10)
    assert result == "Division by zero error"

def test_calculator_divide_zero_by_zero():
    calculator = Calculator()
    result = calculator.divide(0, 0)
    assert result == "Division by zero error"

def test_calculator_divide_with_high_precision():
    calculator = Calculator()
    result = calculator.divide(10, 0.0000000000000000000000000000001)
    assert result == "Division by zero error"

def test_calculator_divide_with_large_numbers():
    calculator = Calculator()
    result = calculator.divide(1000000000000000000000000000000, 0)
    assert result == "Division by zero error"

def test_calculator_divide_with_negative_numbers():
    calculator = Calculator()
    result = calculator.divide(-10, 0)
    assert result == "Division by zero error"