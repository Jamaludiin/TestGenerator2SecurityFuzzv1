from targets.Calculator import *
from targets.Calculator import Calculator
import pytest


def test_edge_case_add():
    calculator = Calculator()
    
    assert calculator.add(1, 2) == 3
    
    assert calculator.add(-1, -2) == -3
    
    assert calculator.add(1.5, 2.5) == 4.0
    
    assert calculator.add(1000000, 2000000) == 3000000
    
    assert calculator.add(1e-10, 2e-10) == 3e-10


def test_edge_case_subtract():
    calculator = Calculator()
    
    assert calculator.subtract(2, 1) == 1
    
    assert calculator.subtract(-1, -2) == 1
    
    assert calculator.subtract(2.5, 1.5) == 1.0
    
    assert calculator.subtract(2000000, 1000000) == 1000000
    
    assert calculator.subtract(2e-10, 1e-10) == 1e-10


def test_edge_case_multiply():
    calculator = Calculator()
    
    assert calculator.multiply(2, 3) == 6
    
    assert calculator.multiply(-2, -3) == 6
    
    assert calculator.multiply(2.5, 3.5) == 8.75
    
    assert calculator.multiply(1000000, 2000000) == 2000000000000
    
    assert calculator.multiply(1e-10, 2e-10) == 2e-20


def test_edge_case_divide():
    calculator = Calculator()
    
    assert calculator.divide(6, 3) == 2.0
    
    assert calculator.divide(-6, -3) == 2.0
    
    assert calculator.divide(4.0, 2.0) == 2.0
    
    assert calculator.divide(1, 0) == "Division by zero error"
    
    assert calculator.divide(1000000, 1000) == 1000.0
    
    assert calculator.divide(1e-10, 1e-11) == 1e3


def test_edge_case_divide_non_numeric_input():
    calculator = Calculator()
    with pytest.raises(TypeError):
        calculator.divide(1, 'a')


def test_edge_case_add_non_numeric_input():
    calculator = Calculator()
    with pytest.raises(TypeError):
        calculator.add(1, 'a')


def test_edge_case_subtract_non_numeric_input():
    calculator = Calculator()
    with pytest.raises(TypeError):
        calculator.subtract(1, 'a')


def test_edge_case_multiply_non_numeric_input():
    calculator = Calculator()
    with pytest.raises(TypeError):
        calculator.multiply(1, 'a')