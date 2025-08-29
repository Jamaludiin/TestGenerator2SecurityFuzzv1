import pytest
from targets import Calculator

def test_calculator_negative_add():
    calculator = Calculator()
    
    assert calculator.add(-5, -3) == -8
    assert calculator.add(-5, 3) == -2
    assert calculator.add(-5, 0) == -5
    assert calculator.add(-5, 'a') == "unsupported operand type(s) for +: 'int' and 'str'"
    assert calculator.add(-5, [1, 2]) == "unsupported operand type(s) for +: 'int' and 'list'"
    assert calculator.add(-5, None) == "unsupported operand type(s) for +: 'int' and NoneType"

def test_calculator_negative_subtract():
    calculator = Calculator()
    
    assert calculator.subtract(-5, -3) == -2
    assert calculator.subtract(-5, 3) == -8
    assert calculator.subtract(-5, 0) == -5
    assert calculator.subtract(-5, 'a') == "unsupported operand type(s) for -: 'int' and 'str'"
    assert calculator.subtract(-5, [1, 2]) == "unsupported operand type(s) for -: 'int' and 'list'"
    assert calculator.subtract(-5, None) == "unsupported operand type(s) for -: 'int' and NoneType"

def test_calculator_negative_multiply():
    calculator = Calculator()
    
    assert calculator.multiply(-5, -3) == 15
    assert calculator.multiply(-5, 3) == -15
    assert calculator.multiply(-5, 0) == 0
    assert calculator.multiply(-5, 'a') == "unsupported operand type(s) for *: 'int' and 'str'"
    assert calculator.multiply(-5, [1, 2]) == "unsupported operand type(s) for *: 'int' and 'list'"
    assert calculator.multiply(-5, None) == "unsupported operand type(s) for *: 'int' and NoneType"

def test_calculator_negative_divide():
    calculator = Calculator()
    
    assert calculator.divide(-5, 0) == "Division by zero error"
    assert calculator.divide(-5, 'a') == "unsupported operand type(s) for /: 'int' and 'str'"
    assert calculator.divide(-5, [1, 2]) == "unsupported operand type(s) for /: 'int' and 'list'"
    assert calculator.divide(-5, None) == "unsupported operand type(s) for /: 'int' and NoneType"

def test_calculator_negative_divide_by_zero_with_large_numbers():
    calculator = Calculator()
    
    assert calculator.divide(1000000000, 0) == "Division by zero error"

def test_calculator_negative_divide_by_zero_with_negative_numbers():
    calculator = Calculator()
    
    assert calculator.divide(-1000000000, 0) == "Division by zero error"

def test_calculator_negative_divide_by_zero_with_zero():
    calculator = Calculator()
    
    assert calculator.divide(0, 0) == "Division by zero error"