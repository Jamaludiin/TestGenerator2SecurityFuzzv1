from targets.Calculator import *
from targets.Calculator import Calculator
import pytest

def test_calculator_add_security():
    calculator = Calculator()
    
    assert calculator.add(5, 3) == 8
    assert calculator.add(-5, 3) == -2
    assert calculator.add(0, 0) == 0
    
    assert calculator.add(5, -5) == 0
    assert calculator.add(-5, -5) == -10
    
    assert calculator.add(5, 5) == 10
    
    with pytest.raises(TypeError):
        calculator.add('a', 3)


def test_calculator_subtract_security():
    calculator = Calculator()
    
    assert calculator.subtract(5, 3) == 2
    assert calculator.subtract(-5, 3) == -8
    assert calculator.subtract(0, 0) == 0
    
    assert calculator.subtract(5, -5) == 10
    assert calculator.subtract(-5, -5) == 10
    
    assert calculator.subtract(5, 5) == 0
    
    with pytest.raises(TypeError):
        calculator.subtract('a', 3)


def test_calculator_multiply_security():
    calculator = Calculator()
    
    assert calculator.multiply(5, 3) == 15
    assert calculator.multiply(-5, 3) == -15
    assert calculator.multiply(0, 0) == 0
    
    assert calculator.multiply(5, -5) == -25
    assert calculator.multiply(-5, -5) == 25
    
    assert calculator.multiply(5, 5) == 25
    
    with pytest.raises(TypeError):
        calculator.multiply('a', 3)


def test_calculator_divide_security():
    calculator = Calculator()
    
    assert calculator.divide(5, 3) == 1.6666666666666667
    assert calculator.divide(-5, 3) == -1.6666666666666667
    assert calculator.divide(0, 0) == "Division by zero error"
    
    assert calculator.divide(5, -3) == -1.6666666666666667
    assert calculator.divide(-5, -3) == 1.6666666666666667
    
    assert calculator.divide(5, 5) == 1
    
    with pytest.raises(TypeError):
        calculator.divide('a', 3)
    
    assert calculator.divide(5, 0) == "Division by zero error"
    
    assert calculator.divide(-5, 0) == "Division by zero error"