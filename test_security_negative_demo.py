```python
# tests/test_negative_security.py
from targets.Calculator import Calculator

def test_add_negative_type():
    calculator = Calculator()
    with pytest.raises(TypeError):
        calculator.add("a", 5)

def test_add_large_input():
    calculator = Calculator()
    large_input = 2**100
    result = calculator.add(large_input, 5)
    assert isinstance(result, int)

def test_divide_zero_denominator():
    calculator = Calculator()
    with pytest.raises(Exception):
        calculator.divide(5, 0)

def test_divide_negative_input():
    calculator = Calculator()
    result = calculator.divide(-5, -5)
    assert isinstance(result, float)

def test_multiply_negative_input():
    calculator = Calculator()
    result = calculator.multiply(-5, -5)
    assert isinstance(result, int)

def test_subtract_negative_input():
    calculator = Calculator()
    result = calculator.subtract(-5, -5)
    assert isinstance(result, int)
```