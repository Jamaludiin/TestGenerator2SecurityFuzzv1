from targets.Calculator import *
from targets.Calculator import Calculator
import pytest

def test_add_input_validation():
    calculator = Calculator()

    assert calculator.add(2, 3) == 5

    with pytest.raises(TypeError):
        calculator.add('a', 3)

    assert calculator.add(2e308, 3) == 2e308 + 3

def test_subtract_input_validation():
    calculator = Calculator()

    assert calculator.subtract(2, 3) == -1

    with pytest.raises(TypeError):
        calculator.subtract('a', 3)

    assert calculator.subtract(-2, 3) == -5

def test_multiply_input_validation():
    calculator = Calculator()

    assert calculator.multiply(2, 3) == 6

    with pytest.raises(TypeError):
        calculator.multiply('a', 3)

    with pytest.raises(ZeroDivisionError):
        calculator.multiply(2, 0)

def test_divide_input_validation():
    calculator = Calculator()

    assert calculator.divide(2, 3) == 2/3

    with pytest.raises(TypeError):
        calculator.divide('a', 3)

    assert calculator.divide(2, 0) == "Division by zero error"

def test_divide_boundary_conditions():
    calculator = Calculator()

    assert calculator.divide(2e308, 2) == 1e308

    assert calculator.divide(2e-308, 2) == 1e-308

def test_divide_error_handling():
    calculator = Calculator()

    assert calculator.divide(2, 0) == "Division by zero error"