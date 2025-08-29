from targets.Calculator import *
from targets.Calculator import Calculator
import pytest

def test_negative_add():
    calculator = Calculator()
    assert calculator.add(-5, 5) == 0
    assert calculator.add(-5, -5) == -10
    assert calculator.add(-5, 0) == -5
    assert calculator.add(-5, -10) == -15
    assert calculator.add(-5, 10) == 5
    assert calculator.add(-5, -15) == -20
    assert calculator.add(-5, -25) == -30

def test_negative_subtract():
    calculator = Calculator()
    assert calculator.subtract(-5, 5) == -10
    assert calculator.subtract(-5, -5) == 0
    assert calculator.subtract(-5, 0) == -5
    assert calculator.subtract(-5, -10) == 5
    assert calculator.subtract(-5, 10) == -15
    assert calculator.subtract(-5, -15) == 10
    assert calculator.subtract(-5, -25) == 20

def test_negative_multiply():
    calculator = Calculator()
    assert calculator.multiply(-5, 5) == -25
    assert calculator.multiply(-5, -5) == 25
    assert calculator.multiply(-5, 0) == 0
    assert calculator.multiply(-5, -10) == 50
    assert calculator.multiply(-5, 10) == -50
    assert calculator.multiply(-5, -15) == 75
    assert calculator.multiply(-5, -20) == 100

def test_negative_divide_type_error():
    calculator = Calculator()
    with pytest.raises(TypeError):
        calculator.divide("a", 5)

def test_negative_divide_zero_division_error():
    calculator = Calculator()
    assert calculator.divide(5, 0) == "Division by zero error"

def test_negative_divide_negative():
    calculator = Calculator()
    assert calculator.divide(-5, 5) == -1
    assert calculator.divide(-5, -5) == 1
    assert calculator.divide(-5, 0) == "Division by zero error"
    assert calculator.divide(-5, -10) == 0.5
    assert calculator.divide(-5, 10) == -0.5
    assert calculator.divide(-5, -15) == 1/3
    assert calculator.divide(-5, -20) == 1/4

def test_negative_divide_zero():
    calculator = Calculator()
    assert calculator.divide(0, 5) == 0
    assert calculator.divide(0, 0) == "Division by zero error"
    assert calculator.divide(0, -5) == 0
    assert calculator.divide(0, 10) == 0
    assert calculator.divide(0, -15) == 0
    assert calculator.divide(0, -20) == 0