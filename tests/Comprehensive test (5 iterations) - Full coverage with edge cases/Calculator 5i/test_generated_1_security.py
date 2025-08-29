from targets import Calculator
import pytest

def test_security_add_valid_input():
    calculator = Calculator()
    result = calculator.add(10, 5)
    assert result == 15

def test_security_add_invalid_input_type():
    calculator = Calculator()
    with pytest.raises(TypeError):
        calculator.add("10", 5)

def test_security_add_edge_case_zero():
    calculator = Calculator()
    result = calculator.add(0, 5)
    assert result == 5

def test_security_add_edge_case_negative():
    calculator = Calculator()
    result = calculator.add(-10, 5)
    assert result == -5

def test_security_add_edge_case_large_input():
    calculator = Calculator()
    result = calculator.add(1000000, 500000)
    assert result == 1500000

def test_security_add_edge_case_max_limit():
    calculator = Calculator()
    result = calculator.add(2000000, 1000000)
    assert result == 3000000

def test_security_add_edge_case_max_limit_int():
    calculator = Calculator()
    result = calculator.add(2000000000, 1000000000)
    assert result == 3000000000

def test_security_add_error_division_by_zero():
    calculator = Calculator()
    with pytest.raises(ZeroDivisionError):
        calculator.add(10, 0)

def test_security_add_error_non_numeric_input():
    calculator = Calculator()
    with pytest.raises(TypeError):
        calculator.add("ten", 5)