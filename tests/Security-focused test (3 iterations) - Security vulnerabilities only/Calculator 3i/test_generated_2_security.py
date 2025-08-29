from targets.Calculator import *
from targets.Calculator import Calculator
import pytest

def test_add_input_validation():
    calculator = Calculator()
    
    assert calculator.add(5, 3) == 8
    
    assert calculator.add(5.5, 3.3) == 8.8
    
    with pytest.raises(TypeError):
        calculator.add("a", 3)
    
    with pytest.raises(TypeError):
        calculator.add(5, "b")

def test_subtract_input_validation():
    calculator = Calculator()
    
    assert calculator.subtract(5, 3) == 2
    
    assert calculator.subtract(5.5, 3.3) == 2.2
    
    with pytest.raises(TypeError):
        calculator.subtract("a", 3)
    
    with pytest.raises(TypeError):
        calculator.subtract(5, "b")

def test_multiply_input_validation():
    calculator = Calculator()
    
    assert calculator.multiply(5, 3) == 15
    
    assert calculator.multiply(5.5, 3.3) == 18.15
    
    with pytest.raises(TypeError):
        calculator.multiply("a", 3)
    
    with pytest.raises(TypeError):
        calculator.multiply(5, "b")

def test_divide_input_validation():
    calculator = Calculator()
    
    assert calculator.divide(5, 3) == 1.6666666666666667
    
    assert calculator.divide(5.5, 3.3) == 1.6666666666666667
    
    assert calculator.divide(5, 0) == "Division by zero error"
    
    with pytest.raises(TypeError):
        calculator.divide("a", 3)
    
    with pytest.raises(TypeError):
        calculator.divide(5, "b")

def test_data_sanitization():
    calculator = Calculator()
    
    with pytest.raises(TypeError):
        calculator.divide(5, None)
    
    with pytest.raises(TypeError):
        calculator.divide(5, True)
    
    with pytest.raises(TypeError):
        calculator.divide(5, 5.5e308)

