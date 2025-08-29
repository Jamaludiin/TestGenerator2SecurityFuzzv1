from targets.Calculator import *
from targets.Calculator import Calculator
import pytest

def test_add_edge_case():
    calculator = Calculator()
    
    assert calculator.add(1000000, 2000000) == 3000000
    
    assert calculator.add(-100, -200) == -300
    
    assert calculator.add(-100, 200) == 100
    
    assert calculator.add(0, 0) == 0
    
    assert calculator.add(1000000000, 2000000000) == 3000000000

def test_subtract_edge_case():
    calculator = Calculator()
    
    assert calculator.subtract(1000000, 2000000) == -1000000
    
    assert calculator.subtract(-100, -200) == 100
    
    assert calculator.subtract(-100, 200) == -300
    
    assert calculator.subtract(0, 0) == 0
    
    assert calculator.subtract(1000000000, 2000000000) == -1000000000

def test_multiply_edge_case():
    calculator = Calculator()
    
    assert calculator.multiply(1000000, 2000000) == 2000000000000
    
    assert calculator.multiply(-100, -200) == 20000
    
    assert calculator.multiply(-100, 200) == -20000
    
    assert calculator.multiply(0, 0) == 0
    
    assert calculator.multiply(1000000000, 2000000000) == 2000000000000000000

def test_divide_edge_case():
    calculator = Calculator()
    
    assert calculator.divide(10, 0) == "Division by zero error"
    
    assert calculator.divide(1000000, 200000) == 5.0
    
    assert calculator.divide(-100, -200) == 0.5
    
    assert calculator.divide(-100, 200) == -0.5
    
    assert calculator.divide(0, 0) == "Division by zero error"
    
    assert calculator.divide(1000000000, 200000) == 5000000.0

def test_divide_edge_case_zero_divisor():
    calculator = Calculator()
    with pytest.raises(ZeroDivisionError):
        calculator.divide(10, 0)

def test_divide_edge_case_invalid_input():
    calculator = Calculator()
    with pytest.raises(TypeError):
        calculator.divide("a", 2)

def test_calculator_edge_case_invalid_input():
    calculator = Calculator()
    with pytest.raises(TypeError):
        calculator.add("a", 2)