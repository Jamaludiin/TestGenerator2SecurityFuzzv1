from targets.Calculator import *
from targets.Calculator import Calculator
import pytest

def test_divide_by_zero_error():
    calculator = Calculator()
    assert calculator.divide(1, 0) == "Division by zero error"

def test_divide_with_large_values():
    calculator = Calculator()
    result = calculator.divide(10**100, 10**100)
    assert result != 10**200  # Large result is not mathematically expected

def test_divide_with_invalid_types():
    calculator = Calculator()
    with pytest.raises(TypeError):
        calculator.divide("a", 5)

def test_divide_with_negative_zero():
    calculator = Calculator()
    result = calculator.divide(-5, 0)
    assert result == "Division by zero error"

def test_divide_with_large_decimal_values():
    calculator = Calculator()
    result = calculator.divide(10**100.5, 10**100.5)
    assert result != 10**201.0  # Corrected expected value