from targets.Calculator import *
from targets.Calculator import Calculator
import pytest

def test_calculator_edge_cases_add():
    calculator = Calculator()
    
    assert calculator.add(2, 3) == 5
    
    assert calculator.add(0, 3) == 3
    
    assert calculator.add(2, 0) == 2
    
    assert calculator.add(0, 0) == 0
    
    assert calculator.add(1000000000, 1000000000) == 2000000000

def test_calculator_edge_cases_subtract():
    calculator = Calculator()
    
    assert calculator.subtract(5, 3) == 2
    
    assert calculator.subtract(0, 3) == -3
    
    assert calculator.subtract(5, 0) == 5
    
    assert calculator.subtract(0, 0) == 0
    
    assert calculator.subtract(1000000000, 1000000000) == 0

def test_calculator_edge_cases_multiply():
    calculator = Calculator()
    
    assert calculator.multiply(2, 3) == 6
    
    assert calculator.multiply(0, 3) == 0
    
    assert calculator.multiply(2, 0) == 0
    
    assert calculator.multiply(0, 0) == 0
    
    assert calculator.multiply(1000000000, 1000000000) == 1000000000000000000

def test_calculator_edge_cases_divide():
    calculator = Calculator()
    
    assert calculator.divide(6, 3) == 2
    
    assert calculator.divide(6, 0) == "Division by zero error"
    
    assert calculator.divide(1000000000, 100000000) == 10
    
    assert calculator.divide(1000000000, 0) == "Division by zero error"

def test_calculator_edge_cases_divide_invalid_input_type():
    calculator = Calculator()
    
    with pytest.raises(TypeError):
        calculator.divide('a', 3)
    with pytest.raises(TypeError):
        calculator.divide(3, 'b')

def test_calculator_edge_cases_divide_invalid_input_value():
    calculator = Calculator()
    
    with pytest.raises(ZeroDivisionError):
        calculator.divide(6, 0)

def test_calculator_edge_cases_divide_performance():
    calculator = Calculator()
    import time
    
    start_time = time.time()
    result = calculator.divide(1000000000, 100000000)
    end_time = time.time()
    assert result == 10
    assert end_time - start_time < 1