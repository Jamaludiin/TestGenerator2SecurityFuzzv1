import pytest
from targets.Calculator import Calculator

def test_divide_by_zero():
    calc = Calculator()
    result = calc.divide(10, 0)
    assert result == "Division by zero error"

def test_divide_zero_by_zero():
    calc = Calculator()
    result = calc.divide(0, 0)
    assert result == "Division by zero error"

def test_add_with_invalid_inputs():
    calc = Calculator()
    with pytest.raises(TypeError):
        calc.add("string", 5)
    with pytest.raises(TypeError):
        calc.add(5, "string")

def test_subtract_with_invalid_inputs():
    calc = Calculator()
    with pytest.raises(TypeError):
        calc.subtract("string", 5)
    with pytest.raises(TypeError):
        calc.subtract(5, "string")

def test_multiply_with_invalid_inputs():
    calc = Calculator()
    with pytest.raises(TypeError):
        calc.multiply("string", 5)
    with pytest.raises(TypeError):
        calc.multiply(5, "string")
