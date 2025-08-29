import pytest
from targets import Calculator

def test_add_input_validation():
    calculator = Calculator()
    assert calculator.add(1, 2) == 3
    assert calculator.add("a", 2) == "Invalid input types"
    assert calculator.add(1, "b") == "Invalid input types"
    assert calculator.add(None, 2) == "Invalid input types"

def test_add_boundary_conditions():
    calculator = Calculator()
    assert calculator.add(1, -1) == 2
    assert calculator.add(-1, -1) == -2
    assert calculator.add(1, 1e10) == 1e10
    assert calculator.add(1, -1e10) == -1e10

def test_divide_error_handling():
    calculator = Calculator()
    assert calculator.divide(1, 0) == "Division by zero error"
    assert calculator.divide(1, "b") == "Division by zero error"
    assert calculator.divide(None, 0) == "Division by zero error"

def test_divide_security_vulnerability():
    calculator = Calculator()
    assert calculator.divide(1, 1) == 1
    assert calculator.divide(1, 1.0) == 1.0
    assert calculator.divide(1, "1") == "Division by zero error"