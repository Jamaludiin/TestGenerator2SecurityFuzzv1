from targets.Calculator import *
import pytest
from targets.Calculator import Calculator

def test_calculator_add_positive():
    calculator = Calculator()
    assert calculator.add(5, 3) == 8
    assert calculator.add(-5, -3) == -8
    assert calculator.add(0, 0) == 0
    assert calculator.add(5, 0) == 5
    assert calculator.add(-5, 0) == -5

def test_calculator_add_edge_cases():
    calculator = Calculator()
    assert calculator.add(5, 5) == 10
    assert calculator.add(5, -5) == 0
    assert calculator.add(-5, 5) == 0
    assert calculator.add(-5, -5) == -10

def test_calculator_subtract_positive():
    calculator = Calculator()
    assert calculator.subtract(5, 3) == 2
    assert calculator.subtract(-5, -3) == -2
    assert calculator.subtract(0, 0) == 0
    assert calculator.subtract(5, 0) == 5
    assert calculator.subtract(-5, 0) == -5

def test_calculator_subtract_edge_cases():
    calculator = Calculator()
    assert calculator.subtract(5, 5) == 0
    assert calculator.subtract(5, -5) == 10
    assert calculator.subtract(-5, 5) == -10
    assert calculator.subtract(-5, -5) == 0

def test_calculator_multiply_positive():
    calculator = Calculator()
    assert calculator.multiply(5, 3) == 15
    assert calculator.multiply(-5, -3) == 15
    assert calculator.multiply(0, 0) == 0
    assert calculator.multiply(5, 0) == 0
    assert calculator.multiply(-5, 0) == 0

def test_calculator_multiply_edge_cases():
    calculator = Calculator()
    assert calculator.multiply(5, 5) == 25
    assert calculator.multiply(5, -5) == -25
    assert calculator.multiply(-5, 5) == -25
    assert calculator.multiply(-5, -5) == 25

def test_calculator_divide_positive():
    calculator = Calculator()
    assert calculator.divide(5, 3) == 1.6666666666666667
    assert calculator.divide(-5, -3) == 1.6666666666666667
    assert calculator.divide(0, 0) == "Division by zero error"
    assert calculator.divide(5, 0) == "Division by zero error"
    assert calculator.divide(-5, 0) == "Division by zero error"

def test_calculator_divide_edge_cases():
    calculator = Calculator()
    assert calculator.divide(5, 5) == 1.0
    assert calculator.divide(5, -5) == -1.0
    assert calculator.divide(-5, 5) == -1.0
    assert calculator.divide(-5, -5) == 1.0