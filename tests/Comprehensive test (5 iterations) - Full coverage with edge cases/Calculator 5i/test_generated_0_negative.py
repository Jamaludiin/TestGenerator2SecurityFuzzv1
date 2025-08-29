from targets.Calculator import *
from targets.Calculator import Calculator
import pytest

def test_calculator_add_negative():
    calculator = Calculator()
    assert calculator.add(5, -3) == 2
    assert calculator.add(-5, -3) == -8
    assert calculator.add(-5, 3) == -2
    assert calculator.add(-5, -5) == -10
    assert calculator.add(-5, 0) == -5
    assert calculator.add(-5, 5) == 0

def test_calculator_subtract_negative():
    calculator = Calculator()
    assert calculator.subtract(10, -2) == 12
    assert calculator.subtract(-10, -2) == -12
    assert calculator.subtract(-10, 2) == -12
    assert calculator.subtract(-10, -10) == 0
    assert calculator.subtract(-10, 0) == -10
    assert calculator.subtract(-10, 10) == -20

def test_calculator_multiply_negative():
    calculator = Calculator()
    assert calculator.multiply(5, -3) == -15
    assert calculator.multiply(-5, -3) == 15
    assert calculator.multiply(-5, 3) == -15
    assert calculator.multiply(-5, -5) == 25
    assert calculator.multiply(-5, 0) == 0
    assert calculator.multiply(-5, 5) == -25

def test_calculator_divide_negative():
    calculator = Calculator()
    
    assert calculator.divide(5, 0) == "Division by zero error"
    
    assert calculator.divide(10, -2) == -5.0
    
    assert calculator.divide(-10, -2) == 5.0

def test_calculator_divide_invalid_input():
    calculator = Calculator()
    
    with pytest.raises(TypeError):
        calculator.divide("a", 2)
    
    with pytest.raises(TypeError):
        calculator.divide(2, "b")
    
    with pytest.raises(TypeError):
        calculator.divide("a", "b")