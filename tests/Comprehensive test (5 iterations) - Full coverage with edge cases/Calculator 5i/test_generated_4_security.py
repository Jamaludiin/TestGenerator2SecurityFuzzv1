from targets.Calculator import *
import pytest
from targets.Calculator import Calculator

def test_calculator_add_security():
    calculator = Calculator()

    assert calculator.add(5, 5) == 10  
    assert calculator.add(-5, 5) == 0  
    assert calculator.add(-5, -5) == -10  

    assert calculator.add(5, 0) == 5  
    assert calculator.add(0, 5) == 5  
    assert calculator.add(0, 0) == 0  

    assert calculator.add(-5, 10) == 5  
    assert calculator.add(10, -5) == 5  

    large_num1 = 2**63 - 1
    large_num2 = 2**63 - 1
    assert calculator.add(large_num1, large_num2) == large_num1 + large_num2  


def test_calculator_subtract_security():
    calculator = Calculator()

    assert calculator.subtract(5, 5) == 0  
    assert calculator.subtract(10, 5) == 5  
    assert calculator.subtract(-5, -5) == 0  

    assert calculator.subtract(5, 0) == 5  
    assert calculator.subtract(0, 5) == -5  
    assert calculator.subtract(0, 0) == 0  

    assert calculator.subtract(-5, 10) == -15  
    assert calculator.subtract(10, -5) == 15  

    large_num1 = 2**63 - 1
    large_num2 = 2**63 - 1
    assert calculator.subtract(large_num1, large_num2) == large_num1 - large_num2  


def test_calculator_multiply_security():
    calculator = Calculator()

    assert calculator.multiply(5, 5) == 25  
    assert calculator.multiply(-5, 5) == -25  
    assert calculator.multiply(-5, -5) == 25  

    assert calculator.multiply(5, 0) == 0  
    assert calculator.multiply(0, 5) == 0  
    assert calculator.multiply(0, 0) == 0  

    assert calculator.multiply(-5, 10) == -50  
    assert calculator.multiply(10, -5) == -50  

    large_num1 = 2**63 - 1
    large_num2 = 2**63 - 1
    assert calculator.multiply(large_num1, large_num2) == large_num1 * large_num2  


def test_calculator_divide_security():
    calculator = Calculator()

    assert calculator.divide(5, 5) == 1  
    assert calculator.divide(10, 2) == 5  
    assert calculator.divide(-5, -5) == 1  

    assert calculator.divide(5, 0) == "Division by zero error"  
    assert calculator.divide(0, 5) == 0  
    assert calculator.divide(0, 0) == "Division by zero error"  

    assert calculator.divide(-5, 10) == -0.5  
    assert calculator.divide(10, -5) == -2  

    large_num1 = 2**63 - 1
    large_num2 = 2**63 - 1
    assert calculator.divide(large_num1, large_num2) == large_num1 / large_num2