from targets.Calculator import *
import pytest
from targets.Calculator import Calculator

def test_calculator_add_positive():
    calculator = Calculator()
    assert calculator.add(5, 3) == 8
    assert calculator.add(-5, 3) == -2
    assert calculator.add(-5, -3) == -8
    assert calculator.add(0, 0) == 0
    assert calculator.add(0, 5) == 5
    assert calculator.add(5, 0) == 5
    assert calculator.add(0, -5) == -5

def test_calculator_add_negative():
    calculator = Calculator()
    assert calculator.add(-5, -3) == -8
    assert calculator.add(-5, 3) == -2
    assert calculator.add(5, -3) == 2
    assert calculator.add(-3, 5) == 2
    assert calculator.add(-3, -5) == -8

def test_calculator_subtract_positive():
    calculator = Calculator()
    assert calculator.subtract(5, 3) == 2
    assert calculator.subtract(-5, 3) == -8
    assert calculator.subtract(-5, -3) == -2
    assert calculator.subtract(0, 0) == 0
    assert calculator.subtract(0, 5) == -5
    assert calculator.subtract(5, 0) == 5
    assert calculator.subtract(0, -5) == 5

def test_calculator_subtract_negative():
    calculator = Calculator()
    assert calculator.subtract(-5, -3) == -2
    assert calculator.subtract(-5, 3) == -8
    assert calculator.subtract(5, -3) == 8
    assert calculator.subtract(-3, 5) == -8
    assert calculator.subtract(-3, -5) == 2

def test_calculator_multiply_positive():
    calculator = Calculator()
    assert calculator.multiply(5, 3) == 15
    assert calculator.multiply(-5, 3) == -15
    assert calculator.multiply(-5, -3) == 15
    assert calculator.multiply(0, 0) == 0
    assert calculator.multiply(0, 5) == 0
    assert calculator.multiply(5, 0) == 0
    assert calculator.multiply(0, -5) == 0

def test_calculator_multiply_negative():
    calculator = Calculator()
    assert calculator.multiply(-5, -3) == 15
    assert calculator.multiply(-5, 3) == -15
    assert calculator.multiply(5, -3) == -15
    assert calculator.multiply(-3, 5) == -15
    assert calculator.multiply(-3, -5) == 15

def test_calculator_divide_positive():
    calculator = Calculator()
    assert round(calculator.divide(5, 3), 4) == 1.6667
    assert round(calculator.divide(-5, 3), 4) == -1.6667
    assert round(calculator.divide(-5, -3), 4) == 1.6667
    assert calculator.divide(0, 3) == "Division by zero error"
    assert calculator.divide(3, 0) == "Division by zero error"
    assert calculator.divide(-3, 0) == "Division by zero error"
    assert calculator.divide(0, 0) == "Division by zero error"