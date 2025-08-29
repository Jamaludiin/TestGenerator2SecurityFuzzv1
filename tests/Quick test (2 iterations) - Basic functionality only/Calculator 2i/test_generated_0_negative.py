from targets import Calculator
import pytest

def test_divide_by_zero():
    calculator = Calculator()
    result = calculator.divide(10, 0)
    assert result == "Division by zero error"

def test_subtract_negative_numbers():
    calculator = Calculator()
    result = calculator.subtract(-5, -3)
    assert result == -8  # Subtracting two negative numbers results in a negative number

def test_add_invalid_types():
    calculator = Calculator()
    with pytest.raises(TypeError):
        calculator.add("hello", 5)