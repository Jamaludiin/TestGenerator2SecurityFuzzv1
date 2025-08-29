from targets.Calculator import *
import pytest
from targets.Calculator import Calculator

def test_calculator_add_security():
    calculator = Calculator()
    
    assert calculator.add(10, 5) == 15
    assert calculator.add(-3, 2) == -1
    assert calculator.add(0, 0) == 0
    
    assert calculator.add(10, -10) == 0
    assert calculator.add(10, 10) == 20
    assert calculator.add(-10, -10) == -20
    
    try:
        calculator.add(10, 'a')
        assert False, "Expected TypeError for non-numeric input"
    except TypeError:
        assert True

def test_calculator_subtract_security():
    calculator = Calculator()
    
    assert calculator.subtract(10, 5) == 5
    assert calculator.subtract(-3, 2) == -5
    assert calculator.subtract(0, 0) == 0
    
    assert calculator.subtract(-10, -10) == -20
    assert calculator.subtract(10, 10) == 0
    assert calculator.subtract(0, -10) == 10
    
    try:
        calculator.subtract(10, 'a')
        assert False, "Expected TypeError for non-numeric input"
    except TypeError:
        assert True

def test_calculator_multiply_security():
    calculator = Calculator()
    
    assert calculator.multiply(10, 5) == 50
    assert calculator.multiply(-3, 2) == -6
    assert calculator.multiply(0, 0) == 0
    
    assert calculator.multiply(-10, -10) == 100
    assert calculator.multiply(10, 10) == 100
    assert calculator.multiply(0, 10) == 0
    
    try:
        calculator.multiply(10, 'a')
        assert False, "Expected TypeError for non-numeric input"
    except TypeError:
        assert True

def test_calculator_divide_security():
    calculator = Calculator()
    
    assert calculator.divide(10, 5) == 2
    assert calculator.divide(-3, 2) == -1.5
    assert calculator.divide(0, 0) == "Division by zero error"
    
    assert calculator.divide(-10, -2) == 5
    assert calculator.divide(10, 0) == "Division by zero error"
    assert calculator.divide(0, 2) == 0
    
    try:
        calculator.divide(10, 'a')
        assert False, "Expected TypeError for non-numeric input"
    except TypeError:
        assert True
    try:
        calculator.divide(10, 0)
        assert False, "Expected division by zero error"
    except AssertionError as e:
        assert str(e) == "Expected division by zero error"