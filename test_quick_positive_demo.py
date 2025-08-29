```python
# tests/test_calculator.py

from targets.Calculator import Calculator

def test_add_positive():
    calculator = Calculator()
    result = calculator.add(2, 3)
    assert result == 5

def test_multiply_positive():
    calculator = Calculator()
    result = calculator.multiply(4, 5)
    assert result == 20

def test_divide_positive():
    calculator = Calculator()
    result = calculator.divide(10, 2)
    assert result == 5
```