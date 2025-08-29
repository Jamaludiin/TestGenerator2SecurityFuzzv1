from targets.Calculator import *
import pytest
from targets.Calculator import Calculator

def test_calculator_type_safety():

    calc = Calculator()

    with pytest.raises(TypeError):
        calc.add("string", 5)
    with pytest.raises(TypeError):
        calc.subtract(5, "string")
    with pytest.raises(TypeError):
        calc.multiply("string", 5)

def test_calculator_division_by_zero():

    calc = Calculator()
    assert calc.divide(10, 0) == "Division by zero error"