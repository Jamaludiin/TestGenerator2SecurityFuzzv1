from targets.Calculator import *
import pytest
from targets.Calculator import Calculator

def test_edge_case_add_positive():
    calculator = Calculator()
    result = calculator.add(5, 10)
    assert result == 15, "Addition failed"

def test_edge_case_add_negative():
    calculator = Calculator()
    result = calculator.add(-5, -10)
    assert result == -15, "Addition failed"

def test_edge_case_add_boundary():
    calculator = Calculator()
    result = calculator.add(0, 10)
    assert result == 10, "Addition failed"

def test_edge_case_add_zero():
    calculator = Calculator()
    result = calculator.add(0, 0)
    assert result == 0, "Addition failed"

def test_edge_case_subtract_positive():
    calculator = Calculator()
    result = calculator.subtract(10, 5)
    assert result == 5, "Subtraction failed"

def test_edge_case_subtract_negative():
    calculator = Calculator()
    result = calculator.subtract(-5, -10)
    assert result == -5, "Subtraction failed"

def test_edge_case_subtract_zero():
    calculator = Calculator()
    result = calculator.subtract(5, 0)
    assert result == 5, "Subtraction failed"

def test_edge_case_multiply_positive():
    calculator = Calculator()
    result = calculator.multiply(5, 10)
    assert result == 50, "Multiplication failed"

def test_edge_case_multiply_negative():
    calculator = Calculator()
    result = calculator.multiply(-5, -10)
    assert result == 50, "Multiplication failed"

def test_edge_case_multiply_zero():
    calculator = Calculator()
    result = calculator.multiply(5, 0)
    assert result == 0, "Multiplication failed"

def test_edge_case_divide_positive():
    calculator = Calculator()
    result = calculator.divide(10, 2)
    assert result == 5, "Division failed"

def test_edge_case_divide_zero():
    calculator = Calculator()
    result = calculator.divide(5, 0)
    assert result == "Division by zero error", "Division failed"

def test_edge_case_divide_negative():
    calculator = Calculator()
    result = calculator.divide(-10, -2)
    assert result == 5, "Division failed"

def test_edge_case_divide_zero_by_negative():
    calculator = Calculator()
    result = calculator.divide(0, -2)
    assert result == "Division by zero error", "Division failed"