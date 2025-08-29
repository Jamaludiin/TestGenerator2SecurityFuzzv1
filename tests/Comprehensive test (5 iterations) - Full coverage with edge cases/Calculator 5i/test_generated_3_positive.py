from targets.Calculator import *
import pytest
from targets.calculator import Calculator

def test_add_positive():
    calculator = Calculator()
    result = calculator.add(5, 3)
    assert result == 8  # Expected result of addition
    assert isinstance(result, int)  # Expected type of result

def test_add_edge_case():
    calculator = Calculator()
    result = calculator.add(0, 0)
    assert result == 0  # Expected result of edge case
    assert isinstance(result, int)  # Expected type of result

def test_add_boundary():
    calculator = Calculator()
    result = calculator.add(2**31 - 1, 1)
    assert result == 2**31  # Expected result of boundary case
    assert isinstance(result, int)  # Expected type of result

def test_add_complex_numbers():
    calculator = Calculator()
    import cmath
    complex_num1 = complex(1, 2)
    complex_num2 = complex(3, 4)
    result = calculator.add(complex_num1.real, complex_num2.real) + 1j * (calculator.add(complex_num1.imag, complex_num2.imag))
    assert result == complex(4, 6)  # Expected result of complex numbers addition
    assert isinstance(result, complex)  # Expected type of result

def test_add_negative_numbers():
    calculator = Calculator()
    result = calculator.add(-5, -3)
    assert result == -8  # Expected result of negative numbers addition
    assert isinstance(result, int)  # Expected type of result

def test_add_large_numbers():
    calculator = Calculator()
    result = calculator.add(2**63 - 1, 1)
    assert result == 2**63  # Expected result of large numbers addition
    assert isinstance(result, int)  # Expected type of result

def test_add_float_numbers():
    calculator = Calculator()
    result = calculator.add(5.5, 3.3)
    assert result == 8.8  # Expected result of float numbers addition
    assert isinstance(result, float)  # Expected type of result

def test_add_string_numbers():
    calculator = Calculator()
    result = calculator.add("5", "3")
    assert result == "8"  # Expected result of string numbers addition
    assert isinstance(result, str)  # Expected type of result