```python
# tests/test_calculator.py

from targets.Calculator import Calculator

def test_calculator_add_negative():
    calculator = Calculator()
    result = calculator.add(-1, -2)
    assert result == -3

def test_calculator_divide_negatives():
    calculator = Calculator()
    result = calculator.divide(-1, 1)
    assert result == -1

def test_calculator_divide_by_zero():
    calculator = Calculator()
    result = calculator.divide(1, 0)
    assert result == "Division by zero error"
```