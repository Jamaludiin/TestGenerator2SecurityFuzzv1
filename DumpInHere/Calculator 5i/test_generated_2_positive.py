from targets.Calculator import *
import pytest
from targets.Calculator import Calculator

def test_calculator_initialization():

    calc = Calculator()
    assert calc is not None

def test_calculator_add():

    calc = Calculator()
    result = calc.add(5, 3)
    assert result == 8

def test_calculator_subtract():

    calc = Calculator()
    result = calc.subtract(10, 3)
    assert result == 7

def test_calculator_multiply():

    calc = Calculator()
    result = calc.multiply(4, 5)
    assert result == 20

def test_calculator_divide():

    calc = Calculator()
    result = calc.divide(10, 2)
    assert result == 5.0