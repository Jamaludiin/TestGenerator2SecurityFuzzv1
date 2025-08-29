from targets.Calculator import *
import pytest
from targets.Calculator import Calculator

def test_calculator_add_negative():
    calculator = Calculator()
    assert calculator.add(-1, -1) == -2
    assert calculator.add(-1, 0) == -1
    assert calculator.add(-1, 1) == 0
    assert calculator.add(-1, -10) == -11
    assert calculator.add(-1, 10) == 9
    assert calculator.add(-1000, -1000) == -2000
    assert calculator.add(-1000, 1000) == 0

def test_calculator_add_zero():
    calculator = Calculator()
    assert calculator.add(0, 0) == 0
    assert calculator.add(0, -1) == -1
    assert calculator.add(0, 1) == 1
    assert calculator.add(0, -10) == -10
    assert calculator.add(0, 10) == 10

def test_calculator_add_large_numbers():
    calculator = Calculator()
    large_number = 2**100
    assert calculator.add(large_number, large_number) == 2*large_number
    assert calculator.add(large_number, -large_number) == 0

def test_calculator_subtract_negative():
    calculator = Calculator()
    assert calculator.subtract(-1, -1) == 0
    assert calculator.subtract(-1, 0) == -1
    assert calculator.subtract(-1, 1) == -2
    assert calculator.subtract(-1, -10) == 9
    assert calculator.subtract(-1, 10) == -11
    assert calculator.subtract(-1000, -1000) == 0
    assert calculator.subtract(-1000, 1000) == -2000

def test_calculator_subtract_zero():
    calculator = Calculator()
    assert calculator.subtract(0, 0) == 0
    assert calculator.subtract(0, -1) == 1
    assert calculator.subtract(0, 1) == -1
    assert calculator.subtract(0, -10) == 10
    assert calculator.subtract(0, 10) == -10

def test_calculator_divide_by_zero():
    calculator = Calculator()
    assert calculator.divide(10, 0) == "Division by zero error"
    assert calculator.divide(-1, 0) == "Division by zero error"
    assert calculator.divide(0, 0) == "Division by zero error"

def test_calculator_divide_negative():
    calculator = Calculator()
    assert calculator.divide(-1, -1) == 1
    assert calculator.divide(-1, 1) == -1
    assert calculator.divide(-1, -10) == 0.1
    assert calculator.divide(-1, 10) == -0.1
    assert calculator.divide(-10, -1) == 10
    assert calculator.divide(-10, 1) == -10
    assert calculator.divide(-10, -10) == 1

def test_calculator_multiply_negative():
    calculator = Calculator()
    assert calculator.multiply(-1, -1) == 1
    assert calculator.multiply(-1, 1) == -1
    assert calculator.multiply(-1, -10) == 10
    assert calculator.multiply(-1, 10) == -10
    assert calculator.multiply(-10, -1) == 10
    assert calculator.multiply(-10, 1) == -10
    assert calculator.multiply(-10, -10) == 100

def test_calculator_multiply_zero():
    calculator = Calculator()
    assert calculator.multiply(0, 0) == 0
    assert calculator.multiply(0, -1) == 0
    assert calculator.multiply(0, 1) == 0
    assert calculator.multiply(0, -10) == 0
    assert calculator.multiply(0, 10) == 0