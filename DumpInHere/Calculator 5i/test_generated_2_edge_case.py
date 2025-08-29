from targets.Calculator import *
import pytest
from targets.Calculator import Calculator

def test_calculator_large_numbers():

    calc = Calculator()
    large_num = 999999999
    assert calc.add(large_num, 1) == large_num + 1
    assert calc.multiply(large_num, 0) == 0

def test_calculator_floating_point():

    calc = Calculator()
    assert calc.add(0.1, 0.2) == pytest.approx(0.3, rel=1e-10)
    assert calc.multiply(0.1, 0.2) == pytest.approx(0.02, rel=1e-10)