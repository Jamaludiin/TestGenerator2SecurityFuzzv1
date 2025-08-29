from targets.Calculator import *
import pytest
from targets.calculator import Calculator

def test_calculator_add():
    calculator = Calculator()
    assert calculator.add(2, 2) == 4
    assert calculator.add(-2, 2) == 0
    assert calculator.add(-2, -2) == -4

def test_calculator_multiply():
    calculator = Calculator()
    assert calculator.multiply(2, 2) == 4
    assert calculator.multiply(-2, 2) == -4
    assert calculator.multiply(-2, -2) == 4

def test_calculator_divide():
    calculator = Calculator()
    assert calculator.divide(4, 2) == 2
    assert calculator.divide(-4, 2) == -2
    assert calculator.divide(-4, -2) == 2